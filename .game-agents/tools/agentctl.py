#!/usr/bin/env python3
"""Local Git worktree task coordination. Python 3.10+, standard library only."""
import argparse
import shlex
import contextlib
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

UTC = dt.timezone.utc
PACK = Path(__file__).resolve().parents[1]
TERMINAL = {'done'}
ACTIVE = {'running', 'paused', 'blocked', 'review'}

class Error(Exception):
    pass

def git(*args, check=True):
    p = subprocess.run(['git', *args], text=True, capture_output=True)
    if check and p.returncode:
        raise Error(f"git {' '.join(args)}: {p.stderr.strip() or p.stdout.strip()}")
    return p.stdout.strip() if check else p

def utcnow():
    return dt.datetime.now(UTC)

def iso(t=None):
    return (t or utcnow()).isoformat(timespec='seconds')

def here():
    root = Path(git('rev-parse', '--show-toplevel')).resolve()
    common = Path(git('rev-parse', '--git-common-dir'))
    if not common.is_absolute():
        common = Path.cwd() / common
    branch = git('symbolic-ref', '--quiet', '--short', 'HEAD', check=False)
    if branch.returncode:
        raise Error('Detached HEAD; use an explicit branch.')
    return root, common.resolve() / 'agent-state', branch.stdout.strip(), git('rev-parse', 'HEAD')

def load_plan():
    data = json.loads((PACK / 'tasks.json').read_text(encoding='utf-8'))
    if data.get('schema_version') != 1 or not isinstance(data.get('tasks'), list):
        raise Error('Unsupported tasks.json schema.')
    tasks = {}
    for task in data['tasks']:
        required = ('id','title','milestone','role_prompt','specs','depends_on','scope','deliverables','acceptance')
        if any(k not in task for k in required) or task['id'] in tasks:
            raise Error(f"Missing field or duplicate ID: {task.get('id')}")
        if not task['id'] or not all(isinstance(task[k], list) for k in ('specs','depends_on')):
            raise Error('Invalid task fields.')
        for path in [task['role_prompt'], *task['specs']]:
            resolved = (PACK / path).resolve()
            if not resolved.is_relative_to(PACK) or not resolved.is_file():
                raise Error(f'Invalid prompt/spec path: {path}')
        tasks[task['id']] = task
    visiting, done = set(), set()
    def visit(i):
        if i not in tasks: raise Error(f'Missing dependency: {i}')
        if i in visiting: raise Error(f'Dependency cycle: {i}')
        if i in done: return
        visiting.add(i)
        for d in tasks[i]['depends_on']: visit(d)
        visiting.remove(i); done.add(i)
    for i in tasks: visit(i)
    if data.get('default_target') not in tasks: raise Error('Invalid default target.')
    return tasks

@contextlib.contextmanager
def lock(state):
    state.mkdir(parents=True, exist_ok=True)
    # Lock never removed; kernel releases it even when a process dies.
    with open(state / 'journal.lock', 'a+b') as f:
        f.seek(0, os.SEEK_END)
        if f.tell() == 0:
            f.write(b'0'); f.flush()
        f.seek(0)
        if os.name == 'nt':
            import msvcrt
            deadline = time.monotonic() + 15
            while True:
                try:
                    msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    if time.monotonic() >= deadline: raise Error('Journal lock timeout.')
                    time.sleep(.1)
            try: yield
            finally:
                f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            try: yield
            finally: fcntl.flock(f.fileno(), fcntl.LOCK_UN)

def read_events(path):
    if not path.exists(): return []
    raw = path.read_bytes()
    if raw and not raw.endswith(b'\n'):
        raise Error(f'Incomplete last journal record in {path}. Preserve file; coordinator must inspect/recover from backup, never silently truncate.')
    events = []
    try:
        for i, line in enumerate(raw.decode('utf-8').splitlines(), 1):
            e = json.loads(line)
            if e['seq'] != i: raise ValueError(f'wrong sequence at {i}')
            events.append(e)
    except (ValueError, KeyError, TypeError) as ex:
        raise Error(f'Invalid journal {path}: {ex}') from ex
    return events

def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        with temp.open('wb') as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(temp, path)
        if os.name != 'nt':
            try:
                fd = os.open(path.parent, os.O_RDONLY)
                try: os.fsync(fd)
                finally: os.close(fd)
            except OSError: pass
    finally:
        if temp.exists(): temp.unlink()

def serial(events):
    return ''.join(json.dumps(e, ensure_ascii=False, separators=(',',':')) + '\n' for e in events).encode('utf-8')

def add(path, events, kind, **fields):
    e = dict(seq=len(events)+1, time=iso(), event=kind, **fields)
    data = serial([e])
    with path.open('ab') as f:
        f.write(data); f.flush(); os.fsync(f.fileno())
    events.append(e)
    return e

def replay(events, tasks):
    st = {i:{'id':i,'status':'todo'} for i in tasks}
    if not events: return st
    if events[0].get('event') != 'init': raise Error('First event must be init.')
    for e in events[1:]:
        i = e.get('task')
        if i not in st:
            raise Error(f'Journal task {i} missing from plan. Restore correct tasks.json.')
        s=st[i]
        kind=e['event']
        if kind == 'claim':
            s.update(status='running',owner=e['agent'],branch=e['branch'],worktree=e['worktree'],lease=e['lease'],last_commit=e['commit'])
        elif kind == 'progress':
            s.update(lease=e['lease'],last_commit=e['commit'])
        elif kind in ('pause','block','recover','reject'):
            s['status']={'pause':'paused','block':'blocked','recover':'paused','reject':'paused'}[kind]
            s.pop('lease',None)
            if e.get('commit'): s['last_commit']=e['commit']
        elif kind == 'submit':
            s.update(status='review',submitted_commit=e['commit'],last_commit=e['commit'])
            s.pop('lease',None)
        elif kind == 'approve':
            s.update(status='done',integration_commit=e['commit'],reviewer=e['agent'],solo=e.get('solo',False))
        elif kind == 'relocate':
            s['worktree']=e['worktree']
        else:
            raise Error(f'Unknown event: {kind}')
        s.update(last_event=e['event'],updated=e['time'],last_seq=e['seq'])
        # Preserve evidence/next from preceding checkpoints when not replaced.
        for k in ('note','next','evidence'):
            if e.get(k): s[k]=e[k]
    return st

def effective(s):
    if s['status']=='running' and dt.datetime.fromisoformat(s['lease']) <= utcnow(): return 'stale'
    return s['status']

def ready(t, st):
    return all(st[d]['status']=='done' for d in t['depends_on'])

def show_status(st, tasks, events):
    lines=['# Agent progress', f"Integration branch: {events[0]['integration_branch']}", f'Journal events: {len(events)}', '']
    counts={}
    for s in st.values(): counts[effective(s)]=counts.get(effective(s),0)+1
    lines.append(' | '.join(f'{k}: {v}' for k,v in sorted(counts.items())))
    lines+=['','| Task | Status | Ready | Owner | Title |','|---|---|---|---|---|']
    for i,t in tasks.items():
        s=st[i]
        lines.append(f"| {i} | {effective(s)} | {'yes' if s['status'] in {'todo','paused'} and ready(t,st) else '-'} | {s.get('owner','-')} | {t['title']} |")
    lines+=['','## Unfinished checkpoints','']
    for i,s in st.items():
        if s['status'] not in ACTIVE: continue
        lines.append(f"### {i} — {effective(s)} ({s.get('owner','-')})")
        for label,k in [('Branch','branch'),('Worktree','worktree'),('Last commit','last_commit'),('Updated UTC','updated'),('Lease','lease'),('Last note','note'),('Next','next'),('Evidence','evidence')]:
            if k in s: lines.append(f'- {label}: {s[k]}')
        lines.append('')
    return '\n'.join(lines)+'\n'

def require(cond,msg):
    if not cond: raise Error(msg)

def check_integration(events,branch):
    require(branch==events[0]['integration_branch'], f"Use integration branch {events[0]['integration_branch']}.")

def ancestor(commit, head):
    return git('merge-base','--is-ancestor',commit,head,check=False).returncode==0

def check_owner(s,a,root,branch):
    require(effective(s)=='running','Task is not actively running (stale: explicit recovery required).')
    require(s['owner']==a.agent,'Owner mismatch.')
    require(Path(s['worktree']).resolve()==root and s['branch']==branch,'Use claimed branch/worktree.')

def due(a):
    require(1<=a.lease_minutes<=1440,'Lease must be between 1 and 1440 minutes.')
    return iso(utcnow()+dt.timedelta(minutes=a.lease_minutes))

def cli():
    argv = sys.argv[1:]
    command = []
    if argv and argv[0] == 'monitor':
        if '--' not in argv: raise Error('monitor requires -- followed by a command, without shell expansion.')
        split = argv.index('--')
        command = argv[split+1:]; argv=argv[:split]
        require(bool(command),'Missing monitored command.')
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='cmd',required=True)
    for k in ('init','validate','status','next','export'): sub.add_parser(k)
    x=sub.add_parser('show'); x.add_argument('task')
    x=sub.add_parser('history'); x.add_argument('task',nargs='?')
    x.add_argument('--limit',type=int,default=30)
    for k in ('claim','progress','pause','block','recover','submit','approve','reject','relocate'):
        x=sub.add_parser(k); x.add_argument('task'); x.add_argument('--agent',required=True)
        if k=='claim':
            x.add_argument('--resume',action='store_true'); x.add_argument('--lease-minutes',type=int,default=30)
        else:
            x.add_argument('--note',required=True)
            x.add_argument('--evidence',default='')
            if k in ('progress','pause','block','recover','reject','relocate'): x.add_argument('--next',required=True)
            if k=='progress': x.add_argument('--lease-minutes',type=int,default=30)
            if k=='approve': x.add_argument('--solo',action='store_true')
            if k=='relocate': x.add_argument('--worktree',required=True,help='Absolute path to verified restored worktree')
    x=sub.add_parser('monitor', help='Run command, log stdout/stderr, checkpoint while active')
    x.add_argument('task'); x.add_argument('--agent',required=True)
    x.add_argument('--note',required=True); x.add_argument('--next',required=True)
    x.add_argument('--interval',type=int,default=300)
    a=p.parse_args(argv)
    if a.cmd=='monitor': a.command=command
    return a

def run(a):
    tasks=load_plan()
    if a.cmd=='validate':
        print(f'Valid task DAG: {len(tasks)} tasks'); return
    root,state,branch,head=here()
    with lock(state):
        path=state/'events.jsonl'; events=read_events(path)
        if a.cmd=='init':
            if not events:
                imported=read_events(root/'agent_progress'/'events.jsonl')
                if imported:
                    replay(imported,tasks)
                    require(branch==imported[0]['integration_branch'],'Init imported journal from its designated integration branch.')
                    atomic_write(path,serial(imported)); events=imported
                    print(f'Imported {len(events)} events.')
                else:
                    add(path,events,'init',integration_branch=branch,commit=head)
                    print(f'Initialized journal on integration branch {branch}.')
            else: print(f'Existing journal: {len(events)} events.')
            return
        require(bool(events),'Run init on integration branch first.')
        st=replay(events,tasks)
        if a.cmd=='status': print(show_status(st,tasks,events)); return
        if a.cmd=='next':
            for i,t in tasks.items():
                if st[i]['status'] in {'todo','paused'} and ready(t,st): print(f"{i}\t{st[i]['status']}\t{t['title']}")
            return
        if a.cmd=='export':
            check_integration(events,branch)
            out=root/'agent_progress'
            atomic_write(out/'events.jsonl',serial(events))
            atomic_write(out/'STATUS.md',show_status(st,tasks,events).encode('utf-8'))
            print(f'Exported {len(events)} events to {out}'); return
        if a.cmd=='history':
            require(a.limit>=1,'Limit must be positive.')
            if a.task: require(a.task in tasks,'Unknown task.')
            for e in [e for e in events if not a.task or e.get('task')==a.task][-a.limit:]: print(json.dumps(e,ensure_ascii=False))
            return
        i=a.task; require(i in tasks,f'Unknown task {i}'); t=tasks[i]; s=st[i]
        if a.cmd=='show':
            print(json.dumps({'task':t,'state':{**s,'effective_status':effective(s)},'dependencies_done':ready(t,st)},ensure_ascii=False,indent=2)); return
        require(bool(a.agent.strip()),'Agent ID required.')
        if a.cmd!='claim':
            require(bool(a.note.strip()),'Nonempty note required.')
            if hasattr(a,'next'): require(bool(a.next.strip()),'Nonempty next action required.')
        common=dict(task=i,agent=a.agent)
        extra={k:getattr(a,k) for k in ('note','next','evidence') if getattr(a,k,None)}
        if a.cmd=='claim':
            integration=events[0]['integration_branch']
            require(branch!=integration,'Claim from dedicated worker worktree, not integration branch.')
            worktrees=git('worktree','list','--porcelain')
            require(f'branch refs/heads/{integration}' in worktrees.splitlines(),'Keep designated integration branch checked out in a separate worktree.')
            require(ready(t,st),'Dependencies not DONE.')
            if s['status']=='todo':
                require(not a.resume,'New task: omit --resume.')
                require(not git('status','--porcelain'),'New task must start in a clean worktree.')
                require(ancestor(git('rev-parse',f'refs/heads/{integration}'),head),'New task must start from current integration HEAD.')
            else:
                require(s['status'] in {'paused','blocked'} and a.resume,'Task not claimable. Recover stale or handle review first; use --resume when paused/blocked.')
                require(s['branch']==branch and Path(s['worktree']).resolve()==root,'Resume in original/relocated branch and worktree.')
                require(ancestor(s['last_commit'],head),'Current branch does not contain last checkpoint commit.')
            for other,os_ in st.items():
                if other!=i and os_['status'] in ACTIVE:
                    require(os_.get('branch')!=branch and Path(os_['worktree']).resolve()!=root, 'Worktree/branch reserved by another task.')
            e=add(path,events,'claim',**common,branch=branch,worktree=str(root),commit=head,lease=due(a))
        elif a.cmd in ('progress','pause','block','submit'):
            check_owner(s,a,root,branch)
            if a.cmd=='progress':
                e=add(path,events,'progress',**common,**extra,commit=head,lease=due(a))
            elif a.cmd=='submit':
                require(bool(a.evidence.strip()),'Submit requires test evidence.')
                require(not git('status','--porcelain'),'Submit requires clean worktree; commit evidence/code first.')
                e=add(path,events,'submit',**common,**extra,commit=head)
            else:
                e=add(path,events,a.cmd,**common,**extra,commit=head)
        elif a.cmd=='recover':
            check_integration(events,branch)
            require(effective(s)=='stale','Recover only an expired lease. Verify old worker stopped first.')
            e=add(path,events,'recover',**common,**extra)
        elif a.cmd=='reject':
            check_integration(events,branch)
            require(s['status']=='review','Reject requires submitted task.')
            e=add(path,events,'reject',**common,**extra)
        elif a.cmd=='approve':
            check_integration(events,branch)
            require(s['status']=='review','Approve requires submitted task.')
            require(branch!=s['branch'] and Path(s['worktree']).resolve()!=root,'Approve must be from integration worktree.')
            require(a.agent!=s['owner'] or a.solo,'Same owner review must explicitly use --solo.')
            require(not a.solo or a.agent==s['owner'],'Use --solo only for same owner self-review.')
            require(bool(a.evidence.strip()),'Approval requires evidence.')
            require(ancestor(s['submitted_commit'],head),'Submitted commit not integrated into current HEAD.')
            require(not git('status','--porcelain'),'Approval requires clean integration worktree.')
            e=add(path,events,'approve',**common,**extra,commit=head,solo=a.solo)
        elif a.cmd=='relocate':
            check_integration(events,branch)
            require(s['status'] in {'paused','blocked'},'Relocation requires paused/blocked status.')
            target=Path(a.worktree).resolve()
            require(target.is_dir(),'Target worktree missing.')
            require(Path(git('-C',str(target),'rev-parse','--show-toplevel')).resolve()==target,'Not root of a worktree.')
            require(git('-C',str(target),'symbolic-ref','--short','HEAD')==s['branch'],'Target branch differs.')
            common_target=Path(git('-C',str(target),'rev-parse','--path-format=absolute','--git-common-dir')).resolve()
            require(common_target==state.parent,'Target belongs to different repository.')
            require(ancestor(s['last_commit'],git('-C',str(target),'rev-parse','HEAD')),'Target missing previous checkpoint.')
            for other,os_ in st.items():
                if other!=i and os_['status'] in ACTIVE:
                    require(Path(os_['worktree']).resolve()!=target,'Target already reserved.')
            e=add(path,events,'relocate',**common,**extra,worktree=str(target))
        else: raise Error(f'Unsupported command {a.cmd}')
        print(json.dumps(e,ensure_ascii=False,indent=2))

def monitor(a):
    require(1 <= a.interval <= 300,'Interval must be 1–300 seconds.')
    root,state,branch,head=here()
    # Do not log secrets: callers must pass only safe arguments and use non-secret output.
    log=state/'logs'/f'{utcnow().strftime("%Y%m%dT%H%M%SZ")}-{uuid.uuid4().hex[:8]}.log'
    log.parent.mkdir(parents=True,exist_ok=True)
    label=shlex.join(a.command)
    def checkpoint(note, next_action):
        run(argparse.Namespace(cmd='progress',task=a.task,agent=a.agent,note=note,
            next=next_action,evidence=str(log),lease_minutes=30))
    checkpoint(f'{a.note}; starting command: {label}',a.next)
    try:
        # No shell=True. Stream directly into a persistent local log.
        with log.open('wb') as output:
            try:
                child=subprocess.Popen(a.command,cwd=root,stdout=output,stderr=subprocess.STDOUT)
            except OSError as ex:
                checkpoint(f'Could not start command: {ex}',a.next)
                raise
            try:
                last=time.monotonic()
                while child.poll() is None:
                    time.sleep(min(1,a.interval))
                    if time.monotonic()-last>=a.interval:
                        output.flush()
                        checkpoint(f'Command running; PID {child.pid}; log bytes {log.stat().st_size}; command: {label}',a.next)
                        last=time.monotonic()
            except (KeyboardInterrupt, Error, OSError):
                child.terminate()
                try: child.wait(timeout=10)
                except subprocess.TimeoutExpired: child.kill(); child.wait()
                try: checkpoint(f'Monitor interrupted; child stopped with exit {child.returncode}; inspect descendants if any.',a.next)
                except (Error,OSError) as exc: print(f'Could not record interruption: {exc}',file=sys.stderr)
                return 130
            output.flush(); os.fsync(output.fileno())
        checkpoint(f'Command exited {child.returncode}; inspect actual log for test verdict; command: {label}',a.next)
        print(f'Log: {log}')
        return child.returncode if child.returncode >= 0 else 128-child.returncode
    except OSError as ex:
        raise Error(f'Monitor failed: {ex}') from ex

if __name__=='__main__':
    try:
        args=cli()
        if args.cmd=='monitor': sys.exit(monitor(args))
        run(args)
    except (Error, OSError, ValueError, KeyError) as ex:
        print(f'agentctl: {ex}',file=sys.stderr); sys.exit(1)

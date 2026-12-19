"""Integration tests in a temporary Git repository; never touch user's repo."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE=Path(__file__).resolve().parents[1]
def cmd(cwd,*args,ok=True):
    p=subprocess.run(args,cwd=cwd,text=True,capture_output=True)
    if ok and p.returncode:
        raise AssertionError(f"{args}: {p.stdout}\n{p.stderr}")
    if not ok and p.returncode==0:
        raise AssertionError(f"Expected failure: {args}")
    return p.stdout

def ctl(repo,*args,ok=True):
    return cmd(repo,sys.executable,'.game-agents/tools/agentctl.py',*args,ok=ok)

class TestAgentctl(unittest.TestCase):
    def test_worktree_lifecycle(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d); repo=base/'repo'; repo.mkdir()
            shutil.copytree(SOURCE,repo/'.game-agents',ignore=shutil.ignore_patterns('__pycache__'))
            cmd(repo,'git','init','-b','main')
            cmd(repo,'git','config','user.name','Local pack test')
            cmd(repo,'git','config','user.email','pack-test@example.invalid')
            cmd(repo,'git','add','.')
            cmd(repo,'git','commit','-m','Initial pack')
            self.assertIn('Valid task DAG:',ctl(repo,'validate'))
            ctl(repo,'init'); ctl(repo,'init')
            self.assertIn('M00',ctl(repo,'next'))
            ctl(repo,'claim','M00','--agent','w',ok=False)
            w=base/'worker'; w2=base/'worker2'
            cmd(repo,'git','worktree','add','-b','task/M00',str(w))
            cmd(repo,'git','worktree','add','-b','task/other',str(w2))
            ctl(w,'claim','M01','--agent','w',ok=False)
            ctl(w,'claim','M00','--agent','w')
            ctl(w2,'claim','M00','--agent','other',ok=False)
            ctl(w,'progress','M00','--agent','other','--note','n','--next','n',ok=False)
            ctl(w,'progress','M00','--agent','w','--note','inventory complete','--next','review results','--evidence','local command')
            ctl(w,'monitor','M00','--agent','w','--note','run sample','--next','inspect','--',sys.executable,'-c','print(123)')
            self.assertIn('exited 0',json.loads(ctl(w,'show','M00'))['state']['note'])
            ctl(w,'monitor','M00','--agent','w','--note','expected fail','--next','inspect','--',sys.executable,'-c','import sys; sys.exit(7)',ok=False)
            self.assertIn('exited 7',json.loads(ctl(w,'show','M00'))['state']['note'])
            (w/'inventory.md').write_text('test evidence\n')
            ctl(w,'submit','M00','--agent','w','--note','complete','--evidence','inventory.md',ok=False)
            ctl(w,'pause','M00','--agent','w','--note','dirty file','--next','commit')
            self.assertEqual('paused',json.loads(ctl(w,'show','M00'))['state']['status'])
            ctl(w2,'claim','M00','--agent','w2','--resume',ok=False)
            ctl(w,'claim','M00','--agent','w2','--resume')
            cmd(w,'git','add','inventory.md')
            cmd(w,'git','commit','-m','Inventory result')
            ctl(w,'submit','M00','--agent','w2','--note','completed','--evidence','inventory.md')
            ctl(repo,'approve','M00','--agent','review','--note','verified','--evidence','review',ok=False)
            ctl(repo,'reject','M00','--agent','review','--note','needs refinement','--next','verify again')
            ctl(w,'claim','M00','--agent','w2','--resume')
            ctl(w,'submit','M00','--agent','w2','--note','refined','--evidence','inventory.md')
            cmd(repo,'git','merge','--no-ff','task/M00','-m','Integrate inventory')
            ctl(repo,'approve','M00','--agent','w2','--note','self review','--evidence','review',ok=False)
            ctl(repo,'approve','M00','--agent','review','--note','verified','--evidence','review')
            self.assertEqual('done',json.loads(ctl(repo,'show','M00'))['state']['status'])
            ready=ctl(repo,'next')
            self.assertIn('M01',ready); self.assertIn('M02',ready)
            ctl(repo,'export')
            cmd(repo,'git','add','agent_progress')
            cmd(repo,'git','commit','-m','Export state')
            cloned=base/'clone'
            cmd(base,'git','clone','--branch','main',str(repo),str(cloned))
            self.assertIn('Imported',ctl(cloned,'init'))
            self.assertEqual('done',json.loads(ctl(cloned,'show','M00'))['state']['status'])
            self.assertIn('M01',ctl(cloned,'next'))

    def test_stale_recovery_and_relocation(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d); repo=base/'repo'; repo.mkdir()
            shutil.copytree(SOURCE,repo/'.game-agents',ignore=shutil.ignore_patterns('__pycache__'))
            cmd(repo,'git','init','-b','main'); cmd(repo,'git','config','user.name','Local test')
            cmd(repo,'git','config','user.email','test@example.invalid')
            cmd(repo,'git','add','.'); cmd(repo,'git','commit','-m','Initial')
            ctl(repo,'init')
            w=base/'worker'; moved=base/'restored-worker'
            cmd(repo,'git','worktree','add','-b','task/M00',str(w))
            ctl(w,'claim','M00','--agent','old')
            # Fixture only: simulate a crash past lease expiry with no live writer.
            journal=repo/'.git'/'agent-state'/'events.jsonl'
            events=[json.loads(line) for line in journal.read_text().splitlines()]
            events[-1]['lease']='2000-01-01T00:00:00+00:00'
            journal.write_text(''.join(json.dumps(e)+'\n' for e in events))
            self.assertEqual('stale',json.loads(ctl(w,'show','M00'))['state']['effective_status'])
            ctl(w,'progress','M00','--agent','old','--note','late','--next','none',ok=False)
            ctl(w,'claim','M00','--agent','new','--resume',ok=False)
            ctl(repo,'recover','M00','--agent','coord','--note','verified old worker stopped','--next','restore')
            cmd(repo,'git','worktree','move',str(w),str(moved))
            ctl(moved,'claim','M00','--agent','new','--resume',ok=False)
            ctl(repo,'relocate','M00','--agent','coord','--note','verified relocation','--next','resume','--worktree',str(moved))
            ctl(moved,'claim','M00','--agent','new','--resume')
            ctl(moved,'block','M00','--agent','new','--note','synthetic blocker','--next','resolve')
            self.assertEqual('blocked',json.loads(ctl(repo,'show','M00'))['state']['status'])
            ctl(moved,'claim','M00','--agent','new','--resume')
            self.assertEqual('running',json.loads(ctl(repo,'show','M00'))['state']['status'])

    def test_concurrent_claim(self):
        with tempfile.TemporaryDirectory() as d:
            base=Path(d); repo=base/'repo'; repo.mkdir()
            shutil.copytree(SOURCE,repo/'.game-agents',ignore=shutil.ignore_patterns('__pycache__'))
            cmd(repo,'git','init','-b','main'); cmd(repo,'git','config','user.name','Local test')
            cmd(repo,'git','config','user.email','test@example.invalid')
            cmd(repo,'git','add','.'); cmd(repo,'git','commit','-m','Initial')
            ctl(repo,'init')
            roots=[base/'w1',base/'w2']
            for ix,w in enumerate(roots): cmd(repo,'git','worktree','add','-b',f'task/{ix}',str(w))
            procs=[subprocess.Popen([sys.executable,'.game-agents/tools/agentctl.py','claim','M00','--agent',f'w{ix}'],cwd=w,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for ix,w in enumerate(roots)]
            for p in procs: p.communicate(timeout=20)
            self.assertEqual(1,sum(p.returncode==0 for p in procs))
            self.assertEqual('running',json.loads(ctl(repo,'show','M00'))['state']['status'])

if __name__=='__main__': unittest.main()

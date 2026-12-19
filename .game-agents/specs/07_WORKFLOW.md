# Durable execution protocol

## Source of truth
The initial DAG is tasks.json. The event journal is append-only JSONL in the common Git directory (`agent-state/events.jsonl`), so all worktrees of one repository share ownership and status. An OS file lock serializes changes. Never edit/delete the journal by hand. The journal stores timestamps UTC, owner, task, branch, worktree, lease, checkpoint note, next action, evidence and commit when available. `status`, `show`, `history`, `next` replay the journal, rather than relying on a chat session. `agent_progress/events.jsonl` and `agent_progress/STATUS.md` are Git-trackable exported copies for moving to another machine or recovery from repository loss. Only coordinator writes/commits/pushes these copies; workers read the live journal. Keep the two paths under regular backup; export frequently. Never use independent clones concurrently unless a separate shared coordinator manages all claims. Git commits preserve code; notes do not preserve unsaved editor buffers.

## Roles
Coordinator owns task dependencies, integration, shared project files, decisions, status exports. Worker owns a specific claimed task and scoped files. Reviewer evaluates changes and tests independently if a second agent exists. Solo operation must record self-review expressly (no fake independent approval). No prompt requires a particular LLM API; use host's available tool or sessions; don't invent subagent capability. Use stable IDs (e.g. coord, physics-01, npc-01).

## Start and progress
```bash
python .game-agents/tools/agentctl.py init
python .game-agents/tools/agentctl.py status
python .game-agents/tools/agentctl.py next
python .game-agents/tools/agentctl.py show M00
```
For a ready task create a unique branch and worktree from a verified integration commit, e.g. `git worktree add ../nightshift-M00 -b task/M00` (when on integration branch; use explicit start commit otherwise). Execute worker commands INSIDE that worktree, not the integration worktree:
```bash
python .game-agents/tools/agentctl.py claim M00 --agent build-01
python .game-agents/tools/agentctl.py progress M00 --agent build-01 --note "Toolchain inventory started" --next "Check engine path and compiler"
python .game-agents/tools/agentctl.py progress M00 --agent build-01 --note "Compiler verified" --next "Create build wrapper" --evidence "Docs/TestReports/M00.md"
```
Claim observes current branch/worktree, rejects detached HEAD and a second active claim in that branch or worktree. Coordinator and workers use unique branches. Default lease 30 minutes; progress extends it, also via heartbeat (progress with truthful status) while running. Long builds: note before launch, check process/poll within interval. Never claim completed/review task. An expired running lease is shown as STALE; not auto reassigned. Stale recovery requires checking old process, checking branch/worktree, examining uncommitted changes, last log and explicit recover command. Do not recover merely because time elapsed.

For builds/tests or other long commands, prefer the built-in monitor wrapper (no shell expansion):
```bash
python .game-agents/tools/agentctl.py monitor M00 --agent build-01 --note "Verify Python" --next "Inspect result and update report" -- python --version
```
Replace the example command with the actual build/test executable and arguments. Monitor records start, child PID/heartbeat at up to 5-minute intervals, merged stdout/stderr in a unique log under the shared Git state directory, and actual exit code. It returns the child's exit code. Read the log and create a durable evidence report; exit code alone is not proof that all engine tests pass. Logs are local and do not auto-export — archive necessary sanitized evidence into Git. Do not monitor commands containing secret arguments or sensitive output. A hard crash may leave a child running; verify the process before recovering its lease.

Each checkpoint MUST answer:
- What changed/did not change? Files and current branch/commit if relevant.
- What is running or finished? Evidence including actual result/exit code or "not run".
- What precisely happens next? Exact path/command where useful.
- Any blocker or deviation? Include in note and create ADR if needed.

Make small, logically scoped Git commits. Record commit hash in progress (tool captures HEAD by default); commit untracked source/evidence approved for Git, do not commit secrets or generated caches. For interruptions:
```bash
python .game-agents/tools/agentctl.py pause M00 --agent build-01 --note "Stopped after toolchain inventory; changes uncommitted: Docs/..." --next "Inspect diff and run remaining commands"
python .game-agents/tools/agentctl.py block M00 --agent build-01 --note "UE not installed or accessible" --next "Install compatible UE or supply UE_ROOT"
```
Paused or blocked tasks retain original worktree and branch; resume in SAME worktree/branch (new agent id permitted after checking no worker still running). Use claim with --resume; for blocked tasks explicitly verify the blocker resolved. Do not expand or overwrite previous changes. After an expired lease, coordinator (not worker) can `recover M00 --agent coord --note "Verified old process stopped; inspected git status; checkpoint follows..." --next "Resume in existing worktree"` then worker claims --resume there. Never run two writers in the old worktree.

## Integration workflow
Worker: commit all changes, record test report and command/result. Submit only on a clean worktree and when acceptance is met:
```bash
python .game-agents/tools/agentctl.py submit M00 --agent build-01 --note "Implemented and committed ..." --evidence "Docs/TestReports/M00.md; commands/exit results ..."
```
Submit puts task into REVIEW; dependent tasks remain unavailable. Reviewer checks diff, actual test evidence, licensing, interfaces, flags any missing runtime testing. If changes needed: `reject M00 --agent review-01 --note "...what failed..." --next "Fix ..."`; original branch can resume. If accepted, coordinator merges reviewed branch into designated integration branch preserving the submitted commit (no squash/rebase that invalidates recorded SHA) and reruns integration gates. From the integration worktree (NOT the worker worktree):
```bash
python .game-agents/tools/agentctl.py approve M00 --agent review-01 --note "Reviewed and integrated; tests ..." --evidence "Docs/TestReports/M00.md; integrated smoke test..."
python .game-agents/tools/agentctl.py export
git add agent_progress/
git commit -m "docs: checkpoint agent progress"
```
Approve verifies submitted SHA is an ancestor of integration HEAD and current worktree/branch differs from worker's; actual reviewer identity/evidence quality still depend on agents. If solo, approve with same owner id and `--solo` and include self-review note. If external branch review available, retain review evidence. Do not approve on worker branch. Review rejections preserve code and notes; do not overwrite history. Treat build/tests broken by integration as review failures and correct without destructive resets; if already approved, open a follow-up task with amended plan.

## Export and resume
Export whenever a task changes phase, before ending coordinator session, and after integration. Export both files atomically per file; JSONL is authoritative (STATUS.md is human-readable view). On another clone with no live journal, `init` automatically imports exported events if present; never merge competing journals automatically. If branch missing after move, fetch/restore exact recorded branches and worktree metadata; do not pretend changes exist. Tool `relocate` allows coordinator to update recorded worktree path for paused/blocked task only, after verifying recorded branch and history. Uncommitted changes lost from the old machine cannot be restored by journal; export/backup or WIP commit before migration.
`status` and `history` show live state; `show` includes last note and next step. `next` lists ready tasks only if all dependencies are DONE; includes paused tasks but not blocked, review or stale. Use `show` to see resume context.

## Plan changes
Stable task IDs and prereqs; coordinator may append tasks.json entries via reviewed commit, never delete/reuse journal IDs. Use `validate` to detect invalid graph. Sync plan through integration branch before assigning new tasks; don't assign from stale worktree. Keep shared interfaces and task ownership in scope. Worktrees are based on latest valid integration. Document milestone scope/target changes in ADR.

## Honest limits
OS lock + Git common dir state coordinates processes on one machine/filesystem. The tool records discrete events, not every CPU instruction. It does not launch agents, restore model memory or run UE tests automatically. An active lease is an advisory workload claim, not process supervision. A hard crash may omit the last in-flight step; last durable journal entry, Git diff, commits and logs enable recovery. Exported snapshot may lag live journal until coordinator exports. Keep frequent backups. Don't store sensitive values in notes, logs or exported reports.

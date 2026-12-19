# SESSION RECOVERY

Do not restart the project or create duplicate tasks. Read AGENTS.md and workflow; run agentctl init, status, next, history (and show for selected tasks). Use git worktree list, git status in relevant worktree, git log and git diff; inspect existing build logs, test reports, ADR, exported snapshots. Verify physical files/commits, not only old notes. Summarize actual state and blockers, then continue action.

- DONE: do not repeat unless regression discovered; preserve history, add fix task with dependency.
- REVIEW: inspect actual submitted commit and tests; finish review and integration or reject.
- RUNNING: if same process/owner is active, continue and checkpoint; do not steal. If lease stale, explicitly verify process stopped, inspect dirty files and branch, then coordinator recover and claim --resume in that worktree.
- PAUSED/BLOCKED: inspect last checkpoint and outstanding diff; verify blocker resolved if any, claim --resume on same branch/worktree. If new clone/path, coordinator restores branch/commits and uses relocate only after verification.
- TODO: select from next respecting prereqs and file scope.

Never blindly reset, clean or apply a stash. If event journal absent and exported snapshot exists, init imports it; verify it matches branches and actual files before continuing. If neither exists, report missing state and reconstruct only from verifiable Git history and checklists with explicit notes; don't claim previous completion without evidence.

Record resumed action and next command in journal. At session end, pause/block if work remains; export and commit status via coordinator. Include exact continuation instructions when handing off.

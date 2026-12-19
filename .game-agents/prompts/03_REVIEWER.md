# REVIEWER AND RELEASE GATE

Review independently when possible. Read task acceptance, specs, source diff, test evidence, actual build/log/commit. Verify correctness, error handling, units, threading, deterministic inputs/tolerances, memory/performance, domain contracts, user permissions, originality and asset provenance. Evaluate behavior in engine, not just code style. Compile and run appropriate tests where available. For runtime-dependent task, unexecuted tests block approval.

Review checklist:
- Meets acceptance with reproducible commands, actual results and commit? Confirms test fixture realistic and numerical bounds documented?
- Does code fail safely on invalid inputs/missing assets/high delta, avoid double forces, avoid setting transforms for physically active NPCs?
- Has lower LOD transition, streaming, save identity, performance or accessibility been affected?
- No unexplained changes to target or baseline; no masked errors, excessive generated files, secrets, copied assets?
- No overlapping worktree changes or stale dependencies? Gate verified on integration HEAD?

Return findings sorted P0 crash/corruption/blocker, P1 incorrect must-fix, P2 improvement, P3 minor. Include path, reproducible condition, expected vs actual. Reject with exact fix/test for P0/P1. Accept only with evidence, then coordinator integrates (preserve SHA) and reruns relevant tests before approve. If solo, record that review is self-review. Never invent "independent review" or claim a result you didn't measure.

# Pack validation

The pack author verified in a temporary Linux workspace with local Git and Python:
- task graph parsing, unique task IDs, dependencies, cycle detection and prompt/spec file paths (48 tasks);
- 3 automated integration tests, all passed: task lifecycle with rejected invalid/duplicate claims, dependency gates, dirty-submit rejection, ownership, pause/resume, review rejection, approval after actual Git merge, progress export and import into a new clone; concurrent claim race; simulated expired lease, explicit recovery, worktree relocation and blocked/resumed task;
- monitored command success and nonzero exit recording, covered in lifecycle test.

Run locally:
`python .game-agents/tools/agentctl.py validate`
`python .game-agents/tests/test_agentctl.py`

No Unreal Engine game project was built or executed during creation of this pack. Windows-specific file locking branch, UE runtime, physics fidelity, packaged game, console support and target performance are not validated by these tests. These are future implementation tasks and gates. Python tool coordinates local worktrees; it does not create external LLM sessions. Prompts are mostly technical English to keep identifiers and role instructions consistent; the startup guide is Polish.

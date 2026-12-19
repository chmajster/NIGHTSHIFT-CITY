# 04_BUILD_ENGINE — Build and tools

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 01_ARCHITECTURE, 06_QUALITY (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Detect actual UE installation and compiler, verify compatible project/plugins, generate minimal C++ project only if repo empty. Create repeatable build/editor/run/automation wrappers for local Windows and optional CI Linux where supported, clear missing-engine error. Keep source and engine-derived files separate. Setup Git ignore/LFS policy, no external pushes.

## Acceptance
Compiles editor and game targets, opens minimal scene/smoke or documents blocker; clean clone reproducible; record exact commands and logs.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

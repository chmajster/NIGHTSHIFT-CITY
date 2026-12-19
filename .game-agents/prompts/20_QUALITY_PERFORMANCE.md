# 20_QUALITY_PERFORMANCE — QA and performance engineering

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 06_QUALITY, 02_PHYSICS (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Automate build and domain scenario runner, run repeatable physics/AI/weather/mission/save regressions, profile game/render/physics threads, GPU/memory/streaming, optimize measured bottlenecks. Run soak and manual accessibility checks; avoid changing tests just to pass.

## Acceptance
Reports with actual p95/1% low and hardware; no critical regressions; reproducible failures and regression tests; untested gates explicitly blocked.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

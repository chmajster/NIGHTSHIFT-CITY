# 06_PHYSICS_LAB — Physics laboratory

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 02_PHYSICS, 06_QUALITY (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Author test tracks and reusable automation for acceleration, braking, skidpad, suspension sag, coast, ramps, collisions and 30/60/120 fps comparison (real capped or measured cadence), instrument data capture. Use isolated test fixtures, calibrate units, compare repeat runs; define seed, input traces and tolerances.

## Acceptance
Repeatable metrics with real evidence, no non-finite states; baseline reports with thresholds and variance; no fake tests or fixed output.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

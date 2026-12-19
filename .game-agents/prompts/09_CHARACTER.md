# 09_CHARACTER — Character movement and animation

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 02_PHYSICS, 05_GAMEPLAY_PERSISTENCE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement player controller, grounded/airborne movement, acceleration/braking, slopes, steps, crouch as appropriate, input and camera. State-driven animation, IK/foot planting; distinguish capsule physics and cosmetic skeleton. Implement collision/recovery and smooth mode transitions.

## Acceptance
Pass course with stairs, curb, slopes, uneven terrain; motion stable across frame rates and no invalid modes; original animations or documented placeholders.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

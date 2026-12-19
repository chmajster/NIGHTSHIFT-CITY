# 16_GAMEPLAY — Original missions and interactions

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 00_VISION, 05_GAMEPLAY_PERSISTENCE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement data-driven objectives, interaction validation, state/reward transitions, failure/retry handling, courier/vehicle delivery and roadside assistance scenario. Prefer systemic interaction from actual world and vehicles. No copied mission, dialogue, map or brands.

## Acceptance
End-to-end objective completion/failure/retry with correct state, no softlocks, survives save/load and weather changes.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

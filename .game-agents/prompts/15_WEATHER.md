# 15_WEATHER — Weather and environment simulation

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 04_WEATHER_WORLD, 02_PHYSICS (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement clock/weather state, smoothly varying rain/clouds/temp/wind/fog, wetness accumulation/drainage/evaporation, surface sampling and visual/audio outputs. Keep numeric inputs bounded. Couple to vehicle friction and NPC perception via interfaces, not direct dependencies.

## Acceptance
Clear/rain/fog progression, wet/dry braking difference, visibility/routine changes, save roundtrip and parameter bounds.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

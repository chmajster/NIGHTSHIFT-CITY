# 13_PEDESTRIAN_AI — Pedestrians and reactive AI

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 03_NPC_TRAFFIC, 04_WEATHER_WORLD (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement navigation goals/routines, sidewalks, crossing signals, local avoidance, perception, interactions and hazards/weather response. Use bounded decision tick. Avoid perfect knowledge, repeated replanning and stereotype-driven behavior.

## Acceptance
Crossing, shelter, blocked routes and reactions tested; stable IDs; no pathological loops or crowd clipping beyond documented tolerances.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

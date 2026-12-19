# 14_POPULATION_LOD — Population, LOD and scheduling

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 03_NPC_TRAFFIC, 06_QUALITY (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement spawn budgets and population archetypes, day/night demand, near/far sim fidelity transitions, identity continuity and offscreen approximation. Profile before optimizing, keep far behavior consistent with near paths.

## Acceptance
Measure 100/300 or calibrated density scenarios, CPU/memory, seamless promotion and despawn; state persists across streaming.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

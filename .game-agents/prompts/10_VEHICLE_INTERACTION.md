# 10_VEHICLE_INTERACTION — Occupancy and impacts

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 02_PHYSICS, 05_GAMEPLAY_PERSISTENCE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement interaction eligibility, seats and enter/exit state machine, safe blocked-exit checks, vehicle possession transfer, state restore. Implement damage states from measured impulse/severity; avoid double damage and physically impossible recovery, optional ragdoll when justified.

## Acceptance
Automated possession roundtrip, blocked seat/exit, collision outcomes, save/restore occupied state and clean input transitions.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

# 17_PERSISTENCE — Save and schema migration

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 05_GAMEPLAY_PERSISTENCE, 01_ARCHITECTURE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Persist versioned snapshots, stable IDs, player state, vehicle, weather/clock, missions and world deltas. Atomic replace/backup and corruption detection, migration, restoration order, safe physical reinitialization. Avoid transient pointer serialization.

## Acceptance
Roundtrip across restart, corruption/older schema cases, occupied vehicle and mission mid-stage; actual packaged save path.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

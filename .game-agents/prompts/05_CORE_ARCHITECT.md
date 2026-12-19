# 05_CORE_ARCHITECT — Core systems

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 01_ARCHITECTURE, 06_QUALITY (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement narrow typed contracts: stable IDs, simulation time, surface sample provider, events, configuration, telemetry and subsystem lifecycles. Plan actual module division, avoid dependency cycles, define runtime vs presentation boundaries. Review upstream engine support before choosing thread/tick approach.

## Acceptance
Unit/contract tests for lifecycle, conversions, serialization IDs, invalid config and time; no cyclic dependencies; ADR and integration smoke.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

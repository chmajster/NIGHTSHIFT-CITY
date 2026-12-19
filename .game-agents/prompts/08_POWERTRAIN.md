# 08_POWERTRAIN — Powertrain and controls

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 02_PHYSICS, 01_ARCHITECTURE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement data-driven engine torque/RPM, drivetrain, gears, controls, brake bias and optional assists. Input to forces, not instant velocity. Test reverse, drive, park, stall/gear shift and low-speed guards; verify drag not double-counted.

## Acceptance
0–100/braking within agreed archetype targets; inspect RPM and wheel slip, repeat tests, no impossible energy injection.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

# 07_VEHICLE_DYNAMICS — Vehicle chassis and tires

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 02_PHYSICS, 01_ARCHITECTURE (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement baseline generic chassis/rigid-body setup, mass/inertia, wheel geometry, collision, suspension and tire slip/combined grip using available Chaos features. Separate surface provider from vehicle. Verify suspension sag/loads; handle low speed, curb and timestep. No duplicate contact forces or transform-driven movement.

## Acceptance
Calibrated sag, skidpad, coast, collision and frame rate comparisons; telemetry actual units.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

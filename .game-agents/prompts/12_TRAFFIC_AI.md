# 12_TRAFFIC_AI — Traffic and vehicle AI

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 03_NPC_TRAFFIC, 02_PHYSICS (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Implement lane routing, path-follow controller using vehicle input, safe following distances, signals/yields, junction reservations, queue recovery, avoidance and bounded perception. Adjust driving to visibility and grip. Controlled tests for lights, crossing, congestion and roadblocks.

## Acceptance
No nominal controlled violations/collisions, recovered or explained stuck state, test data per scenario; no visible teleport and budget measured.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

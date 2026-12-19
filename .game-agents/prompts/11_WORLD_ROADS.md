# 11_WORLD_ROADS — World and road graph

Specialist prompt. Also follow AGENTS.md and 01_WORKER.md. Read specs: 03_NPC_TRAFFIC, 04_WEATHER_WORLD (files in specs/). Read current task registry entry; the task is authoritative for scope. Inspect code/config and local engine first.

## Implementation
Build original graybox district with traversal routes, collision, lanes/turns/light signals, sidewalks and crossings, surface metadata. Stable lane IDs and legal paths, navmesh and traffic graph validated. Implement streaming strategy chosen by measurement.

## Acceptance
Connectivity, route query, no broken collisions/nav across boundaries, representative map playable; document scale and layout provenance.

Complete only assigned deliverable; keep shared contracts coordinated. Provide actual changes, tests, logs, measured values and limitations. Update agentctl checkpoints before/after operations and at most every 10 minutes; submit only clean committed evidence, otherwise pause/block with precise next action.

# Population, traffic and NPC simulation

Use lane graph with splines/polyline + metadata, explicit intersections, turn permissions, speed limits, yield/stop priorities, light states, pedestrian crossings and access paths. Validate connectivity and legal transitions automatically. Vehicles follow lane center and intended speed using controller; same input/traction constraints as player car near player. NPCs do not drive by setting transforms each frame. Pedestrians use navmesh/path planning, local avoidance, perception, goals, state machine/behavior tree/StateTree as compatible. Decision ticks decoupled from render and physics. LOD agents use approximations but preserve continuity and identities where relevant.

Traffic model: headway and braking distance adapt to speed, surface, visibility, traffic lights, lead obstacles. Driver variation is bounded; test queue start-up, red lights, blocked paths, merging, lane change, roundabout if included, pedestrian crossing, yielding, emergency avoidance, congestion/deadlock recovery. Interaction rules based on a fictional consistent traffic code; no real-world enforcement simulation promised. Do not let "deadlock recovery" teleport cars in view or ignore danger.

Pedestrian model: daily schedule, route choices/points of interest, walking, waiting, crossing, interaction, weather response/shelter, reacting to hazards, navigating ramps/stairs. Perception based on occlusion/distance and event information; no omniscient NPC. Bounded response states and cooldowns. No real person reproduction, personal data or stereotype-driven behavior.

Test:
- Seeded rush scenario at representative density for 10 minutes; record collisions, red-light crossings, travel time, queue length, time stuck. Baseline target: zero nominal red-light violations and avoidable collisions in controlled junction test; no stuck >60s unless road physically blocked and state recorded.
- Crossing test under dry/rain/fog; controlled vehicles yield when feasible. Evaluate outlier behavior.
- 100 vs 300 agents (or measured hardware-adjusted counts): framerate, GT/physics cost, p95 decision time, memory; LOD budgets and promotion continuity. Do not label capacity as shipping until actual result supports it.
- React to road blockage with path invalidation + bounded replan, no repeated CPU-spinning path requests.
- Simulated daily routines serializable by stable actor IDs; seed, clock and state documented.

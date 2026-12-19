# Backlog — human-readable index

Canonical task registry: tasks.json. Use agentctl next/show to see current readiness, status and acceptance. Default completion target: M4G. M5 requires a bounded expansion decision.

## M0

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M00 | Inventory and build feasibility | — | 04_BUILD_ENGINE |
| M01 | Bootstrap runnable UE project | M00 | 04_BUILD_ENGINE |
| M02 | Architecture and measured interfaces | M00 | 05_CORE_ARCHITECT |
| M03 | Core services and contract tests | M01, M02 | 05_CORE_ARCHITECT |
| M04 | Automation and evidence pipeline | M01, M02 | 20_QUALITY_PERFORMANCE |
| M05 | Gate: working foundation | M03, M04 | 21_RELEASE_EXPANSION |

## M1

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M10 | Physical test level and telemetry fixtures | M05 | 06_PHYSICS_LAB |
| M11 | Player movement and input | M05 | 09_CHARACTER |
| M12 | Baseline vehicle body and suspension | M10 | 07_VEHICLE_DYNAMICS |
| M13 | Powertrain and braking | M12 | 08_POWERTRAIN |
| M14 | Tire handling and surfaces | M13 | 07_VEHICLE_DYNAMICS |
| M15 | Character animation, IK and collision response | M11 | 09_CHARACTER |
| M16 | Seat occupancy / driving controls | M11, M13 | 10_VEHICLE_INTERACTION |
| M19 | World rigid-body objects and material contacts | M10, M12 | 22_WORLD_DYNAMICS |
| M17 | Physics and collision calibration suite | M14, M15, M16, M19 | 06_PHYSICS_LAB |
| M18 | Gate: movement and vehicle sandbox | M17 | 21_RELEASE_EXPANSION |

## M2

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M20 | Original district graybox | M18 | 11_WORLD_ROADS |
| M21 | Road and lane graph | M20 | 11_WORLD_ROADS |
| M22 | Navigation and streaming | M21 | 11_WORLD_ROADS |
| M23 | Traffic path following and headway | M21, M14 | 12_TRAFFIC_AI |
| M24 | Signal and junction traffic | M23 | 12_TRAFFIC_AI |
| M25 | Pedestrian navigation and routine | M22, M11 | 13_PEDESTRIAN_AI |
| M26 | Crossing and vehicle/pedestrian interaction | M24, M25 | 13_PEDESTRIAN_AI |
| M27 | Time and weather core | M18 | 15_WEATHER |
| M28 | Weather effects on physical and AI systems | M27, M26 | 15_WEATHER |
| M29 | Population and simulation LOD | M22, M26, M28 | 14_POPULATION_LOD |
| M2G | Gate: living district | M29 | 21_RELEASE_EXPANSION |

## M3

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M30 | Interaction and mission state contracts | M2G | 16_GAMEPLAY |
| M31 | Vehicle collision damage and recovery | M2G | 10_VEHICLE_INTERACTION |
| M32 | Persistence foundation | M30, M31 | 17_PERSISTENCE |
| M33 | Courier/delivery mission | M30, M31 | 16_GAMEPLAY |
| M34 | Roadside assistance systemic interaction | M33 | 16_GAMEPLAY |
| M35 | Save integration and mid-mission restore | M32, M34 | 17_PERSISTENCE |
| M36 | HUD/map/settings/accessibility | M30 | 18_PRESENTATION |
| M37 | Weather and vehicle audio/FX | M28, M31 | 18_PRESENTATION |
| M38 | Original action sandbox and reactive city consequences | M31, M34, M35 | 23_ACTION_GAMEPLAY |
| M3G | Gate: complete gameplay loop | M35, M36, M37, M38 | 21_RELEASE_EXPANSION |

## M4

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M40 | Original vertical-slice environment art | M3G | 19_ART_CONTENT |
| M41 | Original vehicle/character asset polish | M3G | 19_ART_CONTENT |
| M42 | Simulation performance profiling | M40, M41 | 20_QUALITY_PERFORMANCE |
| M43 | Integrated regression and soak | M42 | 20_QUALITY_PERFORMANCE |
| M44 | Package and clean-install smoke | M43 | 21_RELEASE_EXPANSION |
| M4G | Gate: vertical slice ready | M44 | 21_RELEASE_EXPANSION |

## M5

| ID | Task | Dependencies | Specialist |
|---|---|---|---|
| M50 | Bounded expansion planning | M4G | 21_RELEASE_EXPANSION |
| M51 | Additional vehicle archetypes | M50 | 07_VEHICLE_DYNAMICS |
| M52 | District and mission expansion | M50 | 16_GAMEPLAY |
| M53 | Console feasibility and platform abstraction | M50 | 21_RELEASE_EXPANSION |
| M5G | Gate: expansion regression | M51, M52, M53 | 21_RELEASE_EXPANSION |


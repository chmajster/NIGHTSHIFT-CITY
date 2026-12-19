# Architecture and interfaces (proposed; ADR before changes)

Unreal Engine 5, C++ modules with reflected data assets where appropriate; Blueprint config/presentation, not duplicated business logic. Detect actual engine/SDK first. Choose minimum build-compatible APIs and record versions. World Partition or a simpler streaming solution selected by measured vertical-slice needs. Enhanced Input/Chaos vehicles/navigation/weather rendering plugins only if available and compatible. Do not hardcode vendor paths or assume plugins active. Build scripts discover UE_ROOT or documented installed path.

## Boundaries and ownership
| Domain | Responsibilities | Key contract (conceptual, verify API) |
|---|---|---|
| Core | startup/config/tags, simulation clocks, IDs, event routing | stable entity ID; sim time; typed world events |
| Physics | calibrated units, test track, surface/weather signals | surface sample: friction/wetness/temp/snow; test telemetry |
| Player | character movement/animation/input/camera, interactions | input intent; locomotion state; interaction request/result |
| Vehicle | powertrain/chassis/suspension/tires/control/damage | driver intent; vehicle telemetry; occupancy; contact |
| World | road graph, streaming, zones, POIs | lane/segment IDs, legal transitions, surface data |
| Agents | traffic/pedestrians/schedules/response, LOD/crowds | perceived state; desired motion; no direct physics bypass |
| Weather | clock, wind/rain/fog/temp, wetness, visibility | versioned weather snapshot; sampled conditions |
| Gameplay | tasks, economy optional, inventory, response simulation | event/mission state; data-driven objective |
| Persistence | save schema, durable IDs, migrations | versioned snapshot and restore rules |
| Presentation | audio, HUD, accessibility, FX, art | read domain state; never authoritative |
| Quality | automation, replay, static validation, performance | test fixtures/metrics, baselines, reports |

Module names are proposals; choose concrete names after bootstrap. Avoid cyclic dependencies: core types → domain services → gameplay orchestration → presentation. No direct weather-to-vehicle implementation dependency: vehicle queries surface/environment interfaces, weather modifies data providers. Use C++ interfaces or explicit services only where useful; do not make a monolithic singleton.

## Contracts to agree first
- Native UE spatial unit cm; expose telemetry using explicit SI conversions, no mixed-unit implicit arithmetic. Angle/unit conventions documented.
- Frame delta vs simulation step explicit, cap accumulation on hitch, choose physics substeps/async tick only after verifying engine support; no variable delta integrator for custom critical forces. Use built-in collision/solver unless benchmark proves need for replacement. Force application on appropriate thread and boundary; no cross-thread direct UObject writes.
- Versioned runtime configuration/data assets with sensible limits; no gameplay constants scattered across source.
- Authoritative near-player physical objects; lower-fidelity far actors use compatible intent/approximation, reconcile when promoted. No frequent spawning/despawning in view.
- Stable IDs survive streaming/load; no actor-pointer serialization; avoid saving transient solver state as guaranteed deterministic.
- Structured telemetry CSV/JSON: build id, engine version, config, seed, scenario, sim time, delta, speed, acceleration, state, failures. Store modest samples and aggregated baseline; large runs gitignored.
- Reusable automated functional levels: flat road, ramp, skidpad, braking strips, junction, crossing, weather sample, save roundtrip, streaming boundary. Never rely on playing an unrecorded scene to claim a test pass.

## Repo layout (adapt to actual project)
Source/<Project>/..., Config/, Content/{Core,Characters,Vehicles,World,AI,Weather,Missions,UI,Audio,Tests}, Tests/, Scripts/, Docs/{ADR,Design,TestReports,AssetManifest}, .game-agents/, agent_progress/. Integrator controls .uproject, target/build files, shared config and plugin list. Use Git LFS if available for binary assets; document limitations and keep generated cache/Binaries/Intermediate/DerivedDataCache/Saved out of Git (except deliberately exported evidence). Do not point LFS at non-existent server or push without authorization.

## Contract changes
Write ADR: problem, options, chosen approach, implications/migration, tests, rollback. Coordinate upstream/downstream before changing shared interfaces. Minimize provisional abstractions; a runnable spike plus contract tests is preferred.

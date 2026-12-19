# ADR 002 | Runtime boundaries

2026-12-19, M02 on f607398. Proposed for peer review. Core owns shared types. The coordinator owns build rules and config.

## Dependency rule

Use one NightshiftCity runtime module until a measured compile cost or packaging boundary warrants separate binaries. This avoids early build dependencies but requires review of includes. Under Source/NightshiftCity each folder can import only the listed project folders. Each row points strictly upward.

| Folder | Imports | Responsibility |
|---|---|---|
| Core | none | Value types, provider interfaces, identity, clock and event queue |
| Environment | Core | World, weather, lanes and surface sampling |
| Motion | Core | Character, props and vehicle solver adapters |
| Agents | Core | Perception and driving or walking intent |
| Gameplay | Core, Environment, Motion, Agents | Wire providers and consumers, interactions and missions |
| Persistence | Core, Gameplay | Read and restore versioned gameplay snapshots |
| Presentation | Core, Gameplay | Input requests, HUD, audio and effects |

Gameplay passes read-only samples to Motion and Agents. Persistence calls Gameplay restore. Gameplay never calls Persistence. Presentation requests enter through Gameplay. Keep tests in Tests/Core with compiled automation adapters inside the module. Place domain assets under Content and settings in Config. Require a Docs/AssetManifest entry using the supplied CSV template before importing any binary, including original placeholders. Record author, rights, attribution, generation and import settings. Exclude generated caches and local logs. Commit small sanitized reports under Docs/TestReports.

## Version 1 contracts

- Core allocates an FGuid once per spawned persistent entity. Authored entities carry saved IDs. Reject zero and duplicate IDs, serialize as 32 hex digits and parse with ParseExact. Streaming detaches the live object while retaining the ID. Restore by ID after spawning, never by pointer.
- A world-scoped owner initializes providers and queues on the game thread. Unsubscribe and clear on world teardown, forwarding subsystem lifecycle calls to Super. Queue typed events with source ID, simulation step, sequence and immutable payload. Deliver FIFO after the step. Events emitted by handlers wait for the next step. Count overflow and fail the scenario if capacity is exceeded.
- Convert UE cm and cm/s to m and m/s by dividing by 100. Preserve UE axes and positive rotation direction. Convert degrees to radians at the adapter. Use seconds, kg, N and N m in contracts. Reject unsupported config versions, nonfinite numbers and invalid ranges before replacing active config.
- Core advances simulation logic in 1/60 s steps with a maximum of six per frame. Clamp accepted delta to 0.1 s and report discarded excess. Preserve fractional remainder. Pause holds time. Reject negative or nonfinite delta. Calendar acceleration affects weather and schedules only.
- Gather intent before physics and publish observations after physics. Chaos owns contacts and impulses. The logic clock does not step the solver. Measure substep cost and stability before enabling 120 Hz. Pass value snapshots across threads and reserve UObject mutation for the game thread.
- Environment samples by world position in metres and step. Return explicit unavailable status or surface ID, nonnegative friction coefficient, wetness and snow fractions in [0,1], temperature in Celsius and nonnegative visibility in metres. Reject stale or invalid samples and flag missing ground. Never infer dry contact.
- Quality drains bounded telemetry buffers outside solver callbacks. JSON lines carry schema, build, engine, config, seed, scenario, entity ID, step, sim_s, delta_s, speed_mps, acceleration_mps2 (signed longitudinal), state and failures. Capture dropped sample count. Reject incomplete runs as calibration evidence.

## Verification and rollback

Local UE 5.8.4 CL 58902052 declarations checked under Engine/Source/Runtime with PowerShell Select-String.

| Header | Observed symbols |
|---|---|
| Core/Public/Misc/Guid.h | NewGuid, ParseExact |
| Engine/Public/Subsystems/WorldSubsystem.h | UTickableWorldSubsystem Initialize and Deinitialize |
| Engine/Classes/Engine/EngineBaseTypes.h | TG_PrePhysics, TG_PostPhysics |
| Engine/Classes/PhysicsEngine/PhysicsSettings.h | MaxSubstepDeltaTime, MaxSubsteps |

M03 tests 100 cm = 1 m, ID roundtrip and conflicts, pause, a 1 s hitch, invalid config, missing surface, deferred event delivery and teardown across two worlds. M04 verifies failure propagation and report collection. M17 measures stopping distance at 30/60/120 fps across three repeats each against the provisional 5% tolerance. Header checks provide no runtime or performance evidence.

No persisted data exists at adoption. If a folder must split out, retain Core value types and move only its adapter. Revert the split if it adds a cycle or regresses smoke tests. Future incompatible save changes require version migration and backup tests in M32.

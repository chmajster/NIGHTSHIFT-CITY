# Vision / product brief

Working title: NIGHTSHIFT CITY. Fictional modern city with an industrial waterfront, residential streets, commercial center and surrounding roads. Original visual identity and story. No recognizable assets, map layouts, narrative, characters, logos or exact UI from existing games.

## Player loop
Explore freely on foot or by vehicle, experience a living city under changing local conditions, accept original errands/story missions, manage damage/vehicle state, drive to destination, interact and return to exploration. Start with legal courier/vehicle delivery and a rescue/roadside assistance task. Conflict and fictional action mechanics may be added after the simulation foundation; avoid reproducing actual incidents or real-world attack instructions. Systems are fictional entertainment.

## Priorities
1. Stable physics and input; behavior consistent across frame rates.
2. Predictable handling and believable NPC decisions under constraints.
3. Weather affects environment, traction, visibility, audio and routines rather than only visual effects.
4. Seamless player experience and save/resume.
5. Fidelity and scale only after measured stability.

## Scope / milestones
M0: toolchain, architecture, minimum runnable project, CI, telemetry.
M1: prototype sandbox (character, one car, physics calibration, camera, inputs, surface laboratory).
M2: small city district, roads/traffic/pedestrians, lawful traffic interactions, weather.
M3: systemic simulation, interior/vehicle interaction, damage, missions, save/load, accessibility.
M4: vertical-slice playtest, original assets, audio, LODs, crash/performance tests, distribution build.
M5: extend content (districts/vehicles/mission types), console feasibility investigation, refactor only with evidence. M5 is gated by stable M4; scope expands in bounded backlog, not endless random features.

## Vertical slice definition
A 10–20 minute loop in a roughly 0.5–1 km² district, with traversable streets and a few point-of-interest interiors (actual size may change by ADR). One hero vehicle (+ configurable variants later), multiple pedestrian/traffic archetypes, day/night and rain/clear/fog, road-surface differences, functional save/load, one polished mission and one small systemic interaction. At least one representative performance scenario. Original placeholder assets acceptable before art gate; explicit provenance mandatory.

## Non-goals initially
Whole country, perfect human biomechanics, per-drop fluid CFD, simulated life of every inhabitant, network multiplayer, photorealism, licensed vehicle clones, cinematic production. Do not promise deterministic Chaos physics across all hardware; use tolerances/replays and document non-determinism.

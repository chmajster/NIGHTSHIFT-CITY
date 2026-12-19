# World, time and weather simulation

A fictional climate and district, authored by original layout. Road surface and world geometry must be coherent: lanes, sidewalks, curb ramps, drainage, lighting, navigable spaces, streamable POIs. Metric scale in design; cm in engine boundary. Prototype graybox first. Target seamless transitions; avoid visible holes/loading pops, broken collision and navigation.

Weather state includes time, cloud cover, precipitation intensity (document normalized scale vs physical units), temperature, relative humidity optionally, wind vector, fog/visibility, wetness accumulation and evaporation/drainage. Smooth transitions, bounded fields, seeded schedule for repeatability. Time acceleration separate from physics. Use rendering effects, wet road material and audio as consumers, no UI authority. Wetness modulates friction in calibrated surface provider; visibility affects perception/traffic speed; routines react to weather. Wind forces only on items where plausible and within bounded design. Snow/ice season optional after first slice. No full meteorological/CFD requirement.

Acceptance:
- 15 minute accelerated progression clear → rain → fog → clear; no discontinuous settings except intentional events; values within configured bounds.
- Rain increases wetness and changes braking telemetry (same physics test); drying decreases wetness over modeled time. Load preserves weather/clock/surface state.
- Visibility decreases in fog with headlight/routine response; define measured distance and validate sensors do not "see through" occluders.
- Streaming boundaries maintain stable collision/nav graph, lane continuity, entity IDs and restored state; no major hitch beyond performance threshold on documented hardware.
- Light direction/time/sky and interior/exterior exposure consistent and readable; weather audio and VFX aligned with actual state.

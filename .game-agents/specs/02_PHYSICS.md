# Physical fidelity and calibration

All values below are proposed design targets, not verified measurements of an existing vehicle or claims of engine performance. Derive and record calibrated values and references for generic vehicle archetypes. UE's rigid-body solver is not a full real-world simulator. Avoid fake numerical accuracy.

## Vehicle dynamics
Start with one fictional 1.4–1.6 t front-engine passenger car. Use Chaos vehicle system where available, verify wheel radius, wheelbase/track, sprung mass, COM (relative to body), moments of inertia, hull geometry, wheel collision. SI telemetry: m/s, m/s², N, Nm, kg, rad, s. Document conversion boundaries. The solver is authoritative; avoid duplicate custom impulses on wheels.
- Suspension: spring/damper, travel, bump stop, load distribution. Estimate static sag x=F/k, natural frequency f=(1/2π)sqrt(k/m_sprung), damping c=2ζsqrt(k*m_sprung); tune one axle at a time; validate measured step/curb response.
- Tire: longitudinal/lateral slip, combined-slip friction envelope, normal load sensitivity where supported, surface/wetness modifiers, slip ratio and angle low-speed guards. No infinite grip; ABS/TCS/ESC staged optional controls; log their interventions.
- Powertrain: plausible torque curve, gear ratios/final drive, clutch/automatic shift logic and losses, braking torque with bias, reverse and handbrake. Aero drag proportional to v², rolling resistance opposing motion; avoid double counting built-in forces. Gear/RPM/torque consistency; no arbitrary acceleration-by-teleport.
- Impacts: realistic mass-dependent collision impulses; conserve plausible energy/momentum in isolated test cases within tolerances; damage derives from collision severity and threshold, not visual contact alone. Keep arcade assistance toggle separate and explicit if needed.
- Terrain: asphalt dry/wet, gravel, dirt, grass, ice if included. Parameter ranges documented and adjusted by measured slip/brake curves. No blanket "wet halves friction" assertion. Puddles/hydroplaning only when supported by a documented approximation; no full fluid sim requirement.

## Character and interaction
Mass-like acceleration, braking, slope limit, step height, ground friction, gait speed/stride, animation root motion/IK/foot planting; distinguish gameplay collision capsule from visual skeleton. Do not force physical ragdoll at all times. Use velocity alignment and smooth movement mode switching, safe grounded air transition, fall/landing thresholds. Collision with vehicles should avoid tunneling and inappropriate impulse transfer; recovery states, valid seat ownership and exits with collision checks. Input is intent, not instant velocity. Test stairs, ramps, curb, uneven surface and blocked exits. Do not fake path-follow with teleport outside explicitly documented offscreen LOD.

## Physical props and world contacts
Generic original containers, barriers and movable street objects: choose mass from plausible volume/density or documented archetype, shape-based inertia, static/dynamic friction, restitution bounded by material, rigid-body sleep/wake and constraints. Test drop height vs rebound, sliding, stacked stability and vehicle-object collision. Distinguish cosmetic debris from gameplay collision; breakage is a bounded visual/physics approximation, not structural finite-element analysis. Pool or deactivate distant rigid bodies without visible jumps; keep original state where relevant. Include active body workload in performance report.

## Numerical policy
Target physics step 60 Hz nominal; evaluate 120 Hz substeps for demanding scenarios if CPU permits. Render at 30/60/120 fps; fixed-step comparisons for custom components with stable settings. No claim of bitwise determinism. Use reasonable position, time and velocity tolerances over repeated seeded runs. Handle near-zero speed, missing ground contacts, high delta, NaN/Inf, extreme mass, paused simulation, transitions. Avoid per-frame heap allocations in hot loops after profiling.

## Acceptance matrix (initial tuning targets)
| scenario | evidence / preliminary threshold |
|---|---|
| Flat-dry acceleration | 0–100 km/h approx. 8–12 s for baseline car, unless archetype ADR differs; plot speed/RPM/gear |
| Full brake dry | 100–0 km/h approx. 35–45 m, measured from brake input to near-zero, flat dry surface |
| Full brake wet | repeat same config; longer than dry under configured lower grip, without unstable oscillation |
| Skidpad 30 m radius | measured max steady lateral acceleration roughly 0.7–0.9 g dry baseline, no impossible infinite adhesion |
| Static axle sag | compare per-wheel loads to mass/COM geometry and estimated spring sag; document tolerance (initially 10–15%) |
| Straight/coast | no spontaneous acceleration on flat track; verify drag vs speed and no drift beyond calibrated tolerance |
| Curb/slope | suspension compresses/rebounds damped, no persistent penetration or non-finite states |
| Framerate 30/60/120 | same inputs/seed, compare stopping distance/arrival speed within 5% provisional tolerance; report variance |
| Collision isolated | no tunneling at defined test speeds, no persistent interpenetration, plausible impulse response within solver tolerance |
| Character course | no stuck capsule, tunneling, severe foot sliding, impossible speed jump or invalid seated/grounded state |
| Long run | 15 min scenario, zero NaN/Inf, hangs or unhandled physics errors; record telemetry |

Measure in at least 3 repeats when nondeterminism matters; preserve test configuration, actual sample count and raw/aggregated values. If a target is physically inconsistent or fails, document and tune or propose ADR; never change threshold solely to turn test green.

# Quality strategy and performance gates

Record OS, UE version, CPU/GPU, RAM, build configuration, resolution, scalability and scenario seed. Initial PC target proposed: 1080p 60 fps, p95 frame time <= 20 ms on selected/reference PC, no recurring severe hitches; 1% lows, game/render/GPU thread time, physics cost and memory reported. Choose measurable memory/streaming targets after baseline. User has a desktop-class GPU; target hardware details must be validated, not guessed. Current targets not measured.

Testing ladder:
1. Static/config/API verification, compiles of changed modules (don't assert based only on plausible code).
2. Unit/automation for pure logic and contracts; fixtures with fixed seeds, bounds and error cases.
3. Functional engine tests in test levels (physics, NPC, weather, streaming, missions, saves).
4. Integration smoke launch packaged or editor executable; capture actual exit result, logs, screenshots if useful.
5. Performance baseline and regression compare with same configuration; soak (15 min initially, target 60 min before release), repeat and document variance.
6. Manual playtest checklist, accessibility, clean install, packaging/distribution.

UE command-line options and editor/automation APIs vary by version. Locate installed tools and verify commands; keep working wrappers in Scripts. Do not fabricate Build/Run/Automation output; store command, date/time, return code, output relative path, commit/config and scenario. If no engine installed, allow static/tooling tasks but runtime gates remain blocked. A passing static lint is never a substitute for in-engine physics verification.

Every task's acceptance includes no uncommitted changes (unless explicitly paused), no unrelated diffs, docs/ADR if contracts changed, test evidence, reproducibility steps, reviewer approval. M0 gate permits missing UE only as documented blocker rather than marking runnable project done. M1–M5 gates require engine verification.

Release gate: clean reproducible build from integration commit; all mandatory tests pass; no P0/P1 open issues, no missing provenance, functional save/load, end-to-end loop, measured target status disclosed, known limitations documented. If a performance target misses, do not claim compliance; obtain explicit release decision/ADR.

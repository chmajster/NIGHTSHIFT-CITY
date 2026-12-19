# ADR 001 | Windows build baseline

Accepted for bootstrap, subject to M01 compilation.

Launcher metadata points to a missing installation. Use the verified UE 5.8.4 installation with MSVC 14.44 and SDK 10.0.26100.0 as the first Win64 development candidate. See the M00 report for probes.

Prefer explicit UE_ROOT or discover a registered installation and validate files before building. Keep absolute paths local. Avoid modifying machine registrations. If UBT rejects this combination, record diagnostics and select a compatible installed toolchain or document the blocker. Revert the candidate by changing local selection and rerunning both builds and smoke.

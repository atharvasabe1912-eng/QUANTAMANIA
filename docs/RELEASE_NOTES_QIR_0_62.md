# Release notes — QIR v0.62 (additional math/sys/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.62 adds further bounded helper primitives across math, systems, nano/IC,
security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `average2`, `clamp01`.
- Expanded `stdlib/sys.qm`: `in_range`.
- Expanded `stdlib/nano.qm`: `ohmic_power_ir`.
- Expanded `stdlib/security.qm`: `is_ascii_punct_simple`.
- Expanded `stdlib/hdl.qm`: `clamp_logic`.
- Expanded `stdlib/embedded.qm`: `watchdog_reload`.
- Expanded `stdlib/game.qm`: `level_up`.
- Added `tests/domain_v062_scalar.qm` and `tests/domain_v062.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **56/56 smoke tests passed, 41/41 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

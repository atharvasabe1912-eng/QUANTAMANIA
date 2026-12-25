# Release notes — QIR v0.61 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.61 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `hypot_sq`, `copy_sign`.
- Expanded `stdlib/sys.qm`: `wrap_index`.
- Expanded `stdlib/collections.qm`: `all_positive`, `none_zero`.
- Expanded `stdlib/nano.qm`: `ohmic_power_vr`.
- Expanded `stdlib/security.qm`: `to_lower_ascii`.
- Expanded `stdlib/hdl.qm`: `decrement_mod`.
- Expanded `stdlib/embedded.qm`: `pwm_period_ticks`.
- Expanded `stdlib/game.qm`: `xp_progress`.
- Added `tests/domain_v061_scalar.qm` and `tests/domain_v061.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **55/55 smoke tests passed, 40/40 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

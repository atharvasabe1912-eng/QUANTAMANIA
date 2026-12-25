# Release notes — QIR v0.56 (additional math/sys/collections/game/nano/security/HDL helpers)

## Summary

QIR v0.56 adds further bounded helper primitives across math, systems, collections,
game, nano/IC, security, and HDL namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `lerp_clamped`, `clamp_magnitude`.
- Expanded `stdlib/sys.qm`: `kb_to_bytes`, `mb_to_bytes`.
- Expanded `stdlib/collections.qm`: `min_index`, `max_index`.
- Expanded `stdlib/game.qm`: `heal`, `direction_sign`.
- Expanded `stdlib/nano.qm`: `force_ma`, `kinetic_energy`.
- Expanded `stdlib/security.qm`: `is_ascii_digit`, `is_ascii_upper`.
- Expanded `stdlib/hdl.qm`: `compare_lt`, `compare_eq`.
- Added `tests/domain_v056_scalar.qm` and `tests/domain_v056.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **50/50 smoke tests passed, 35/35 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

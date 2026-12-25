# Release notes — QIR v0.52 (additional math/sys/VFX/game/embedded/collections helpers)

## Summary

QIR v0.52 adds further bounded helper primitives across math, systems, VFX, game,
embedded, and collections namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `deg_to_rad`, `rad_to_deg`, `approx_eq`.
- Expanded `stdlib/sys.qm`: `bytes_to_kb`, `bytes_to_mb`.
- Expanded `stdlib/vfx.qm`: `mix_scalar`, `brightness`.
- Expanded `stdlib/game.qm`: `distance_1d`, `is_dead`.
- Expanded `stdlib/embedded.qm`: `gpio_low`, `duty_from_ratio`.
- Expanded `stdlib/collections.qm`: `count_value`, `has_negative`.
- Added `tests/domain_v052_scalar.qm` and `tests/domain_v052.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **46/46 smoke tests passed, 31/31 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

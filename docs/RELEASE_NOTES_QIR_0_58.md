# Release notes — QIR v0.58 (additional math/sys/collections/game/nano/security/HDL/VFX helpers)

## Summary

QIR v0.58 adds further bounded helper primitives across math, systems, collections,
game, nano/IC, security, HDL, and VFX namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `fma`, `inv_lerp_clamped`.
- Expanded `stdlib/sys.qm`: `clamp_number`.
- Expanded `stdlib/collections.qm`: `sum_abs`, `mean_abs`.
- Expanded `stdlib/game.qm`: `reset_cooldown`.
- Expanded `stdlib/nano.qm`: `resistance_from_vi`, `voltage_divider`.
- Expanded `stdlib/security.qm`: `is_ascii_hex`.
- Expanded `stdlib/hdl.qm`: `half_sub_diff`, `half_sub_borrow`.
- Expanded `stdlib/vfx.qm`: `invert01`.
- Added `tests/domain_v058_scalar.qm` and `tests/domain_v058.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **52/52 smoke tests passed, 37/37 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

# Release notes — QIR v0.57 (additional math/sys/collections/game/nano/security/HDL helpers)

## Summary

QIR v0.57 adds further bounded helper primitives across math, systems, collections,
game, nano/IC, security, and HDL namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `square_diff`, `wrap01`.
- Expanded `stdlib/sys.qm`: `gb_to_bytes`.
- Expanded `stdlib/collections.qm`: `all_equal`, `any_zero`.
- Expanded `stdlib/game.qm`: `clamp_health`.
- Expanded `stdlib/nano.qm`: `momentum`, `potential_energy_mgh`.
- Expanded `stdlib/security.qm`: `is_ascii_lower`, `is_ascii_space`.
- Expanded `stdlib/hdl.qm`: `compare_lte`, `compare_gte`.
- Added `tests/domain_v057_scalar.qm` and `tests/domain_v057.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **51/51 smoke tests passed, 36/36 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

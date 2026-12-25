# Release notes — QIR v0.54 (additional math/embedded/game/nano/HDL/security helpers)

## Summary

QIR v0.54 adds further bounded helper primitives across math, embedded, game, nano/IC,
HDL, and security namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `cube`, `reciprocal_safe`, `midpoint`.
- Expanded `stdlib/embedded.qm`: `map_linear`, `saturating_add`.
- Expanded `stdlib/game.qm`: `xp_remaining`, `level_from_xp`.
- Expanded `stdlib/nano.qm`: `wavelength`, `resistivity_ral`.
- Expanded `stdlib/hdl.qm`: `buffer_bit`, `compare_gt`.
- Expanded `stdlib/security.qm`: `byte_in_range`, `checksum16_sum`.
- Added `tests/domain_v054_scalar.qm` and `tests/domain_v054.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **48/48 smoke tests passed, 33/33 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

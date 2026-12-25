# Release notes — QIR v0.55 (additional math/sys/collections/VFX/game/nano/security helpers)

## Summary

QIR v0.55 adds further bounded helper primitives across math, systems, collections,
VFX, game, nano/IC, and security namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `distance`, `is_near_zero`.
- Expanded `stdlib/sys.qm`: `bytes_to_gb`, `is_even`, `is_odd`.
- Expanded `stdlib/collections.qm`: `is_empty`, `first_or_zero`, `last_or_zero`.
- Expanded `stdlib/vfx.qm`: `remap`.
- Expanded `stdlib/game.qm`: `progress`.
- Expanded `stdlib/nano.qm`: `charge_from_cv`, `conductance`.
- Expanded `stdlib/security.qm`: `is_printable_ascii`.
- Added `tests/domain_v055_scalar.qm` and `tests/domain_v055.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **49/49 smoke tests passed, 34/34 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

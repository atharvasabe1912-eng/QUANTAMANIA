# Release notes — QIR v0.50 (additional systems/math/ML/HDL/collections helpers)

## Summary

QIR v0.50 adds further bounded helper primitives across systems, math, ML, HDL, and
collections namespaces.

## Implemented

- Expanded `stdlib/sys.qm`: `align_down`, `is_aligned`.
- Expanded `stdlib/math.qm`: `inverse_lerp`, `step_edge`, `frac` helper.
- Expanded `stdlib/ml.qm`: `clip`, `abs_error`.
- Expanded `stdlib/hdl.qm`: `nand_bit`, `nor_bit`, `xnor_bit`.
- Expanded `stdlib/collections.qm`: `product`, `index_of`.
- Added `tests/domain_v050_scalar.qm` and `tests/domain_v050.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **44/44 smoke tests passed, 29/29 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete runtime/OS/ISA/HDL
  toolchains or full domain stacks.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

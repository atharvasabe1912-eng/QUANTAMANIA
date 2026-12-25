# Release notes — QIR v0.49 (broader cross-domain helper primitives)

## Summary

QIR v0.49 expands deterministic helper primitives across math, ML, HDL, game, VFX,
security, collections, and quantum stdlib namespaces on the existing verified substrate.

## Implemented

- Expanded `stdlib/math.qm`: scalar min/max/sign/saturate helpers.
- Expanded `stdlib/ml.qm`: MAE, binary accuracy, threshold, and squared-error helpers.
- Expanded `stdlib/hdl.qm`: half-adder, equality, and zero-bit helpers.
- Expanded `stdlib/game.qm`: cooldown, AABB-overlap, and damage-application helpers.
- Expanded `stdlib/vfx.qm`: invert-color and grayscale helpers.
- Expanded `stdlib/security.qm`: byte parity and nibble-mask helpers.
- Expanded `stdlib/collections.qm`: sum-of-squares and all-non-negative helpers.
- Expanded `stdlib/quantum.qm`: state transform and normalization-check helpers (bounded 2-component scope).
- Added `tests/domain_v049_scalar.qm` and `tests/domain_v049.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **43/43 smoke tests passed, 28/28 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives only; not complete domain stacks/runtimes/simulators/backends.
- Subject to existing language/compiler/runtime limitations and bootstrap-vs-native numeric
  formatting differences in some cases.

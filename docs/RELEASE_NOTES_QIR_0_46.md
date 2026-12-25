# Release notes — QIR v0.46 (expanded domain helper libraries)

## Summary

QIR v0.46 expands the initial Quantamania standard helper libraries across the project's
priority domains (quantum, AI/ML, processor/HDL, VFX, game, embedded/systems, security,
and IC/nano), while keeping claims bounded to deterministic helper primitives on the
existing verified substrate.

## Implemented

- Expanded `stdlib/quantum.qm`: ket/gate/normalization, Bloch-Z, and fidelity helpers.
- Expanded `stdlib/ml.qm`: activation, norm/dot, MSE, linear and clamp helpers.
- Expanded `stdlib/hdl.qm`: bit logic, mux, full-adder and bit-mask helpers.
- Expanded `stdlib/vfx.qm`: color scaling/luminance, saturate and smoothstep helpers.
- Expanded `stdlib/game.qm`: distance-squared, lerp, range and damage-multiplier helpers.
- Expanded `stdlib/sys.qm`: alignment, ring/page and bit-test helpers.
- Expanded `stdlib/security.qm`: buffer equality/checksum/zero and byte-clamp helpers.
- Expanded `stdlib/nano.qm`: geometry, unit-scaling and IC-scale scalar helpers.
- Expanded `stdlib/collections.qm`: mean, contains, dot and matrix-rows helpers.
- Added regressions: `tests/field_libraries_expanded_scalar.qm` and
  `tests/field_libraries_expanded.qm`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result: **40/40 smoke tests passed, 25/25 native integration checks passed, exit code 0**.

## Boundaries

- These are helper libraries/primitives, not complete domain stacks: no quantum simulator
  or hardware backend, no ML training/runtime framework, no HDL synthesis/verification,
  no GPU backend, no game/VFX engine, no embedded RTOS/HAL, no cryptography suite, and
  no IC fabrication/molecular simulation.
- All additions run through the existing verified language/compiler/runtime subset and its
  documented limitations (module system, VM parity, memory/ownership model, FFI/ABI, etc.).

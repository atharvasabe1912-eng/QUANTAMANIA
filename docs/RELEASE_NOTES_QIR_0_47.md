# Release notes — QIR v0.47 (GPU, processor, and embedded helper libraries)

## Summary

QIR v0.47 adds initial helper libraries for GPU compute/indexing math, processor/ISA-style
field/flag/ALU primitives, and embedded/register/peripheral abstractions, implemented in
`.qm` stdlib modules and covered by smoke/native regressions.

## Implemented

- Added `stdlib/gpu.qm`: global/tile/warp/lane indexing, 2D/3D linearization, coalesced
  offset and shared-bank index helpers.
- Added `stdlib/processor.qm`: PC alignment/advance, field extract/encode/pack helpers,
  flag helpers, simple add-with-carry, and mux helper.
- Added `stdlib/embedded.qm`: register bit set/clear/toggle and low-bit mask helpers,
  peripheral offset, baud divisor, ring-buffer state helpers, and PWM duty-count helper.
- Added `tests/domain_v047_scalar.qm` (smoke) and `tests/domain_v047.qm` (native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **41/41 smoke tests passed, 26/26 native integration checks passed, exit code 0**.

## Boundaries

- These are deterministic math/abstraction helpers on the existing verified substrate, not
  a GPU backend/runtime, not a processor simulator/emulator/ISA implementation, and not an
  embedded RTOS/HAL or hardware driver stack.
- Subject to existing language/compiler limitations (module exports/linker, VM parity for
  all constructs, memory/ownership model, FFI/ABI, GPU/WASM codegen, etc.).

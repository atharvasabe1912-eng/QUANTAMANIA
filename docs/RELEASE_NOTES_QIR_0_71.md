# Release notes — QIR v0.71 (VM dense numeric parity first slice)

## Summary

QIR v0.71 adds a first VM bytecode/runtime parity slice for dense numeric
containers, extending the verified VM beyond scalar/array/buffer execution.

## Implemented

- `compiler/bytecode.qm`: added `BUILD_VECTOR` and `BUILD_MATRIX` opcodes, known-opcode/operand-shape/stack-effect validation.
- `compiler/vm.qm`: added `QuantamaniaVMVector`/`QuantamaniaVMMatrix` wrappers, vector/matrix construction, `ARRAY_GET/SET/LEN/ITER_INIT` support, nested matrix-row aliasing for indexed assignment, and runtime dispatch for supported vector/matrix arithmetic and `EQ/NE`.
- `compiler/codegen.qm`, `compiler/ir.qm`: lowered `vector([...])` and `matrix([[...], ...])` array-literal constructors in AST codegen and both QIR selectors; added EVIR stack-effect/lowering for `BUILD_VECTOR`/`BUILD_MATRIX`.
- Added `tests/vm_vector_matrix_parity.qm` covering literals, len, indexing, nested assignment, iteration, basic arithmetic/EQ/NE, and size-mismatch diagnostics.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **65/65 smoke tests passed, 49/49 native integration checks passed, exit code 0**.

## Boundaries

- First VM dense-numeric slice only: literal `vector()`/`matrix()` constructors, `len`, indexing/nested assignment, iteration, and supported arithmetic/EQ/NE with runtime diagnostics.
- Not full VM parity: no VM OOP/interfaces/object model, no broad backend parity claim, no non-literal constructor parity beyond what is implemented, and no complete numeric/runtime semantics guarantee.
- Subject to existing subset limitations and bootstrap-vs-native formatting/representation differences.

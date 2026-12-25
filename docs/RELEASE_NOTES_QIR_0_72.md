# Release notes — QIR v0.72 (VM dense numeric constructor parity extension)

## Summary

QIR v0.72 extends the VM dense-numeric slice to accept non-literal array
arguments for `vector()` and `matrix()` constructors in the bytecode/VM path.

## Implemented

- `compiler/bytecode.qm`: added `VEC_FROM_ARRAY` and `MAT_FROM_ARRAY` opcodes with verifier/stack-effect support.
- `compiler/vm.qm`: runtime handling for `VEC_FROM_ARRAY`/`MAT_FROM_ARRAY` with numeric/shape validation and diagnostics.
- `compiler/codegen.qm`, `compiler/ir.qm`: lowered non-literal single-argument `vector(x)`/`matrix(x)` to the new opcodes in AST codegen, both QIR selectors, and EVIR.
- Extended `tests/vm_vector_matrix_parity.qm` with a non-literal array-variable constructor case.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **65/65 smoke tests passed, 49/49 native integration checks passed, exit code 0**.

## Boundaries

- VM/bytecode constructor-parity extension only; native C++ codegen still requires literal array arguments for `vector()`/`matrix()` (existing native boundary).
- Not full VM parity and not whole-language completion.

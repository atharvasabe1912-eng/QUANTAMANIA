# Release notes — QIR v0.73 (native vector constructor from array variable)

## Summary

QIR v0.73 extends the native C++ backend to accept non-literal array variables
for `vector(arr)` construction, aligning with the VM/bytecode parity added in v0.72.

## Implemented

- `compiler/cpp_codegen.qm`: added `qm_to_vector`/`qm_to_matrix` runtime helpers and support for non-literal single-argument `vector(x)`; `matrix(x)` helper emitted for non-literal arrays (bounded by existing native array typing).
- Added `tests/native_vector_matrix_from_array.qm` and native integration check in `tests/run_tests.py`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.

## Boundaries

- Native non-literal `matrix(x)` support depends on existing native array-of-arrays typing constraints; this increment verifies `vector(arr)` from an integer array variable.
- Not full VM/native parity, not whole-language completion.

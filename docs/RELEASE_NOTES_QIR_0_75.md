# Release notes — QIR v0.75 (native nested array literals and matrix from array variable)

## Summary

QIR v0.75 extends native C++ codegen to support nested integer array literals as
`std::vector<std::vector<long long>>` and verifies `matrix(arr)` from a non-literal
nested array variable.

## Implemented

- `compiler/cpp_codegen.qm`: general ARRAY literal handling now supports nested integer array literals; non-literal `vector(x)`/`matrix(x)` use `qm_to_vector`/`qm_to_matrix`.
- Updated `tests/native_vector_matrix_from_array.qm` and native integration check.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.

## Boundaries

- Native nested array literal support is currently for integer/numeric-literal nested arrays (no real-literal nested arrays in this path). Not full VM/native parity, not whole-language completion.

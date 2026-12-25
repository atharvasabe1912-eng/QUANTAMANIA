# Quantamania v0.15 — Semantic Function Predeclaration

## Added

- Added a semantic pre-collection pass for function declarations across the AST.
- Function calls can now refer to functions declared later in the source file.
- Duplicate function declarations continue to be rejected, now with source-line diagnostics.
- Added `tests/semantic_forward_functions.qm` for forward-reference and duplicate-declaration regressions.

## Verification

- Full regression runner: 16/16 smoke tests passed.
- Native C++20 compile-and-run integration passed.
- Native arrays/indexing/mutation/for/repeat integration passed.
- Optimized QIR native pipeline passed.

## Boundaries

- This increment improves semantic name collection; it does not add overload resolution, default arguments, closures, first-class functions, or cross-module linking.
- Compiler implementation remains in `.qm`; Python remains temporary bootstrap/test infrastructure.

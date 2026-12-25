# Quantamania v0.16 — Function Call Arity Checks

## Added

- Extended semantic predeclaration to record each function's parameter count.
- Direct calls to declared functions now report too-few or too-many arguments.
- `len()` now receives a semantic diagnostic unless exactly one argument is supplied.
- Regression tests cover forward references, duplicate declarations and argument-count mismatch.

## Verification

- Full regression runner: 16/16 smoke tests passed (including the new semantic regression file).
- Native C++20, native arrays/loops and optimized QIR integration checks passed.

## Boundaries

- Argument type checking, overload resolution, optional/default arguments and first-class function values remain future work.

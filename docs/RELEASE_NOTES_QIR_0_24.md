# Quantamania QIR v0.24

## Real (floating-point) scalars

This increment fixes a correctness bug that blocked the mathematical fields: the native
backend emitted every `number` as C++ `long long`, so a literal such as `1.5` was silently
truncated. Quantamania now has a distinct `real` type that maps to C++ `double`.

```qm
function half(x: real) -> real:
    return x / 2.0

aim to main:
    set value = half(7.0)
    do print value
```

Generated C++:

```cpp
double half(double x) {
    return (x / 2.0);
    return 0.0;
}
```

### What changed

- `real` literals (`1.5`) are typed `real`; integer literals (`2`) remain `number`.
- Mixed arithmetic such as `1.5 + 2` is promoted to `real`.
- Integer values widen to `real` returns and arguments; `real` values are rejected where
  an integer (`number`) is required, preventing silent truncation.
- Native array literals containing real values are diagnosed rather than producing
  narrowing-invalid C++.
- Added `tests/semantic_real_numbers.qm` (five semantic cases) and
  `tests/native_real_numbers.qm` (native compile-and-run).
- Added `docs/FIELD_STRATEGY.md`, mapping the nine requested domains onto one substrate
  plus embedded DSLs.

### Verification

`py -3 tests/run_tests.py`: **20/20 smoke tests passed, 6/6 native integration checks
passed, exit code 0**. Native compile used `-std=c++14` with MinGW GCC 6.3.0 (C++20 and
C++17 are not available on this machine). The real regression prints exactly:

```
3.5
12
```

### Boundaries

Complex numbers, vector/matrix types, C++ interop, class lowering and all domain DSLs are
planned, not shipped. Full mapping and staged roadmap: `docs/FIELD_STRATEGY.md`.

# Quantamania QIR v0.30 release notes — first real domain library

## Summary

v0.30 adds the first domain library authored in Quantamania source and lowered through
QIR into native C++: the `math` namespace. It also fixes the standard-library loader,
adds typed `len()` support for vector and matrix values, and wires new semantic and
native regressions into the full suite.

This is an increment on the verified v0.29 baseline. It does **not** claim a complete
math stack, other field DSLs, typed FFI, package management or production readiness.

## Changes

- `stdlib/math.qm` adds nine typed namespace functions:
  `abs`, `square`, `clamp`, `lerp`, `dot`, `norm`, `vec_add`, `mat_mul`, `mat_vec`.
- `bootstrap/quantamania_bootstrap.py` loads all `stdlib/*.qm` sources for every
  native compilation unit. There is still no `import` statement; loading is temporary
  orchestration, not a new grammar feature.
- `stdlib/core.qm` and `stdlib/collections.qm` now carry explicit return/parameter types.
  `collection_count(items: vector) -> number` lowers correctly.
- `compiler/semantic.qm` accepts `len()` for `array`, `vector`, `matrix` and `text`.
- `compiler/cpp_codegen.qm` maps `len(...)` to a generated `qm_len(const T&)` helper
  returning `long long`.
- `tests/semantic_math.qm` verifies valid math calls, arity rejection and argument-type
  rejection.
- `tests/native_math.qm` verifies native output and C++ namespace lowering.
- `tests/run_tests.py` wires both new regressions. The optimized-QIR assertion now
  scopes constant folding to the user `main` entry because stdlib functions are present
  in every QIR dump.
- `tests/semantic_type_safety.qm` now rejects invalid `len(42)` with the updated
  diagnostic and accepts `len` on array, text, vector and matrix values.

## Native output verified

Input: `tests/native_math.qm`

```qm
aim to main:
    do print math.square(3.0)
    do print math.abs(-7.0)
    set a = vector([1.0, 2.0])
    set b = vector([5.0, 7.0])
    do print math.dot(a, b)
    do print math.vec_add(a, b)
    do print math.norm(vector([3.0, 4.0]))
```

Output:

```
9
7
19
[6, 9]
5
```

The generated C++ contains `namespace math {`, `math::square(3.0)`, `math::dot(a, b)`,
`math::vec_add(a, b)`, `math::norm(...)`, `long long qm_len(const T& value)` and
`long long collection_count(std::vector<double> items)`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **25/25 smoke tests passed, 12/12 native integration checks passed, exit code 0**.

The release archive `D:\car 69\Quantamania_QIR_v0_30_Release.zip` contains 96 entries.
A fresh extraction was verified independently: **25/25 smoke tests passed, 12/12 native
integration checks passed, exit code 0**.

The local toolchain is MinGW GCC 6.3.0, so the generated C++ was compiled with
`-std=c++14`. The CLI probes for C++20/C++17 first but does not claim local C++20
support.

## Boundaries

- No `import`, modules or package manager.
- No typed C++ FFI; raw `cpp include/code/expr` remains explicit unsafe interop.
- No high-precision arithmetic, BLAS/LAPACK, autodiff, GPU execution or tensors.
- No `quantum`, `vfx`, `game`, `security`, `sys`, `hdl` or `nano` library is claimed.
- Namespace libraries are typed function groups; there is no macro system, custom
  parser generator or operator-overloading framework.
- The bytecode VM still uses its list/string representation for `len`; native sized
  containers use the generated `qm_len` helper.

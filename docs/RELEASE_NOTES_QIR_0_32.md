# Quantamania QIR v0.32 release notes — initial quantum DSL helpers

## Summary

v0.32 adds the second field-specific library, `stdlib/quantum.qm`, built entirely from
the verified numeric core. It provides complex-amplitude helpers and two-component
real-state gate application. It is intentionally small and is not a general quantum
simulator.

## Library surface

- `quantum.amplitude(real_part, imag_part) -> complex`
- `quantum.conj(z) -> complex`
- `quantum.prob(z) -> real`
- `quantum.apply_u(gate, state) -> vector`
- `quantum.p0(state) -> real`
- `quantum.p1(state) -> real`

## Example

```qm
aim to main:
    set z = quantum.amplitude(3.0, 4.0)
    do print z
    do print quantum.conj(z)
    do print quantum.prob(z)
    set psi = vector([0.6, 0.8])
    do print quantum.p0(psi)
    do print quantum.p1(psi)
    set gate = matrix([[0.0, 1.0], [1.0, 0.0]])
    do print quantum.apply_u(gate, psi)
```

Output:

```
3+4i
3-4i
25
0.36
0.64
[0.8, 0.6]
```

## Changes

- Added `stdlib/quantum.qm` as a namespace library authored in Quantamania source.
- Reused native `complex.real()` / `complex.imag()` lowering for amplitude helpers.
- Reused `vector`/`matrix` arithmetic and `math.square` through the namespace substrate.
- Added `tests/semantic_quantum.qm` and `tests/native_quantum.qm`, wired into
  `tests/run_tests.py`.
- Updated docs to distinguish initial field helpers from complete domain libraries.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **27/27 smoke tests passed, 14/14 native integration checks passed, exit code 0**.

The release archive `D:\car 69\Quantamania_QIR_v0_32_Release.zip` contains 108 entries
and was verified from a fresh extraction with the same result. The local MinGW GCC 6.3.0
toolchain compiled generated C++ with `-std=c++14`.

## Boundaries

- No complex vector type or multi-qubit tensor-product state.
- No measurement sampling, noise models, gate decomposition or circuit optimizer.
- No hardware backend, Cloud access, simulator benchmarking or quantum-advantage claim.
- This library does not add a new parser or compiler path; everything lowers through QIR
  to the existing C++ backend.

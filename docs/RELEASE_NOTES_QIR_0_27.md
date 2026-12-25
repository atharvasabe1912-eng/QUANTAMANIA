# Quantamania QIR v0.27

## Native complex scalars

v0.27 adds a real complex-number type to the shared substrate. This is the foundation
for later maths, quantum, VFX and ML libraries — not a domain library by itself.

```qm
function add(a: complex, b: complex) -> complex:
    return a + b

aim to main:
    set z = complex(1.5, -2.0)
    set w = complex(2.0, 3.0)
    do print z
    do print z + w
    do print z * w
    do print add(z, w)
```

Native output:

```
(1.5,-2)
(3.5,1)
(9,0.5)
(3.5,1)
```

### What is new

- `complex` is a known type. It lowers to C++ `std::complex<double>`.
- `complex(real, imaginary)` is a built-in constructor with checked arity and
  numeric-component diagnostics.
- Complex values work with `+`, `-`, `*`, `/` and `^`; mixed real/complex arithmetic
  promotes to complex.
- Semantic analysis rejects complex relational comparisons and complex returns from
  non-complex functions. Real→complex widening is allowed.
- Native functions can declare `complex` parameters and return types.

### Verification

`py -3 tests/run_tests.py`: **22/22 smoke tests passed, 9/9 native integration checks
passed, exit code 0**. The semantic regression covers five cases; the native regression
asserts output and typed `std::complex<double>` signatures.

### Boundaries

No complex literal suffix, polar constructor, `.real`/`.imag` member lowering,
complex-aware equality across numeric types, or vector/matrix type is claimed yet.
See `docs/FIELD_STRATEGY.md` for the staged roadmap.

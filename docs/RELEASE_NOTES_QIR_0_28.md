# Quantamania QIR v0.28

## Native vector and matrix numerics

v0.28 adds dense linear-algebra containers to the shared numeric substrate. They are
real native types with checked C++ helpers, not interpreter-only conveniences.

```qm
aim to main:
    set a = vector([1.0, 2.0, 3.0])
    set b = vector([4.0, 5.0, 6.0])
    do print a
    do print a + b
    do print a * b
    set m = matrix([[1.0, 2.0], [3.0, 4.0]])
    set n = matrix([[5.0, 6.0], [7.0, 8.0]])
    do print m
    do print m * n
    set c = vector([10.0, 20.0])
    do print m * c
```

Native output:

```
[1, 2, 3]
[5, 7, 9]
32
[[1, 2], [3, 4]]
[[19, 22], [43, 50]]
[50, 110]
```

### What is new

- `vector([...])` lowers to `std::vector<double>`.
- `matrix([[...], [...]])` lowers to `std::vector<std::vector<double>>`.
- Generated C++ includes checked helpers for vector add/subtract/dot product, matrix
  add/subtract/multiply, and matrix-vector multiply.
- `do print` selects typed formatters for complex, vector and matrix values from the
  native `type_env`. Complex output now uses conventional `a+bi` / `a-bi` formatting.
- Function return types are propagated into `infer_cpp_type`, so native calls such as
  `add(z, w)` are recognized as complex values and printed with the complex formatter.
- Semantic analysis accepts `vector` and `matrix` annotations and parameters, supports
  the tested operator set, and rejects unsupported mixed operators, bad constructor
  arity, bad argument shapes, vector relational comparisons and invalid return types.

### Verification

`py -3 tests/run_tests.py`: **23/23 smoke tests passed, 10/10 native integration checks
passed, exit code 0**. Added `tests/semantic_vector_matrix.qm` and
`tests/native_vector_matrix.qm`. The native regression asserts exact output and the
presence of the generated helper functions. The complex regression now asserts
`1.5-2i`, `3.5+1i`, `9+0.5i`, `3.5+1i`.

### Boundaries

This is dense `double` linear algebra with array-literal constructors. It does **not**
claim indexing into vector/matrix values, generics, sparse layouts, BLAS/CUDA,
automatic differentiation, tensor-rank abstraction, or domain-specific `math`,
`quantum`, `vfx` or `game` libraries. Those remain staged work in
`docs/FIELD_STRATEGY.md`.

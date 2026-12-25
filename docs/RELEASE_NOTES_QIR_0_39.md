# Quantamania QIR v0.39 release notes — dense numeric indexing

## Summary

v0.39 adds checked read/write indexing for dense numeric containers. Vector elements are
typed `real`; matrix rows are typed `vector`, so `grid[row][column]` works as a nested
index expression. Native lowering uses the existing checked `qm_index` helper and now
emits a const overload for reads through loop variables.

## Syntax

```qm
aim to main:
    set values = vector([1.0, 2.0, 3.0])
    do print values[0]
    values[1] = 9.0
    do print values

    set grid = matrix([[1.0, 2.0], [3.0, 4.0]])
    do print grid[1][0]
    grid[0][1] = 8.0
    for row in grid:
        do print row
```

Native output:

```
1
[1, 9, 3]
3
[1, 8]
[3, 4]
```

## Changes

- `compiler/semantic.qm` accepts vector/matrix indexing for reads and indexed assignment,
  types vector elements as `real` and matrix rows as `vector`, and rejects non-numeric
  indexes.
- `compiler/cpp_codegen.qm` supports nested index expressions, typed index inference,
  typed native loop variables, generalized indexed lvalue assignment and a checked const
  `qm_index` overload for const loop rows.
- Added `tests/semantic_numeric_indexing.qm` and `tests/native_numeric_indexing.qm`, wired
  into `tests/run_tests.py`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **34/34 smoke tests passed, 21/21 native integration checks passed, exit code 0**.

The native check asserts the output above plus generated C++ markers `qm_index(values, 0)`,
`qm_index(grid, 1)` and `qm_index(qm_index(grid, 0), 1) = `.

## Boundaries

- Native backend only; the bytecode VM has no vector/matrix indexing.
- Indexes are checked at native runtime; negative indexes follow the existing C++ helper's
  wraparound behavior. Out-of-range access throws C++ `std::out_of_range`, not a
  Quantamania-level exception.
- No slicing, generics, sparse layout, BLAS integration, GPU execution or tensor-rank
  abstraction is claimed.

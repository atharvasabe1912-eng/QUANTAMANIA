# Quantamania QIR v0.41 release notes — collection helpers

## Summary

v0.41 expands `stdlib/collections.qm` with dense numeric container helpers authored in
Quantamania source. The helpers reuse native iteration and checked indexing, so they lower
through QIR to C++ without new backend primitives.

## Added helpers

- `collections.count(vector) -> number`
- `collections.sum(vector) -> real`
- `collections.max(vector) -> real`
- `collections.min(vector) -> real`
- `collections.row_sum(vector) -> real`
- `collections.trace(matrix) -> real`
- Legacy top-level `collection_count(vector) -> number` is preserved for compatibility.

## Verification

```
py -3 tests/run_tests.py
```

Result: **36/36 smoke tests passed, 23/23 native integration checks passed, exit code 0**.

The native check verifies output `3`, `8`, `4`, `1`, `8`, `5` plus generated C++ markers
`namespace collections {`, `collections::count(values)`, `collections::trace(grid)` and
`qm_index(qm_index(values, index), index)`.

## Boundaries

- Dense `vector`/`matrix` containers only; no generic collections, maps, sets or views.
- Native backend only for the underlying containers and indexing.
- Empty numeric containers return `0.0` for aggregate helpers; there is no `Option` type.
- No parallel algorithms, BLAS integration or GPU execution.

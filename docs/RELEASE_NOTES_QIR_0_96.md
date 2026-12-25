# Release notes — QIR v0.96 (bounded literal array length folding)

## Summary

QIR v0.96 folds `len()` on bounded scalar literal arrays into NUMBER nodes.

## Implemented

- `compiler/ir.qm`: added `is_foldable_literal_len()` and a dedicated fold path in `optimize_pass()`.
- `len([1, 2, 3, 4])` folds to NUMBER `4`.
- `tests/qir_tests.qm` checks the folded value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Arrays with names, user calls, nested collections, or more than 16 elements remain untouched.
- No new syntax, opcode, runtime service, or performance guarantee.

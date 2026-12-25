# Release notes — QIR v0.98 (empty literal array folding)

## Summary

QIR v0.98 folds empty literal array length and membership forms.

## Implemented

- `compiler/ir.qm`: allows empty ARRAY literals in `is_foldable_literal_len()` and `is_foldable_membership_array()`.
- `len([])` folds to NUMBER `0`; `2 in []` folds to BOOLEAN `false`.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Literal forms only; names/calls/runtime-dependent values remain untouched.
- No new syntax, opcode, runtime service, or performance guarantee.

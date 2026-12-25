# Release notes — QIR v0.93 (literal membership folding)

## Summary

QIR v0.93 folds literal membership expressions during QIR optimization.

## Implemented

- `compiler/ir.qm`: added `literal_scalar()`, `is_foldable_membership_text()`, and `is_foldable_membership_array()`.
- `STRING in STRING` uses literal substring containment; scalar-in-array uses bounded homogeneous literal comparison.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Arrays larger than 16 elements, mixed literal kinds, names, and calls remain untouched.
- No new syntax, opcode, runtime service, or performance guarantee.

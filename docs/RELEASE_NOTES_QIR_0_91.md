# Release notes — QIR v0.91 (literal boolean equality folding)

## Summary

QIR v0.91 folds literal boolean equality and inequality into BOOLEAN nodes.

## Implemented

- `compiler/ir.qm`: added `is_foldable_boolean_equality()` and a dedicated fold path in `optimize_pass()`.
- `true == true` folds to `true`; `true != false` folds to `true`.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/mixed-type folding; no new syntax, opcode, runtime service, or performance guarantee.

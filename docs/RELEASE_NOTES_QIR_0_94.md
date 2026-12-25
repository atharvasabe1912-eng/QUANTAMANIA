# Release notes — QIR v0.94 (literal boolean xor folding)

## Summary

QIR v0.94 folds literal boolean `xor` expressions into BOOLEAN nodes.

## Implemented

- `compiler/ir.qm`: added `is_foldable_xor()` and a dedicated fold path in `optimize_pass()`.
- `true xor false` folds to `true`; `true xor true` folds to `false`.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/non-boolean folding; no new syntax, opcode, runtime service, or performance guarantee.

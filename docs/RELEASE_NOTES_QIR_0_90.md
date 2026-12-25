# Release notes — QIR v0.90 (literal string equality folding)

## Summary

QIR v0.90 folds literal string equality and inequality into BOOLEAN nodes.

## Implemented

- `compiler/ir.qm`: added `is_foldable_text_equality()` and a dedicated fold path in `optimize_pass()`.
- `"quantum" == "quantum"` folds to `true`; `"quantum" != "mania"` folds to `true`.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/mixed-type folding; no new syntax, opcode, runtime service, or performance guarantee.

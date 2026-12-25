# Release notes — QIR v0.95 (literal text ordering folding)

## Summary

QIR v0.95 folds literal text relational comparisons into BOOLEAN nodes.

## Implemented

- `compiler/ir.qm`: added `is_foldable_text_order()` and a dedicated fold path in `optimize_pass()`.
- `"ant" < "bee"` folds to `true`; `"bee" >= "ant"` folds to `true`.
- `tests/qir_tests.qm` checks both folds and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Lexicographic host string order only; no locale-aware collation.
- No name/call/mixed-type folding; no new syntax, opcode, runtime service, or performance guarantee.

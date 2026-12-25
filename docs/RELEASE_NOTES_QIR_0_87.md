# Release notes — QIR v0.87 (literal string concatenation folding)

## Summary

QIR v0.87 extends the conservative optimizer to fold two string literals joined by `+` into a single `STRING` node.

## Implemented

- `compiler/ir.qm`: added `is_foldable_text()` and a dedicated fold path in `optimize_pass()`.
- `"quantum" + "mania"` folds to `STRING "quantummania"`, preserving source metadata and `text` typing.
- `tests/qir_tests.qm` now checks the joined value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/mixed-type folding; no new syntax, opcode, runtime service, or performance guarantee.

# Release notes — QIR v0.86 (boolean and/or literal folding)

## Summary

QIR v0.86 extends the conservative optimizer to fold boolean literal `and` and `or` expressions into a single `BOOLEAN` node.

## Implemented

- `compiler/ir.qm`: added `is_foldable_logical()` and a dedicated fold path in `optimize_pass()`.
- `true and false` folds to `false`; `false or true` folds to `true`; source metadata and `boolean` typing are preserved.
- `tests/qir_tests.qm` now checks that both BINARY logical nodes disappear and the optimized tree remains valid.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/runtime operand folding; no new syntax, opcode, runtime service, or performance guarantee.

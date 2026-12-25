# Release notes — QIR v0.97 (literal string length folding)

## Summary

QIR v0.97 folds `len()` on literal strings into NUMBER nodes.

## Implemented

- `compiler/ir.qm`: extended `is_foldable_literal_len()` and its fold path to accept STRING literal arguments.
- `len("quantum")` folds to NUMBER `7`.
- `tests/qir_tests.qm` checks the folded value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Only literal STRING arguments; names, calls, and runtime-dependent values remain untouched.
- No new syntax, opcode, runtime service, or performance guarantee.

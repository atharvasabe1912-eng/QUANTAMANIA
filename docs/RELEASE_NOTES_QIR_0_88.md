# Release notes — QIR v0.88 (bounded integer exponent folding)

## Summary

QIR v0.88 folds small integer exponent literals during QIR optimization.

## Implemented

- `compiler/ir.qm`: added `is_foldable_power()` and a dedicated fold path in `optimize_pass()`.
- Folding applies only when base <= 1000 and exponent <= 16; `2 ^ 10` becomes `1024`.
- `tests/qir_tests.qm` checks the folded value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.

## Boundaries

- Negative bases, large exponents, names, and calls remain untouched.
- No new syntax, opcode, runtime service, or performance guarantee.

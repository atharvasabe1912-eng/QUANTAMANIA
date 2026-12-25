# Release notes — QIR v0.84 (compile-time boolean negation folding)

## Summary

QIR v0.84 extends the conservative optimizer to fold unary `not` applied to a boolean literal into the opposite `BOOLEAN` node before native/bytecode instruction selection.

## Implemented

- `compiler/ir.qm`: added `is_foldable_not()` and a dedicated fold path in `optimize_pass()`.
- Folded boolean literals preserve source metadata and carry the `boolean` static type.
- `tests/qir_tests.qm` now checks the folded `false` value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/division folding; no new syntax, opcode, runtime service, or performance guarantee.

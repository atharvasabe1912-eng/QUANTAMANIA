# Release notes — QIR v0.83 (compile-time unary negation folding)

## Summary

QIR v0.83 extends the conservative optimizer to fold unary `-` applied to an integer literal into a signed `NUMBER` node before native/bytecode instruction selection.

## Implemented

- `compiler/ir.qm`: added `is_foldable_negate()` and a dedicated fold path in `optimize_pass()`.
- Folded negative literals preserve source metadata and carry the `number` static type.
- `tests/qir_tests.qm` now checks the folded `-12` value and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/division folding; no new syntax, opcode, runtime service, or performance guarantee.

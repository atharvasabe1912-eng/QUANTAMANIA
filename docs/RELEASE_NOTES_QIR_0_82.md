# Release notes — QIR v0.82 (compile-time comparison folding)

## Summary

QIR v0.82 extends the conservative optimizer to fold literal integer comparison expressions into `BOOLEAN` nodes before native/bytecode instruction selection.

## Implemented

- `compiler/ir.qm`: comparison operators `==`, `!=`, `<`, `>`, `<=`, `>=` fold when both operands are integer literals.
- Folded comparisons emit `BOOLEAN` QIR values `true` or `false` with preserved source metadata.
- `tests/qir_tests.qm` now checks both folded outcomes and QIR structural validity.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.

## Boundaries

- No name/call/division folding; no new syntax, opcode, runtime service, or performance guarantee.

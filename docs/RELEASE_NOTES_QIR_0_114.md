# Release notes — QIR v0.114 (bitwise XOR operator and compound assignment)

## Summary

QIR v0.114 adds the integer bitwise XOR word operator `bxor` and its compound
assignment form `bxor=`.

## Implemented

- `bxor` performs integer XOR with precedence between `|` and `&`.
- `bxor=` applies integer XOR assignment to named variables, object fields, array
  elements and buffer elements.
- `BIT_XOR` is lowered through QIR and executed by the VM; native C++ emits `^` and
  `^=` expressions.
- `^` remains the exponentiation operator; `bxor` is the bitwise XOR spelling.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **102/102 smoke tests passed, 72/72 native
integration checks passed, exit code 0**.

## Boundaries

Integer XOR only. No fixed-width integer types, overflow contract, or XOR support for
real/complex values are claimed.

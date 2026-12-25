# Release notes — QIR v0.112 (integer bitwise and shift operators)

## Summary

QIR v0.112 adds integer bitwise operators `&`, `|`, `<<`, `>>` and unary `~` across
the verified compiler pipeline.

## Implemented

- `&` and `|` perform integer AND/OR; `<<` and `>>` shift integer values.
- Unary `~` inverts the bits of an integer value.
- Precedence follows the Python model: comparisons < `|` < `&` < shifts < `+`/`-` <
  `*`/`/`/`%` < `^`.
- Semantic analysis rejects real/complex operands for bitwise operators.
- The VM rejects non-integer operands and negative shift counts.
- Native C++ emits direct `&`/`|`/`~` expressions and guarded shift helpers.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **100/100 smoke tests passed, 70/70 native
integration checks passed, exit code 0**.

## Boundaries

Integer bitwise semantics only. No fixed-width integer types, overflow/undefined
behavior contract, or bitwise operations on real/complex values are claimed.

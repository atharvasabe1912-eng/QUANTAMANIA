# Release notes — QIR v0.116 (processor nibble/bit-position helpers)

## Summary

QIR v0.116 adds byte-oriented nibble/bit-position helpers to `stdlib/processor.qm`.

## Implemented

- `processor.swap_nibbles8(value)` swaps the low and high nibble of a byte.
- `processor.parity8(value)` returns 1 when the low byte has an odd number of set bits, else 0.
- `processor.leading_zeros8(value)` counts leading zeros in an 8-bit value (0 returns 8).
- `processor.trailing_zeros8(value)` counts trailing zeros in an 8-bit value (0 returns 8).
- Added `tests/processor_bit_helpers2.qm` and `tests/native_processor_bit_helpers2.qm`.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **104/104 smoke tests passed, 74/74 native
integration checks passed, exit code 0**.

## Boundaries

Helpers operate on byte-oriented integer math for non-negative values. They do not define a
fixed-width integer type, model instruction sets, or emulate processor hardware.

# Release notes — QIR v0.115 (processor bit helpers)

## Summary

QIR v0.115 adds byte-oriented bit helpers to `stdlib/processor.qm`.

## Implemented

- `processor.rotate_left8(value, count)` rotates an 8-bit value left with count wrapping modulo 8.
- `processor.rotate_right8(value, count)` rotates an 8-bit value right with count wrapping modulo 8.
- `processor.reverse_bits8(value)` reverses the low eight bits.
- `processor.popcount8(value)` counts set bits in the low eight bits.
- Added `tests/processor_bit_helpers.qm` and `tests/native_processor_bit_helpers.qm`.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **103/103 smoke tests passed, 73/73 native
integration checks passed, exit code 0**.

## Boundaries

Helpers operate on byte-oriented integer math with non-negative counts. They do not define a
fixed-width integer type, model instruction sets, or emulate processor hardware.

# Release notes — QIR v0.108 (processor flags and HDL bus helpers)

## Summary

QIR v0.108 adds byte-level processor flags and an HDL bus-mask helper on the existing scalar substrate.

## Implemented

- `processor.carry_flag(a, b)` returns `1` when `a + b >= 256`, otherwise `0`.
- `processor.borrow_flag(a, b)` returns `1` when `a < b`, otherwise `0`.
- `hdl.bus_mask(bits)` builds a low-bit mask, returning `0` for non-positive widths.
- Regression coverage also re-checks NAND/NOR/XNOR, majority, half-adder and logic-gate helpers in `tests/processor_hdl_logic.qm`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **96/96 smoke tests passed, 66/66 native integration checks passed, exit code 0**.

## Boundaries

Deterministic scalar helpers only. No CPU core, ISA emulator, HDL simulator, synthesis flow, or hardware design toolchain is claimed.

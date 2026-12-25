# Release notes — QIR v0.111 (elif chains and collection/repeat loop control flow)

## Summary

QIR v0.111 verifies `elif` branch chains and extends verified `break`/`continue`
handling to collection `for` loops and `repeat` loops.

## Implemented

- `if` / `elif` / `elif` / `else` chains select the first matching branch and fall
  through to `else` when none match.
- `break` exits, and `continue` advances, the nearest enclosing collection `for`
  loop or `repeat` loop.
- Lowering stays on the existing pipeline: parser, semantic loop-depth checks, QIR
  jumps, bytecode/VM and native C++ generation.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **99/99 smoke tests passed, 69/69 native
integration checks passed, exit code 0**.

## Boundaries

Existing branch and loop forms only. No `match`/`switch`, labeled break/continue,
or generalized control-flow graph redesign is claimed.

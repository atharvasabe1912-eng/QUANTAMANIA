# Release notes — QIR v0.81 (native range-bound hoisting)

## Summary

QIR v0.81 is a native accelerator/parity increment. Numeric range loops now evaluate their end expression once into a `const long long` local before entering the generated C++ loop.

## Implemented

- `compiler/cpp_codegen.qm`: added a dedicated range-local counter and emits `const long long __qm_internal_range_end_N = (end);` before the loop.
- The loop condition compares against the hoisted local instead of re-emitting the end expression each iteration.
- Updated the native harness assertion in `tests/run_tests.py`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.

## Boundaries

- Optimization only; no new syntax, opcode, runtime service, or domain library.
- No claim of universal or best-in-field performance.

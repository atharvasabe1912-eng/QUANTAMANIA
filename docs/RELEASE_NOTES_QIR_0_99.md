# Release notes — QIR v0.99 (empty-string fold hardening)

## Summary

QIR v0.99 adds regression hardening for empty-string literal fold paths.

## Implemented

- `tests/qir_tests.qm`: added empty-string concatenation fold regression with structural verification.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Test-hardening increment only; no new syntax, opcode, runtime service, or whole-language completion claim.

# Release notes — QIR v0.76 (assert statement)

## Summary

QIR v0.76 adds an `assert condition` statement to Quantamania across the frontend and both execution paths. A failed assertion throws the text exception `Assertion failed`, so it is catchable by the existing verified `try`/`catch` subset in the bytecode VM and maps to `std::runtime_error("Assertion failed")` in the native C++ backend.

## Implemented

- `compiler/lexer.qm`, `compiler/parser.qm`, `compiler/semantic.qm`: lex, parse, and semantically visit `assert` statements.
- `compiler/codegen.qm` and `compiler/ir.qm`: lower `assert` to existing `JUMP_IF_FALSE` + `LOAD_CONST`/`THROW` opcodes in both bytecode selectors; mark `ASSERT` as supported for QIR lowering.
- `compiler/cpp_codegen.qm`: native lowering to `if (!(condition)) throw std::runtime_error("Assertion failed");`.
- `bootstrap/quantamania_bootstrap.py`: bootstrap translation maps `assert cond` to a checked runtime failure consistent with the exception subset (not Python's optimizable `assert`).
- `tests/assert_statement.qm`, `tests/run_tests.py`: new smoke and native regression coverage.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Local result: **66/66 smoke tests passed, 51/51 native integration checks passed, exit code 0**. Includes `PASS native assert statement`.

## Boundaries

- Assertions carry a fixed text message (`Assertion failed`); optional user messages and typed assertion/error objects are not implemented.
- The exception model remains the documented verified subset (text-only exceptions, no typed hierarchy, `finally`, rethrow, filters, or ABI-safe cross-FFI propagation).
- VM/native runtime diagnostics are not generally catchable; only lowered `THROW`-based failures such as this assertion are catchable.
- This is a bounded language increment, not whole-language completion or domain-stack/backend readiness.

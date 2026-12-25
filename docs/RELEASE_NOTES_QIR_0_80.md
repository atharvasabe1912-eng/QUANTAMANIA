# Release notes — QIR v0.80 (numeric range loops)

## Summary

QIR v0.80 adds compiled numeric range loops (`for i in a to b`) across the AST bytecode path, QIR tree/flat selectors, semantic analyzer, and native C++ backend. Iteration is inclusive of both bounds. No new VM opcode is introduced.

## Implemented

- `compiler/parser.qm`: `parse_for()` recognizes `to`, marks the `FOR` node as `range`, and stores start, end, and body children in that order.
- `compiler/semantic.qm`: range bounds must be numeric; the loop variable is typed `number`; body verification uses child index 2.
- `compiler/codegen.qm`, `compiler/ir.qm`: range lowering reuses existing opcodes; `continue` jumps to the increment block and `break` jumps to loop exit.
- `compiler/cpp_codegen.qm`: emits `for (long long i = a; i <= (b); ++i)` and restores the previous loop-variable type after the body.
- New tests: `tests/range_loop.qm`, `tests/vm_range_loop.qm`, `tests/semantic_range_loop.qm`; wired into the smoke, VM-parity, semantic, and native harnesses.

## Verification

```bash
py -3 tests/run_tests.py
```

Local result: **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**. Includes `PASS VM range loop parity`, `PASS range loop accepted`, `PASS non-numeric range start rejected`, `PASS non-numeric range end rejected`, and `PASS native numeric range loops`.

## Boundaries

- Integer ranges only; no step form, no reversed-range normalization, and no new runtime type.
- v0.80 initially evaluated the end expression in the native loop condition; v0.81 hoists it into a local for parity. Tests use stable bounds.
- Not whole-language completion; no new game/AI/GPU/IC stack or performance guarantee.

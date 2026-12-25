# Release notes — QIR v0.85 (logical and/or operators)

## Summary

QIR v0.85 adds boolean word operators `and` and `or` across parsing, semantic analysis, QIR bytecode selection, the VM, and native C++ generation.

## Implemented

- `compiler/lexer.qm` tokenizes `and` and `or` as word operators.
- `compiler/parser.qm` gives `or` the loosest precedence and `and` the next loosest.
- `compiler/semantic.qm` requires boolean operands and returns `boolean`.
- `compiler/bytecode.qm`, `compiler/vm.qm`, `compiler/codegen.qm`, and `compiler/ir.qm` add `AND` / `OR` lowering and execution.
- `compiler/cpp_codegen.qm` emits `&&` and `||` and infers `bool`.
- Added `tests/logical_operators.qm`, `tests/semantic_logical_operators.qm`, and `tests/vm_logical_operators.qm`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.

## Boundaries

- Boolean operands only; numeric/text operands are rejected.
- Both operands are evaluated in bytecode/VM form; no short-circuit promise is made.
- No `&&` / `||` source syntax is added.

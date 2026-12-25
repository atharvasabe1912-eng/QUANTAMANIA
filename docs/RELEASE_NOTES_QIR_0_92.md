# Release notes — QIR v0.92 (boolean xor operator)

## Summary

QIR v0.92 adds boolean exclusive-or through parsing, semantic analysis, QIR bytecode selection, the VM, and native C++.

## Implemented

- `compiler/lexer.qm` tokenizes `xor` as a word operator.
- `compiler/parser.qm` binds `xor` between `or` and `and`.
- `compiler/semantic.qm` accepts boolean operands only.
- Bytecode `XOR_BOOL` is emitted by both QIR selectors and executed by the VM.
- Native C++ emits `!=` for boolean `xor`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.

## Boundaries

- Boolean operands only; no numeric bitwise xor.

# Release notes — QIR v0.101 (compound assignment operators)

## Summary

QIR v0.101 adds compound assignment operators to the supported Quantamania subset.

## Implemented

- Lexer emits `+=`, `-=`, `*=`, `/=` and `%=` as operators.
- Parser records the operator on the ASSIGN node; semantic analysis checks target definition and operand compatibility.
- Bytecode/VM and native C++ lower named-variable and indexed-lvalue compound assignment.
- Regression tests cover all five operators, VM/QIR parity, semantic rejection, and native compile/run.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **87/87 smoke tests passed, 59/59 native integration checks passed, exit code 0**.

## Boundaries

Syntax increment only. No modules, generics, ownership/GC, hardened ABI, GPU/WASM backend, AI runtime, game engine, quantum simulator, or whole-language completion claim.

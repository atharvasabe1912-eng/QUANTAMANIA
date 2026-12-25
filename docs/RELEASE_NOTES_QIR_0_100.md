# Release notes — QIR v0.100 (optional numeric range step)

## Summary

QIR v0.100 adds optional numeric `step` to inclusive `for ... to ...` range loops.

## Implemented

- Parser records step as the third range child before the body.
- Semantic analysis checks numeric step type, rejects literal zero, and verifies the correct body child.
- Bytecode/VM and native C++ cache the step once, reject runtime zero, and iterate with `step * (end - i) >= 0`.
- Regression tests cover positive step, negative step, semantic rejection, VM/QIR parity, and native compile/run.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **84/84 smoke tests passed, 58/58 native integration checks passed, exit code 0**.

## Boundaries

Loop-syntax increment only. No modules, generics, ownership/GC, hardened ABI, GPU/WASM backend, AI runtime, game engine, quantum simulator, or whole-language completion claim.

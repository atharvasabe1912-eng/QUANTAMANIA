# Release notes — QIR v0.102 (negated membership)

## Summary

QIR v0.102 adds `not in` to the supported Quantamania subset.

## Implemented

- Parser recognizes `not in` as a binary operator with membership precedence.
- Semantic analysis validates `not in` with the same text/collection rules as `in`.
- Bytecode/VM and QIR tree/flat paths emit `CONTAINS` then `NOT`.
- Native C++ generation emits `!(qm_text_contains(...))` or `!(qm_collection_contains(...))`.
- Regression tests cover array/text negation, semantic rejection, VM/QIR parity and native compile/run.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **90/90 smoke tests passed, 60/60 native integration checks passed, exit code 0**.

## Boundaries

Syntax increment only. No modules, generics, ownership/GC, hardened ABI, GPU/WASM backend, AI runtime, game engine, quantum simulator, or whole-language completion claim.

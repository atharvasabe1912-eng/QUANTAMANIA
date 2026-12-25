# Quantamania v0.7 — Bytecode verification

## Changes
- Added a `.qm` bytecode verifier for opcode recognition, instruction record shape, operand validation, branch bounds, loop operands, linked function targets and HALT presence.
- The QIR bytecode generator validates generated code before handing it to the frontend.
- The VM validates all incoming bytecode again before execution, rejecting malformed streams before runtime state changes.
- Added a dedicated malformed-bytecode regression suite and included it in `tests/run_tests.py`.

## Verification
Run `python tests/run_tests.py` from this directory.
- 12/12 smoke tests passed.
- Native C++20 compile-and-run passed.
- Native arrays/indexing/mutation/for/repeat passed.
- Optimized-QIR native pipeline passed.

## Scope boundary
This is structural verification. It does not yet prove stack-height consistency across all control-flow paths, infer stack types, or validate all runtime semantics. QIR bytecode selection still consumes a temporary QIRTreeNode view rather than walking the flat instruction stream directly.

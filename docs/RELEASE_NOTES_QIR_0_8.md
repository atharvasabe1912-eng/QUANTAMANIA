# Quantamania v0.8 — Control-flow-aware bytecode verification

## Changes
- Added worklist-based stack-height analysis to `QuantamaniaBytecodeVerifier`.
- Analyzes the main bytecode entry and every linked function target discovered through `CALL` instructions.
- Models branch and loop control-flow edges, including the value pushed by the successful `ITER_NEXT` path.
- Rejects reachable stack underflow, inconsistent stack heights at merge points, non-empty stacks at `HALT`, unbalanced `RETURN`, and reachable fall-through beyond the bytecode stream.
- Retains structural opcode, operand and target validation from v0.7.
- Added regression cases for stack underflow and inconsistent control-flow merges.

## Verification
Run `python tests/run_tests.py` from this directory.
- 12/12 smoke tests passed.
- Native C++20 compile-and-run passed.
- Native arrays/indexing/mutation/for/repeat passed.
- Optimized-QIR native pipeline passed.

## Scope boundary
Stack analysis is a static stack-height check, not full stack-type verification. It analyzes the main entry and linked function targets, not unreachable code or unreferenced function bodies. QIR bytecode generation still builds a transient QIRTreeNode view; flat QIR stream selection remains future work.

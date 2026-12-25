# Quantamania compiler increment v0.10 — CFG foundation

## Implemented

- Added Quantamania-authored basic-block and bytecode CFG classes.
- Identifies leaders at branch destinations, loop exits, function entries and instructions following terminators/calls.
- Constructs ordered basic blocks, instruction-to-block lookup, predecessor and successor edges.
- Treats linked function bodies as separate CFG roots while retaining caller fall-through at CALL instructions.
- Verifies graph coverage, edge reciprocity, branch/fall-through correctness, exit blocks and function entry bounds.
- Adds reachability analysis and iterative dominator computation for a selected entry.
- Integrates CFG construction into the production QIR-to-bytecode generator and retains the graph for later passes.

## Tests

`tests/cfg_tests.qm` covers conditional branches, loop backedges, reachability, unreachable blocks, function entries, malformed branch targets, corrupted edge metadata, dominators and generator integration.

Full regression: 13/13 smoke tests passed. Native C++20 compile-and-run, native arrays/indexing/mutation/for/repeat and optimized-QIR native pipeline checks passed.

## Not included

This is a bytecode-level CFG, not yet a target-independent QIR CFG. SSA conversion, phi nodes, liveness, dead-code elimination, loop optimizations, register allocation and direct native machine-code generation remain future work. The current native C++ backend remains on its compatibility AST route.

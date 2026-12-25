# Quantamania compiler increment v0.11 — Dominator tree and dominance frontiers

## Implemented

- `QuantamaniaBytecodeCFG.compute_immediate_dominators(entry_block)` returns the immediate-dominator parent for each block in the selected reachable component. The entry and unreachable blocks have parent `-1`.
- `build_dominator_tree(entry_block)` returns a block-indexed child adjacency list.
- `compute_dominance_frontiers(entry_block)` computes join and loop frontiers with the predecessor-runner algorithm.
- The implementation is authored in `compiler/bytecode.qm` and reuses the verified v0.10 CFG/dominator analysis.

## Tests and verification

- `tests/cfg_tests.qm` checks branch immediate dominators, tree children, diamond-join frontiers and loop backedge frontiers.
- CFG suite: 14 checks pass.
- Full regression: 13/13 smoke programs pass.
- Native C++20 compile-and-run, native arrays/indexing/mutation/for/repeat and optimized-QIR native pipeline checks pass.

## Not included

This is SSA preparation only. It does not yet rename variables, insert phi nodes, construct use-def chains, verify SSA form or optimize SSA. The analysis is over the bytecode-level CFG, not a target-independent QIR CFG. Native code generation remains on the compatibility AST path.

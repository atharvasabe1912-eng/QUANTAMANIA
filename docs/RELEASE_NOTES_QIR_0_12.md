# Quantamania QIR v0.12 — SSA placement foundation

## Added

- `QuantamaniaSSAPlacement` scans reachable bytecode basic blocks for named variable definitions.
- Records distinct definition sites per variable and block.
- Uses iterated dominance frontiers to identify phi-node placement candidates at branch joins and loop headers.
- Avoids duplicate phi candidates and revisits newly placed phi blocks as definition sites.
- Adds regression coverage for diamond joins, multiple assignment sites, loop-carried values and invalid CFG inputs.

## Verification

- `python tests/ssa_placement_tests.qm` through the bootstrap: all four SSA-placement checks pass.
- `python tests/run_tests.py`: 14/14 smoke tests pass.
- Native C++20 compile/run, native arrays/indexing/mutation/loops and optimized-QIR native pipeline checks pass.

## Scope and limitations

This release adds phi-placement analysis only. It does not insert executable phi instructions, rename variables, build use-def chains, convert bytecode to SSA, or provide an SSA verifier. The analysis operates on the current bytecode CFG and must be run separately for each function entry. Array and memory aliasing are not modeled.

# Quantamania v0.14 — Explicit-Value IR Foundation

## Added

- Explicit IR value records with stable numeric IDs and origin metadata.
- Instruction records with explicit result IDs, operand IDs, immediates, and source bytecode indices.
- Basic-block parameters and explicit CFG edge argument records.
- Deterministic EVIR dump format with block parameters and `EDGE` records.
- Bytecode-to-EVIR conversion exposed through `QuantamaniaQIRBytecodeGenerator.lower_explicit_value_ir`, including stack-height propagation across branches and loops.
- Lowering for scalar operations, arrays, indexing/mutation, direct calls, returns, iterator/repeat control flow, branches, and halt.
- EVIR verification for unique IDs, exactly-one definitions, local definition-before-use, edge endpoint/arity validation, and source-block edge-value availability.
- Regression coverage for diamond joins, loops, calls, iterator edge-specific results, arrays, and malformed undefined operands.

## Compatibility and boundaries

- Existing QIR, bytecode, VM, and native C++20 compatibility paths are unchanged.
- This is control-flow-aware explicit-value IR, not full variable SSA. Named loads/stores remain explicit variable operations.
- Variable phi materialization, dominator-tree renaming, use-def chains, alias/memory modeling, type verification, and EVIR optimization passes remain future work.
- The Python bootstrap remains temporary execution/test infrastructure; compiler implementation remains in `.qm`.

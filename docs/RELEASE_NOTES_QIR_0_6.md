# Quantamania v0.6 — Independent QIR instruction selection

## Changes
- Added `QuantamaniaQIRInstructionSelector` as a separate bytecode instruction selector for QIR-native tree nodes.
- `QuantamaniaQIRBytecodeGenerator` now uses that selector rather than instantiating `QuantamaniaCodeGenerator`.
- Retained the AST bytecode generator as a differential reference during backend migration.
- Preserved existing supported statements, expressions, loops, arrays, function linking, and bytecode opcode behavior.

## Architecture boundary
The backend still parses verified flat QIR into a temporary `QIRTreeNode` view before instruction selection. It is independent of the AST selector, but it is not yet a direct flat-record stream selector. The native C++ backend still uses the compatibility AST reconstruction path.

## Verification
See the release test report generated from `tests/run_tests.py`.

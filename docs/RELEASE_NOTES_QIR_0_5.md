# Quantamania compiler increment v0.5 — QIR-native bytecode path

## Highlights

- Added a QIR-specific transient tree representation and reader. It consumes verified QIR records and does not create parser `ASTNode` instances.
- Added `QuantamaniaQIRBytecodeGenerator` and routed `CompilerFrontend.compile_and_run` through optimized QIR directly, bypassing the AST compatibility rebuilder on the VM execution path.
- Kept the existing bytecode selector shared between QIR-native and AST-reference inputs to preserve opcode behavior during migration.
- Added differential testing proving both paths emit identical bytecode for an optimized test program.

## Verification

Run `python tests/run_tests.py` from the project root.

Verified result for this increment: 11/11 smoke tests pass, including the QIR-native differential assertion, plus all available native C++20 integration checks. `tests/qir_tests.qm` also reports `PASS QIR-native bytecode matches AST reference bytecode`.

## Boundaries

- The QIR reader currently creates a transient QIR-specific tree view; this is not yet a zero-intermediate flat-QIR instruction selector.
- The bytecode selector is shared with the AST reference generator for parity; it has not yet been split into a fully independent QIR instruction-selection implementation.
- The native C++ backend still uses the AST compatibility rebuilder. No direct QIR-to-native machine-code backend is claimed.
- This increment does not implement classes/objects, advanced runtime features, or C++ replacement.

# Quantamania compiler increment v0.4 — QIR verifier hardening

## Highlights

- Strengthened `IRProgram.verify()` to require exactly one complete root.
- Rejects empty streams, unknown opcodes, multiple roots, orphan/mismatched terminators, child-count errors, invalid depths and source-map inconsistencies.
- Validates that END_NODE records carry no child count.
- Added regression tests for malformed and adversarial QIR structures.

## Verification

Run `python tests/run_tests.py` from the project root.

Expected result: 11/11 smoke programs pass, including native C++20 compile/run and optimized QIR integration checks when a C++20 compiler is installed. QIR-specific cases additionally cover malformed streams.

## Boundary

This release hardens QIR validation. It does not claim direct QIR-to-bytecode or QIR-to-machine-code generation. Backend compatibility still uses a reconstructed AST.

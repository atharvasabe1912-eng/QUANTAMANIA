# Quantamania v0.9 — Direct flat-QIR bytecode selection

## Changes
- Added a flat-QIR selector that indexes matching node terminators and visits children by offsets into the original instruction stream.
- Removed the temporary `QIRTreeNode` construction from the production QIR-to-bytecode path.
- Preserved the earlier tree selector as a test-only differential reference.
- Added bytecode parity and malformed-QIR rejection regressions.

## Verification
Run `python tests/run_tests.py` from this directory.
- All smoke tests passed.
- Native C++20 compile-and-run passed when a supported compiler is available.
- Native arrays/indexing/mutation/for/repeat passed.
- Optimized-QIR native pipeline passed.

## Scope boundary
The direct flat-QIR path is the VM bytecode backend only. Native C++ generation still uses the compatibility AST route. Class/method runtime support and full language coverage remain future work.

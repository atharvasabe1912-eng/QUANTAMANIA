# Quantamania compiler increment v0.3 — QIR-driven backend input

## Highlights

- Added a `.qm` QIR-to-AST reconstruction pass with structural validation.
- Preserved source line and column information through reconstruction.
- Routed VM bytecode generation through optimized QIR reconstruction.
- Routed native C++20 generation through the same optimized QIR reconstruction.
- Added a native regression proving constant-folded QIR changes generated C++ (`6 * 7` becomes `42`).

## Verification

Run from the project root:

```bash
python tests/run_tests.py
```

Expected result: 11/11 smoke tests pass, including native C++20 compile/run, arrays/loops, and optimized QIR backend integration when a C++20 compiler is installed.

## Limitations

This increment does not implement direct QIR instruction selection or a native machine-code backend. Backends still consume an AST reconstructed from QIR as a compatibility layer. The QIR wire/dump format remains `QIR|0.1` because its record schema has not changed.

# Quantamania QIR v0.1 increment

## Included

- Source-mapped `QIRInstruction` records implemented in Quantamania (`.qm`).
- AST-to-QIR structural lowering for all currently parsed statement and
  expression node kinds.
- Conservative type tags for numeric, text, boolean, array, and inferred values.
- Structural verifier for nesting, node matching, child counts, and depth.
- QIR validation in both the `.qm` frontend driver and native build pipeline.
- Deterministic diagnostic serialization through `quantc --emit-qir <file>`.
- Regression coverage for valid QIR and deliberately corrupted child counts.

## Verification

Run from this directory:

```bash
python tests/run_tests.py
```

Expected: 11/11 smoke tests pass, plus native C++20 compile/run checks when
`g++` or `clang++` is installed. The test harness also checks that the native
CLI emits a versioned QIR dump.

## Explicit limitations

QIR v0.1 is a structural, source-mapped representation. It is not SSA, does not
yet contain explicit basic blocks or branch targets, and is not yet consumed by
the bytecode or C++ code generators. Those backends still lower the AST after
QIR validation. Full OOP runtime support, generics, native direct machine-code
generation, GPU support, and the broader standard library are not delivered by
this increment.

## Follow-up implementation: QIR v0.2 optimizer

The compiler now runs a conservative, Quantamania-authored QIR constant-folding pass. It folds integer literal addition, subtraction, and multiplication, including nested expressions through repeated fixed-point passes. It deliberately leaves division, names, calls, and runtime-dependent expressions untouched. QIR verification is rerun after optimization. The `--emit-qir` output contains the optimized structural QIR.

The native C++ generator still consumes the AST directly; QIR-driven native code generation remains future work. Run `python tests/run_tests.py` to execute the complete regression and native integration suite.

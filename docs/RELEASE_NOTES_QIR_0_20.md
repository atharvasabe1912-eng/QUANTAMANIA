# Quantamania QIR v0.20

## Function return-type inference
- Infer conservative result types from statically recognizable return expressions.
- Propagate known inferred result types to direct named function call sites.
- Diagnose incompatible statically known return paths, including value-return versus bare-return conflicts.
- Add semantic regressions for return type propagation and inconsistent return paths.

## Verification
- `python3 tests/run_tests.py`: all 17 smoke tests passed.
- Native C++20 compile/run, native array/loop integration, and optimized QIR native pipeline passed.

## Limitations
Inference is conservative; parameter-dependent and recursive fixed-point inference, explicit annotations, complete control-flow analysis, and cross-module inference are not implemented.

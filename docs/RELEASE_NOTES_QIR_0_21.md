# Quantamania QIR v0.21

## Function parameter type annotations

Function and method parameters may now include optional type annotations:

```qm
function add(a: number, b: number):
    return a + b

function greet(name: text):
    do print name
```

Supported annotation names are `number`, `text`, `boolean`, `array`, `object`, and `null`. Unannotated parameters remain dynamically typed (`unknown`).

Semantic analysis now:
- Stores parameter annotations in function metadata.
- Defines annotated parameters with their declared type inside the function scope.
- Checks known call arguments against annotated parameter types.
- Rejects unknown annotation names.
- Retains existing arity checks and dynamic behavior for unannotated parameters.

Regression coverage includes valid annotations, call-site mismatches, incompatible assignments inside a function, and unknown type names.

## Verification

`python3 tests/run_tests.py`: 18/18 smoke tests passed, including native C++20 compile/run, native arrays/loops, and optimized QIR native pipeline.

## Boundaries

This increment adds parameter annotations, not explicit function return annotations. Type checking remains conservative when an expression has type `unknown`. Generic types, nullable unions, method dispatch typing, and module-level type propagation are not implemented here.

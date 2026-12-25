# Quantamania v0.17 — Semantic Type Safety

## Added

- Semantic analysis now diagnoses known incompatible `+` operands while retaining numeric addition and text concatenation.
- Subtraction, multiplication, division, modulo and exponentiation now require known numeric operands.
- Relational comparisons (`<`, `>`, `<=`, `>=`) now require two numbers or two text values when both operand types are known.
- `return` outside a function or method is rejected with a source-line diagnostic.
- Duplicate parameter names in a function or method are rejected instead of silently ignoring the second declaration.
- Added `tests/semantic_type_safety.qm` and integrated it into the regression harness.

## Verification

- Regression suite: 17/17 smoke tests passed.
- Native C++20 compile-and-run: passed.
- Native arrays/indexing/mutation/for/repeat integration: passed.
- Optimized QIR native pipeline: passed.

## Boundaries

- Flexible `unknown` values remain permissive; this is not a full static type system.
- Function parameter annotations and inferred/declared return types are not yet supported by the parser.
- Equality comparisons retain dynamic semantics; overload resolution and generic constraints are future work.

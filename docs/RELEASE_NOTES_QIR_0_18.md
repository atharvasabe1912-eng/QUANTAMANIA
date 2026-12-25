# Quantamania QIR v0.18 — Semantic Operator and Condition Validation

## Added

- Unary minus now requires a numeric operand when the operand type is known.
- Unary `not` now requires a boolean operand when the operand type is known.
- `if` and `while` conditions now require boolean values when their type is known; dynamic `unknown` values remain permitted.
- Equality (`==`, `!=`) now diagnoses comparisons between known incompatible types.
- Added four semantic regressions for invalid unary minus, invalid `not`, non-boolean conditions and incompatible equality operands.

## Compatibility

- Existing valid numeric and text expressions continue to work.
- Dynamic values of type `unknown` remain permissive to preserve flexible typing.
- This increment does not add parameter annotations or declared/inferred function return types.

## Verification

Run `python3 tests/run_tests.py` from the project root.
- 17/17 smoke programs passed.
- Native C++20 compile-and-run passed.
- Native arrays/indexing/mutation/for/repeat integration passed.
- Optimized QIR native pipeline passed.

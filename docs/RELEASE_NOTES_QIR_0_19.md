# Quantamania QIR v0.19

## Semantic built-in result typing

- `len(array_or_text)` has the known semantic result type `number`.
- `len` rejects known non-array/non-text arguments while preserving dynamic `unknown` behavior.
- `print(...)` is typed as `null` (no value).
- Added regression coverage for invalid and valid `len` arguments.

## Verification

- 17/17 smoke tests passed.
- Native C++20 compile-and-run passed.
- Native arrays/indexing/mutation/for/repeat passed.
- Optimized QIR native pipeline passed.

## Scope boundary

This release does not claim user-defined function return inference, parameter annotations, or full interprocedural type propagation.

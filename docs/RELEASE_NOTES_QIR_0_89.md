# Release notes — QIR v0.89 (membership operator)

## Summary

QIR v0.89 adds `in` as a boolean membership operator for text and collections.

## Implemented

- `compiler/parser.qm` accepts `in` at comparison precedence while preserving `for x in ...` parsing.
- `compiler/semantic.qm` accepts `text in text` and scalar-in-array/vector/matrix, rejecting other right operand types.
- `compiler/bytecode.qm`, `compiler/vm.qm`, `compiler/codegen.qm`, and `compiler/ir.qm` add `CONTAINS` lowering and execution.
- `compiler/cpp_codegen.qm` emits `qm_text_contains` / `qm_collection_contains` helpers and infers `bool`.
- Added `tests/membership_operators.qm`, `tests/semantic_membership.qm`, and `tests/vm_membership.qm`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.

## Boundaries

- No set/map membership, pattern matching, or custom containment protocol.

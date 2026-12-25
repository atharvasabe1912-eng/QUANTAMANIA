# Release notes — QIR v0.78 (native re-assignment / mutable state)

## Summary

QIR v0.78 fixes a core blocker for real programs: `set x = x + 1` is now treated as assignment to an existing variable instead of a new declaration. Native C++ codegen therefore emits `x = ...;` instead of `auto x = ...;`, enabling mutable counters/accumulators in loops and other stateful code.

## Implemented

- `compiler/semantic.qm`: when a `set` target name already exists in lexical scope, the node is lowered to `ASSIGN` and verified with assignment type checks; new names remain declarations.
- Bytecode/QIR semantics are unchanged (`STORE` for both declaration and assignment), so VM behavior stays consistent.
- Updated `tests/loop_control.qm` native integration check to cover `while`, `for`, and `repeat` with mutable counters/accumulators plus `break`/`continue`.
- Extended `tests/semantic_loop_control.qm` with a re-assignment acceptance check.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Local result: **69/69 smoke tests passed, 52/52 native integration checks passed, exit code 0**. Includes `PASS native break/continue with re-assignment`.

## Boundaries

- Re-assignment now resolves to the nearest existing lexical binding; shadowing via `set` is no longer available. Explicit shadowing syntax is not implemented.
- Type annotations on re-assignment are parsed but do not change the existing variable's type.
- This is a substrate improvement, not whole-language completion, and does not add game/AI/GPU stacks.

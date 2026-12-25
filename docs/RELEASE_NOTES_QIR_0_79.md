# Release notes — QIR v0.79 (elif chains)

## Summary

QIR v0.79 adds `elif` to the compiled language. Chains parse into nested `IF` nodes, so semantic analysis, QIR lowering, both bytecode selectors, and the native C++ backend all handle them without new opcodes.

## Implemented

- `compiler/lexer.qm`: `elif` is a keyword.
- `compiler/parser.qm`: `parse_if()` accepts `elif` chains and a trailing `else`; added `parse_elif()` for chained branches.
- No changes needed in semantic/IR/codegen backends: `elif` lowers to the existing three-child `IF` form.
- New tests: `tests/elif_statement.qm`, `tests/vm_elif.qm`; wired smoke, VM-parity, and native checks into `tests/run_tests.py`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Local result: **71/71 smoke tests passed, 53/53 native integration checks passed, exit code 0**. Includes `PASS VM elif parity` and `PASS native elif chains`.

## Boundaries

- `elif` is syntactic sugar for nested `if`/`else`; no new branching semantics.
- Native C++ emits nested `else { if (...) { ... } }` rather than literal `else if`, which is functionally equivalent.
- Not whole-language completion; no new game/AI/GPU stacks or performance guarantees.

# Release notes — QIR v0.77 (break and continue)

## Summary

QIR v0.77 adds `break` and `continue` loop-control statements to Quantamania. They are validated against loop context, lowered to patched jumps in both bytecode selectors, and emitted as native `break;` / `continue;` in the C++ backend.

## Implemented

- `compiler/lexer.qm`, `compiler/parser.qm`: recognize `break` and `continue` keywords and parse them as statements.
- `compiler/semantic.qm`: track loop nesting and reject `break`/`continue` outside a loop.
- `compiler/codegen.qm` and `compiler/ir.qm`: add per-loop break/continue jump lists; patch `continue` to loop start and `break` to loop exit in AST bytecode generator, QIR tree selector, and flat QIR selector.
- `compiler/cpp_codegen.qm`: emit native `break;` and `continue;`.
- New tests: `tests/loop_control.qm`, `tests/vm_loop_control.qm`, `tests/semantic_loop_control.qm`, `tests/native_loop_control.qm`; wired into `tests/run_tests.py`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Local result: **69/69 smoke tests passed, 52/52 native integration checks passed, exit code 0**. Includes `PASS VM break/continue parity` and `PASS native break/continue`.

## Boundaries

- `break`/`continue` apply to the innermost loop only; no labeled break/continue or break-with-value.
- Native re-assignment via `set x = x + 1` remains a separate backend limitation; the native regression uses loop variables without accumulating through re-declaration.
- Not whole-language completion; no new domain stacks, backends, or runtime systems.

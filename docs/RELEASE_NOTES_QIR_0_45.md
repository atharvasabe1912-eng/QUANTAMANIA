# Release notes — QIR v0.45 (VM exception parity)

## Summary

QIR v0.45 extends the verified `try`/`catch`/`throw` subset from native-only execution to
the bytecode VM, improving execution parity for structured exception control flow.

## Implemented

- New bytecode opcodes: `SETUP_TRY`, `POP_TRY`, `THROW`.
- VM handler stack and exception unwind across function calls/frames, with text exception
  messages pushed to catch targets and optional catch-name binding.
- Bytecode verifier and CFG support for exception opcodes/edges; EVIR lowering updated for
  exception stack effects/edges.
- AST and QIR/flat bytecode generators updated to lower `TRY`/`THROW` statements.
- New smoke regression: `tests/vm_exceptions.qm`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result: **39/39 smoke tests passed, 24/24 native integration checks passed, exit code 0**.

## Boundaries

- Supports the existing verified subset: text-only `throw`, optional text catch binding,
  `try` with `catch`, and propagation/unwind for thrown Quantamania exceptions in the VM.
- No typed exception hierarchy, `finally`, rethrow, exception objects, filters, or
  ABI-safe cross-FFI exception propagation.
- VM runtime diagnostics (e.g. bounds/type errors reported by the VM) are not generally
  converted into catchable Quantamania exceptions; native runtime exception behavior remains
  as previously bounded.
- Interfaces, dense vector/matrix runtime/indexing/iteration parity, and class/OOP
  execution remain outside full VM parity as documented.

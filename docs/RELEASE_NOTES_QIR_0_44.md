# Release notes — QIR v0.44 (VM buffer parity)

## Summary

QIR v0.44 extends the safe byte-buffer subset from native-only execution to the bytecode
VM, improving parity between the native backend and the QIR-driven VM execution path.

## Implemented

- Tagged `QuantamaniaVMBuffer` runtime values in `compiler/vm.qm`.
- New bytecode opcodes: `BUILD_BUFFER`, `BUFFER_APPEND`, `BUFFER_SLICE`, `BUFFER_XOR`,
  `BUFFER_EQUAL`.
- VM execution for buffer construction, checked byte writes/indexed assignment, indexed
  reads, `len()`, `for ... in buffer`, and the buffer builtin operations.
- Bytecode verifier and EVIR stack-effect/lowering support for buffer opcodes.
- QIR/AST bytecode selectors updated to lower `buffer([...])`, `buffer_append`,
  `buffer_slice`, `buffer_xor` and `buffer_equal` to buffer opcodes.
- New smoke regression: `tests/vm_buffer.qm`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result: **38/38 smoke tests passed, 24/24 native integration checks passed, exit code 0**.

## Boundaries

- VM buffer support covers the existing verified byte-buffer subset; slices return copies,
  not views.
- Exceptions (`try`/`catch`/`throw`), interfaces/virtual dispatch, dense vector/matrix
  iteration/indexing, and class/OOP execution remain native-only or otherwise outside VM
  parity as previously documented.
- No ownership model, `unsafe` layer, module linker, package manager, or complete
  domain-stack implementation is claimed.

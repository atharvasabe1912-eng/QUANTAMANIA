# Release notes — QIR v0.74 (VM vector/matrix print formatting parity)

## Summary

QIR v0.74 improves VM parity by formatting `vector`/`matrix` values in `PRINT`
as readable numeric containers instead of Python wrapper reprs.

## Implemented

- `compiler/vm.qm`: added `format_vm_value` and updated `PRINT` to format `QuantamaniaVMVector`/`QuantamaniaVMMatrix` values.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.

## Boundaries

- Formatting parity improvement only; not full VM/native output parity and not whole-language completion.

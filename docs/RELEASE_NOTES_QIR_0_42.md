# Quantamania QIR v0.42 release notes — import graph diagnostics

## Summary

v0.42 strengthens the temporary orchestration layer's import handling. Duplicate imports
remain suppressed, and cyclic imports now produce a clear diagnostic instead of being
silently skipped. This is an import-graph safety improvement, not a module linker or
visibility system.

## Changes

- `bootstrap/quantamania_bootstrap.py` tracks the active import chain and rejects cycles
  with a path such as `import_cycle_a.qm -> import_cycle_b.qm -> import_cycle_a.qm`.
- The source file itself is seeded into the seen/active sets, so direct self-imports are
  also rejected.
- Added `tests/import_cycle_a.qm` and `tests/import_cycle_b.qm` fixtures plus a harness
  check asserting a non-zero exit and the cycle diagnostic.

## Verification

```
py -3 tests/run_tests.py
```

Result: **36/36 smoke tests passed, 23/23 native integration checks passed, exit code 0**,
plus the new import-cycle rejection check.

## Boundaries

- Import resolution is still textual source inclusion in Python orchestration.
- The `.qm` parser records `IMPORT` nodes for diagnostics, but native compilation expands
  imports before lexing; no separate compilation unit or symbol export table exists.
- No module linker, package manager, visibility rules, namespace aliasing or incremental
  build graph is claimed.

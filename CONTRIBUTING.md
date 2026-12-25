# Contributing

Contributions are welcome. The rule is simple: compiler behavior lives in `.qm`, and
Python remains temporary orchestration only.

## Ground rules

1. Do not implement language parsing, semantic analysis, QIR or code generation in Python.
   Put those changes in `compiler/*.qm`.
2. Every feature needs a regression in `tests/`. Native features need a native
   compile-and-run check in `tests/run_tests.py`.
3. Run the full suite before proposing a change:

   ```bash
   py -3 tests/run_tests.py
   ```

   On Unix use `python3`. Report exact pass counts and exit status.
4. Documentation must state boundaries honestly. Do not claim a field, backend or
   safety property that is not tested.
5. QIR v0.1 records are pipe-delimited. Embedded C++ text must be one line and must not
   contain `|`.

## Suggested workflow

- Read `docs/STATUS.md` and `docs/LANGUAGE_SPECIFICATION.md` first.
- Add the smallest `.qm` compiler change that implements the feature.
- Add semantic and native tests as appropriate.
- Update `docs/STATUS.md`, the language spec and a release note.
- Keep generated build files out of commits.

## Verification contract

A change is not complete until `py -3 tests/run_tests.py` passes with no `FAIL` markers
and a zero exit status. If no C++ toolchain is available, say so explicitly and do not
claim native verification.

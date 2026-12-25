# Quantamania QIR v0.34 release notes — textual source imports

## Summary

v0.34 adds `import "path/to/file.qm"` as the first source-composition step. The `.qm`
parser records and validates the import; the temporary bootstrap resolves local paths and
inlines the imported source before lexing and semantic analysis. The native backend lowers
all imported definitions normally through QIR.

This is textual inclusion, not a module system. There is no visibility control, symbol
export table, separate compilation, package manager, versioning or linker.

## Syntax

`tests/import_lib.qm`:

```qm
namespace imported:
    function triple(x: number) -> number:
        return x * 3
```

`tests/native_import.qm`:

```qm
import "tests/import_lib.qm"

aim to main:
    do print imported.triple(14)
```

Native output:

```
42
```

Paths are resolved relative to the source file and the project root. A resolved file that
is imported more than once is inlined once. An import path must be a one-line string.

## Changes

- `compiler/lexer.qm` reserves `import` as a keyword.
- `compiler/parser.qm` parses `import "path"` into an `IMPORT` AST node and rejects
  non-string or malformed paths.
- `compiler/semantic.qm` accepts `IMPORT` nodes as orchestration directives without
  adding a new semantic scope.
- `compiler/ir.qm` recognizes `IMPORT` as a supported structural node kind.
- `compiler/cpp_codegen.qm` ignores `IMPORT` nodes; imported definitions are already
  inlined before compilation.
- `bootstrap/quantamania_bootstrap.py` resolves and expands imports during temporary
  orchestration. This is source inclusion, not compiler logic.
- `tests/semantic_import.qm` and `tests/native_import.qm` are wired into
  `tests/run_tests.py`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **29/29 smoke tests passed, 16/16 native integration checks passed, exit code 0**.

The release archive `D:\car 69\Quantamania_QIR_v0_34_Release.zip` contains 117 entries and
was verified from a fresh extraction with the same result. The local MinGW GCC 6.3.0
toolchain compiled generated C++ with `-std=c++14`.

## Boundaries

- No modules, namespaces-as-packages, visibility attributes or export lists.
- No separate compilation, incremental builds or linker model.
- No package manager, version constraints, remote imports or checksums.
- No cyclic-module diagnostics beyond duplicate resolved-file suppression.
- Imported names share the single global semantic scope.

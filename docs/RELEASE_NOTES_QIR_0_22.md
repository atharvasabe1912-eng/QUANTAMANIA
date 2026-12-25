# Quantamania QIR v0.22

## Explicit function return types and correct native type emission

This is a real, tested increment built on the v0.21 source. It completes and hardens the
`->` return-annotation work that was already partly present in the source tree, and fixes
native-backend defects found by an independent audit. Compiler logic remains in `.qm`;
Python is still only the temporary bootstrap/orchestration layer.

### Language surface

```qm
function announce(message: text) -> null:
    do print message
    return

function make_pair(start: number) -> array:
    set values = [40, 41]
    return values

aim to main:
    announce("void-ok")
    set pair = make_pair(40)
    do print pair[0]
    do print pair[1]
```

`-> number`, `-> text`, `-> boolean`, `-> array`, `-> object` and `-> null` are tokenized
and parsed on `function` declarations. Semantic analysis checks return expressions against
the declared type, propagates declared return types to call sites, and rejects unknown
type names on functions. Unannotated functions keep their prior dynamic/inferred behavior.

### Fixes in this release

- `compiler/cpp_codegen.qm`: declared return types and parameter annotations are now mapped
  to real C++ types instead of silently emitting `long long` for everything. Unsupported
  types are reported as diagnostics rather than compiled incorrectly.
- A bare `return` in a `-> null` function now emits `return;`; it no longer emits invalid
  `return 0;` inside a `void` function. Non-`void` functions receive a correctly typed
  default return (`false`, `""`, `{}` or `0`).
- `bootstrap/quantamania_bootstrap.py`: type words are no longer rewritten inside string
  literals, so real source files with annotations parse the same way as embedded test
  strings. The native toolchain is probed for the newest supported standard
  (`c++20` → `c++17` → `c++14`), and QIR dumps use LF line endings.
- `tests/run_tests.py`: two new native regression checks and Windows `.exe` output names.
- New tests: `tests/native_return_types_input.qm` (positive) and
  `tests/native_return_types_unsupported.qm` (negative generator diagnostic).

### Verification

`py -3 tests/run_tests.py` on this machine, both in the work copy and from a fresh extraction of the release ZIP:

- **19/19 smoke tests passed**
- **5/5 native integration checks passed**
- process exit code **0**

Native compile-and-run used `-std=c++14` because the installed `g++.exe (MinGW.org
GCC-6.3.0-1)` rejects `-std=c++20` and `-std=c++17`. The bootstrap prefers C++20 when a
toolchain supports it. No C++20-specific feature is required by the generated code.

The positive regression prints exactly:

```
void-ok
40
41
```

The negative regression fails with:

```
C++ backend does not support type 'object' for return type of function 'unsupported' at line 4
```

### Boundaries and unfinished work

- **METHOD** return annotations are parsed but still not registered/validated by semantic
  analysis; this is a known gap, not a claimed feature.
- `-> object` is diagnosed by the native backend; no object representation exists yet.
- OOP still executes only through the Python bootstrap translator; C++/bytecode backends
  reject class/method nodes.
- Recursive/parameter-dependent inference and variable type propagation (v0.23) were being
  developed concurrently in the authoritative tree and are **not** included in this archive.
- Full audit, remaining inventory and roadmap: `docs/AUDIT_QIR_0_22.md`.

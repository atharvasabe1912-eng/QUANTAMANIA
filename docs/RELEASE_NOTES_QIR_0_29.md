# Quantamania QIR v0.29

## Namespace-based embedded DSL substrate

v0.29 adds typed namespaces. This is the structural foundation for domain libraries:
functions can be grouped under a field name and called with qualified syntax without
adding new core keywords for every domain.

```qm
namespace vmath:
    function square(x: real) -> real:
        return x * x
    function blend(a: real, b: real) -> real:
        return a + b * 2.0

aim to main:
    do print vmath.square(3.0)
    do print vmath.blend(2.0, 4.0)
```

Native output:

```
9
10
```

### What is new

- `namespace name:` blocks are parsed into `NAMESPACE` nodes.
- QIR v0.1 accepts and preserves `NAMESPACE` records through optimization and AST
  rebuilding.
- Semantic analysis registers qualified function names, checks call arity and parameter
  types, reports unknown namespace functions, and infers unannotated namespace-function
  return types.
- Native lowering emits real C++ `namespace name { ... }` blocks with unqualified
  function declarations inside and `name::function(...)` at call sites.
- The temporary Python bootstrap maps `namespace name:` to a Python class only so the
  orchestration layer can execute mixed source text. The native result is produced by
  the `.qm` compiler path.
- Added `tests/semantic_namespace.qm` and `tests/native_namespace.qm`.

### Verification

`py -3 tests/run_tests.py`: **24/24 smoke tests passed, 11/11 native integration checks
passed, exit code 0**. The native regression asserts runtime output, emitted C++
namespace structure, unqualified declarations and qualified call sites.

### Boundaries

This is a name-scoping and typed-function substrate, not a macro system, custom parser
generator, operator-overloading framework, import/package manager, or an actual
`math`, `quantum`, `vfx` or `game` library. Those remain staged work in
`docs/FIELD_STRATEGY.md`.

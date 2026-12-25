# Quantamania QIR v0.31 release notes — typed C++ FFI

## Summary

v0.31 adds typed C++ symbol bindings. A Quantamania program can declare a C++ function
by qualified symbol name with explicit parameter and return types, then call it like a
normal Quantamania function. The binding is checked semantically and lowered through QIR
into a typed C++ wrapper.

This increment deliberately does not claim a full ABI/header/overload/template system.

## Syntax

```qm
cpp include "<cmath>"
ffi c_sqrt(x: real) -> real external "std::sqrt"
ffi c_abs(x: number) -> number external "std::abs"

aim to main:
    do print c_sqrt(16.0)
    do print c_abs(-9)
```

Output:

```
4
9
```

The external name must be a qualified identifier such as `name`, `ns::name` or
`::ns::name`. Arbitrary C++ expressions are rejected in the external-name position.
Parameter and return annotations are mandatory.

## Changes

- `compiler/lexer.qm` reserves `ffi` and `external`.
- `compiler/parser.qm` parses `ffi` declarations, validates qualified C++ symbol names,
  requires explicit types, and lowers each declaration to a typed function containing a
  verified `CPP_EXPR` call.
- `bootstrap/quantamania_bootstrap.py` maps FFI declaration lines to `pass` in the
  temporary Python orchestration layer. Native output still comes from the `.qm`
  lexer/parser/semantic/QIR/codegen path.
- `tests/semantic_ffi.qm` verifies valid declarations, arity checks, argument types,
  invalid external symbols and missing parameter types.
- `tests/native_ffi.qm` verifies native output and generated C++ wrappers.
- `tests/run_tests.py` wires both regressions.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **26/26 smoke tests passed, 13/13 native integration checks passed, exit code 0**.

The release archive `D:\car 69\Quantamania_QIR_v0_31_Release.zip` contains 104 entries,
including the language specification, license, contributing guide, changelog and CI
workflow. A fresh extraction was verified independently with the same result.

The local MinGW GCC 6.3.0 toolchain compiled generated C++ with `-std=c++14`.

## Boundaries

- No header parsing, ABI resolution, C++ overload selection or template binding.
- No pointer/reference types, ownership model, exception translation or library linker
  model.
- No packages or modules; `cpp include` still supplies headers explicitly.
- Raw `cpp include/code/expr` remains unsafe interop and is not made safe by this feature.
- These are typed wrappers around qualified symbol calls, not a new domain library.

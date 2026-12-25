# Quantamania QIR v0.43 release notes — native exception handling

## Summary

v0.43 adds a minimal deterministic exception model to the Quantamania syntax, semantic
checker, QIR kind set and native C++ backend. It is authored in `.qm` compiler sources and
lowers to C++ `std::runtime_error` and `try`/`catch` blocks.

## Syntax

```qm
function risky(value: number) -> number:
    if value < 0:
        throw "negative value"
    return value * 2

aim to main:
    try:
        do print risky(-1)
    catch failure:
        do print failure
```

`catch` may be written without a binding when the message is not needed.

## Verification

```text
py -3 tests/run_tests.py
37/37 smoke tests passed; native integration checks included when toolchain available
native_pass_lines=24
suite_exit=0
```

New checks:

- `tests/semantic_exceptions.qm` accepts the new syntax, rejects non-text `throw` values,
  and rejects `try` without `catch`.
- `tests/native_exceptions.qm` compiles and runs with output
  `8\nnegative value\ngeneric catch`. Generated C++ is asserted to contain
  `throw std::runtime_error("negative value");`,
  `} catch (const std::exception& qm_active_exception) {`, and
  `std::string failure = qm_active_exception.what();`.

## Boundaries

- Native C++ backend only. The bytecode VM does not yet execute `TRY`/`THROW`.
- `throw` accepts text values only; there are no typed exception classes, exception
  inheritance, `finally`, rethrow, exception filters or `try`-with-resources.
- A `catch` binding is a text message, not an exception object.
- Existing C++ `std::out_of_range` diagnostics from indexing and buffers are unchanged.
- No claim of ABI-safe exceptions across raw C++ interop or FFI boundaries is made.

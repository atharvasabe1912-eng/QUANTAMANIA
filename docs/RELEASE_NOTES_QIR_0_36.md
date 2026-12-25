# Quantamania QIR v0.36 release notes — buffer operations and iteration

## Summary

v0.36 expands the v0.35 byte-buffer substrate with safe operations and native iteration.
`buffer_append`, `buffer_slice`, `buffer_xor` and `buffer_equal` are typed built-ins that
lower through QIR into checked C++ helpers. `for byte in buffer_value:` is accepted by
semantic analysis and lowers to a range-based C++ loop over the native buffer.

## Syntax

```qm
aim to main:
    set a = buffer([1, 2, 255])
    set b = buffer([3, 4, 255])
    set total = 0
    for byte in a:
        total = total + byte
    set c = buffer_xor(a, b)
    set appended = buffer_append(a, 7)
    set sliced = buffer_slice(appended, 1, 3)
    do print c[0]
    do print total
```

`buffer_append(buffer, byte)` checks the byte and returns an updated buffer.
`buffer_slice(buffer, start, end)` returns a half-open copy with normalized negative
indexes and bounds checks. `buffer_xor(left, right)` checks equal lengths and returns an
element-wise XOR buffer. `buffer_equal(left, right)` returns a boolean. `len()` and
indexed reads/writes continue to use the v0.35 checked helpers.

## Changes

- `compiler/semantic.qm` registers the four built-ins, validates arity, argument types,
  literal byte ranges and numeric slice indexes, types their results and allows buffers as
  `for` iterables.
- `compiler/cpp_codegen.qm` lowers the built-ins to `qm_buffer_append`,
  `qm_buffer_slice`, `qm_buffer_xor` and `qm_buffer_equal`, emits the checked helpers and
  types their results in the native type environment.
- `compiler/ir.qm` tags buffer-operation and `len` calls with accurate QIR result types.
- `tests/semantic_buffer_ops.qm` and `tests/native_buffer_ops.qm` are wired into
  `tests/run_tests.py`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **31/31 smoke tests passed, 18/18 native integration checks passed, exit code 0**.

The local MinGW GCC 6.3.0 toolchain compiled generated C++ with `-std=c++14`.

## Boundaries

- Native backend only; the bytecode VM still has no buffer representation or buffer operations.
- `buffer_append` mutates its first argument and also returns the buffer; there is no
  immutable/persistent buffer model.
- No slices as views (slice returns a copy), append/remove at arbitrary positions,
  iterators beyond native `for`, string/object buffers, pointer views or `unsafe` layer.
- Range and size violations throw C++ `std::out_of_range` / `std::invalid_argument`, not a
  Quantamania-level exception type.

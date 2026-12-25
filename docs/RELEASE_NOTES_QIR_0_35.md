# Quantamania QIR v0.35 release notes — safe byte buffers

## Summary

v0.35 adds a native safe byte-buffer substrate. `buffer([...])` is a built-in constructor
for integer byte values from 0 to 255. Semantic analysis rejects non-array arguments,
non-integer or out-of-range elements, invalid indexing, invalid indexed writes and
arithmetic on buffers. The generated C++ uses a `std::vector<long long>` alias with checks
on construction and assignment. Reads reuse the existing bounds-checked `qm_index` helper,
so negative indexes address from the end.

This is a native-only primitive. There is no VM/bytecode buffer representation, no
`unsigned char` storage, no slices/append/remove, no object buffers and no standalone
Quantamania exception runtime.

## Syntax

```qm
aim to main:
    set b = buffer([1, 2, 255])
    b[1] = 200
    do print b[1]
    do print b[-1]
    do print len(b)
```

Native output:

```
200
255
3
```

Generated C++ includes:

```cpp
using qm_buffer = std::vector<long long>;
qm_buffer qm_make_buffer(const std::vector<long long>& values) { /* 0..255 checks */ }
void qm_buffer_set(qm_buffer& values, long long index, long long value) { /* checks */ }
```

## Changes

- `compiler/semantic.qm` adds the `buffer` built-in type, byte-literal validation,
  `len(buffer)`, buffer indexing, indexed buffer writes, operator rejection and typed
  function parameter/return support.
- `compiler/cpp_codegen.qm` maps `buffer` to `qm_buffer`, lowers construction to
  `qm_make_buffer(...)`, lowers writes to `qm_buffer_set(...)`, emits checked helpers and
  types indexed reads as `long long`.
- `tests/semantic_buffer.qm` covers accepted use plus non-array, real-element,
  out-of-range element, out-of-range write and operator rejection.
- `tests/native_buffer.qm` verifies native output, generated C++ helpers and QIR
  construction records.
- `tests/semantic_type_safety.qm` and `tests/run_tests.py` were updated for the v0.35
  diagnostics and native check.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **30/30 smoke tests passed, 17/17 native integration checks passed, exit code 0**.

The release archive `Quantamania_QIR_v0_35_Release.zip` contains the full project and was
verified from a fresh extraction. The local MinGW GCC 6.3.0 toolchain compiled generated
C++ with `-std=c++14`.

## Boundaries

- Native C++ backend only; the bytecode VM does not implement buffers.
- No `unsigned char` representation, pointer views, `unsafe` layer or syscalls.
- No slices, append/remove, iteration protocol, serialization or string buffers.
- Range violations currently throw C++ `std::out_of_range`, not a Quantamania-level
  exception type.
- Static byte-range checks cover literal elements and writes; dynamic values are checked
  by generated C++ at runtime.

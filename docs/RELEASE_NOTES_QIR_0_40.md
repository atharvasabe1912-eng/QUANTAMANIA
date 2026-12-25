# Quantamania QIR v0.40 release notes — initial field libraries

## Summary

v0.40 adds five initial domain libraries authored entirely in Quantamania source:
`security`, `sys`, `ml`, `hdl`, and `nano`. They are deterministic helpers built on the
verified numeric and buffer substrate, not complete domain stacks. Each library lowers
through QIR to native C++ like the existing `math`, `quantum`, `vfx` and `game` libraries.

## Added libraries

- `stdlib/security.qm`: `xor_mask`, `byte_sum`, `in_byte_range`.
- `stdlib/sys.qm`: `clamp_index`, `is_power_of_two`.
- `stdlib/ml.qm`: `relu`, `mean`.
- `stdlib/hdl.qm`: `parity_bit`, `bus_sum`.
- `stdlib/nano.qm`: `density`, `scaled_length`.

Example:

```qm
aim to main:
    set a = buffer([1, 2])
    set b = buffer([3, 0])
    set masked = security.xor_mask(a, b)
    do print masked[0]
    do print masked[1]
    do print ml.mean(vector([1.0, 2.0, 3.0]))
    do print hdl.parity_bit(7)
```

## Changes

- Added the five `stdlib/*.qm` namespaces and loaded them in dependency order through the
  temporary orchestration layer.
- Added `tests/field_libraries_scalar.qm` for the temporary frontend and
  `tests/field_libraries.qm` for native compile-and-run, wired into `tests/run_tests.py`.
- No new parser, semantic, IR or backend primitive was added; this increment proves the
  existing substrate can host additional field-specific libraries.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **35/35 smoke tests passed, 22/22 native integration checks passed, exit code 0**.

The native check verifies the expected output plus `namespace security`, `namespace sys`,
`namespace ml`, `namespace hdl`, `namespace nano`, `security::xor_mask` and `ml::mean`
markers in generated C++.

## Boundaries

- These are initial arithmetic/buffer helpers, not production domain libraries.
- `security` is not cryptography: no hashing, authenticated encryption, randomness,
  constant-time guarantees or key management.
- `sys` exposes no syscalls, `unsafe` blocks, raw pointers or process/thread control.
- `ml` has no tensors, gradients, training, autodiff or model format.
- `hdl` is pure integer math, not an HDL simulator or hardware synthesis tool.
- `nano` is scalar unit math, not molecular simulation.
- There is still no package manager, module linker, visibility model or separate
  compilation/linking model.

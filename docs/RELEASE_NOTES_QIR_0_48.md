# Release notes — QIR v0.48 (additional domain helper primitives)

## Summary

QIR v0.48 adds further deterministic helper primitives across GPU, processor, embedded,
and nano/IC stdlib namespaces, extending the bounded domain helper substrate.

## Implemented

- Expanded `stdlib/gpu.qm`: group/work-item count, strided index, and group-leader helpers.
- Expanded `stdlib/processor.qm`: alignment, sign-extend, branch-target, and overflow flag helpers.
- Expanded `stdlib/embedded.qm`: ring advance, register field read, timer tick and duty clamp helpers.
- Expanded `stdlib/nano.qm`: series/parallel resistance, RC time constant, and feature-density helpers.
- Added `tests/domain_v048_scalar.qm` and `tests/domain_v048.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **42/42 smoke tests passed, 27/27 native integration checks passed, exit code 0**.

## Boundaries

- Deterministic helper libraries only; not GPU runtime/backend, processor simulator/ISA
  implementation, embedded RTOS/HAL/driver stack, or IC fabrication/simulation toolchain.
- Subject to existing verified-subset limitations and bootstrap-vs-native numeric formatting
  differences in some integer-division cases.

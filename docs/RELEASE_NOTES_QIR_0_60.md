# Release notes — QIR v0.60 (additional math/sys/collections/nano/security/HDL/embedded/VFX helpers)

## Summary

QIR v0.60 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and VFX namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `smoothstep01`, `step01`.
- Expanded `stdlib/sys.qm`: `saturating_sub`.
- Expanded `stdlib/collections.qm`: `clamp_value`.
- Expanded `stdlib/nano.qm`: `pressure_fa`, `acceleration_fm`.
- Expanded `stdlib/security.qm`: `is_ascii_alnum`.
- Expanded `stdlib/hdl.qm`: `increment_mod`.
- Expanded `stdlib/embedded.qm`: `timer_prescaler`.
- Expanded `stdlib/vfx.qm`: `mix_clamped`.
- Added `tests/domain_v060_scalar.qm` and `tests/domain_v060.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **54/54 smoke tests passed, 39/39 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

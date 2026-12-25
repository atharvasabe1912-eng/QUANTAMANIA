# Release notes — QIR v0.63 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.63 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `delta`, `average3`.
- Expanded `stdlib/sys.qm`: `is_positive`, `is_negative`.
- Expanded `stdlib/collections.qm`: `count_negative`.
- Expanded `stdlib/nano.qm`: `capacitive_energy`.
- Expanded `stdlib/security.qm`: `is_ascii_whitespace`.
- Expanded `stdlib/hdl.qm`: `invert_bus`.
- Expanded `stdlib/embedded.qm`: `adc_from_voltage` (real, clamped).
- Expanded `stdlib/game.qm`: `xp_to_next` (integer remainder semantics, consistent across smoke/native).
- Added `tests/domain_v063_scalar.qm` and `tests/domain_v063.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **57/57 smoke tests passed, 42/42 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

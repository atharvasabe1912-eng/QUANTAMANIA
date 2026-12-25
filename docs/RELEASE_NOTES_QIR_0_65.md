# Release notes — QIR v0.65 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.65 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `sum3`.
- Expanded `stdlib/sys.qm`: `signum`.
- Expanded `stdlib/collections.qm`: `any_negative`.
- Expanded `stdlib/nano.qm`: `voltage_divider_vout`.
- Expanded `stdlib/security.qm`: `is_ascii_graphic`.
- Expanded `stdlib/hdl.qm`: `zero_bus`.
- Expanded `stdlib/embedded.qm`: `percent_from_duty`.
- Expanded `stdlib/game.qm`: `heal_clamped`.
- Added `tests/domain_v065_scalar.qm` and `tests/domain_v065.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **59/59 smoke tests passed, 44/44 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

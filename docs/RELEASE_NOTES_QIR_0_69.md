# Release notes — QIR v0.69 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.69 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `negate`.
- Expanded `stdlib/sys.qm`: `abs_number`.
- Expanded `stdlib/collections.qm`: `count_above`.
- Expanded `stdlib/nano.qm`: `power_kw`.
- Expanded `stdlib/security.qm`: `is_ascii_hex_digit`.
- Expanded `stdlib/hdl.qm`: `set_bit`.
- Expanded `stdlib/embedded.qm`: `voltage_divider_ratio`.
- Expanded `stdlib/game.qm`: `has_mana`.
- Added `tests/domain_v069_scalar.qm` and `tests/domain_v069.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **63/63 smoke tests passed, 48/48 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

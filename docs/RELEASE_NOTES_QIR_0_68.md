# Release notes — QIR v0.68 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.68 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `saturate01`.
- Expanded `stdlib/sys.qm`: `abs_int`.
- Expanded `stdlib/collections.qm`: `has_zero`.
- Expanded `stdlib/nano.qm`: `power_watts`.
- Expanded `stdlib/security.qm`: `is_ascii_separator`.
- Expanded `stdlib/hdl.qm`: `toggle_bit`.
- Expanded `stdlib/embedded.qm`: `rpm_from_hz`.
- Expanded `stdlib/game.qm`: `cooldown_ready`.
- Added `tests/domain_v068_scalar.qm` and `tests/domain_v068.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **62/62 smoke tests passed, 47/47 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

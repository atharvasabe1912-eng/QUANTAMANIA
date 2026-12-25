# Release notes — QIR v0.70 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.70 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `clamp_real`.
- Expanded `stdlib/sys.qm`: `is_between`.
- Expanded `stdlib/collections.qm`: `count_below`.
- Expanded `stdlib/nano.qm`: `energy_joules`.
- Expanded `stdlib/security.qm`: `is_ascii_octdigit`.
- Expanded `stdlib/hdl.qm`: `clear_bit`.
- Expanded `stdlib/embedded.qm`: `duty_cycle`.
- Expanded `stdlib/game.qm`: `can_afford`.
- Added `tests/domain_v070_scalar.qm` and `tests/domain_v070.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **64/64 smoke tests passed, 49/49 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

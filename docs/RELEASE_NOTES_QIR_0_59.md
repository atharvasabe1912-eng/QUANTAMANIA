# Release notes — QIR v0.59 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.59 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `deadzone`, `lerp_unclamped`.
- Expanded `stdlib/sys.qm`: `min_number`, `max_number`.
- Expanded `stdlib/collections.qm`: `count_nonzero`, `count_positive`.
- Expanded `stdlib/nano.qm`: `work_fd`, `power_iv`.
- Expanded `stdlib/security.qm`: `is_ascii_control`, `to_upper_ascii`.
- Expanded `stdlib/hdl.qm`: `compare_ne`.
- Expanded `stdlib/embedded.qm`: `adc_voltage`.
- Expanded `stdlib/game.qm`: `is_critical`.
- Added `tests/domain_v059_scalar.qm` and `tests/domain_v059.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **53/53 smoke tests passed, 38/38 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

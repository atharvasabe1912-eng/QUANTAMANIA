# Release notes — QIR v0.67 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.67 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `inverse01`.
- Expanded `stdlib/sys.qm`: `clamp_int`.
- Expanded `stdlib/collections.qm`: `any_positive`.
- Expanded `stdlib/nano.qm`: `resistance_parallel`.
- Expanded `stdlib/security.qm`: `is_ascii_visible`.
- Expanded `stdlib/hdl.qm`: `is_low`.
- Expanded `stdlib/embedded.qm`: `adc_to_percent`.
- Expanded `stdlib/game.qm`: `mana_after_cast`.
- Added `tests/domain_v067_scalar.qm` and `tests/domain_v067.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **61/61 smoke tests passed, 46/46 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

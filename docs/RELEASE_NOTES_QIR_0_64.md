# Release notes — QIR v0.64 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.64 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `fraction` (safe divide).
- Expanded `stdlib/collections.qm`: `count_zero`.
- Expanded `stdlib/nano.qm`: `inductive_energy`.
- Expanded `stdlib/game.qm`: `damage_after_armor`.
- Added `tests/domain_v064_scalar.qm` and `tests/domain_v064.qm` (smoke + native).
- Reused existing verified helpers in tests: `math.midpoint`, `sys.is_even/is_odd`, `security.is_ascii_control`, `hdl.xnor_bit`, `embedded.adc_voltage`.

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **58/58 smoke tests passed, 43/43 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

# Release notes — QIR v0.66 (additional math/sys/collections/nano/security/HDL/embedded/game helpers)

## Summary

QIR v0.66 adds further bounded helper primitives across math, systems, collections,
nano/IC, security, HDL, embedded, and game namespaces.

## Implemented

- Expanded `stdlib/math.qm`: `product3`.
- Expanded `stdlib/sys.qm`: `is_nonzero`.
- Expanded `stdlib/collections.qm`: `all_negative`.
- Expanded `stdlib/nano.qm`: `current_divider_i1`.
- Expanded `stdlib/security.qm`: `is_ascii_blank`.
- Expanded `stdlib/hdl.qm`: `is_high`.
- Expanded `stdlib/embedded.qm`: `duty_from_percent`.
- Expanded `stdlib/game.qm`: `shield_after_hit`.
- Added `tests/domain_v066_scalar.qm` and `tests/domain_v066.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **60/60 smoke tests passed, 45/45 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

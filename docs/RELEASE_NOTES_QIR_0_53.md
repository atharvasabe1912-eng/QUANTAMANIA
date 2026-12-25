# Release notes — QIR v0.53 (additional ML/HDL/nano/GPU/game/security helpers)

## Summary

QIR v0.53 adds further bounded helper primitives across ML, HDL, nano/IC, GPU, game,
and security namespaces.

## Implemented

- Expanded `stdlib/ml.qm`: `l1_norm`, `max_error`.
- Expanded `stdlib/hdl.qm`: `majority3`, `implies_bit`.
- Expanded `stdlib/nano.qm`: `energy_pt`, `period_from_frequency`, `frequency_from_period`.
- Expanded `stdlib/gpu.qm`: `total_threads`, `block_offset_2d`, `is_last_in_group`.
- Expanded `stdlib/game.qm`: `clamp_speed`, `score_after`.
- Expanded `stdlib/security.qm`: `is_zero_byte`, `clamp_to_mask`.
- Added `tests/domain_v053_scalar.qm` and `tests/domain_v053.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **47/47 smoke tests passed, 32/32 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete domain stacks/toolchains/runtimes.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

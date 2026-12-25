# Release notes — QIR v0.51 (additional VFX/game/nano/embedded/security helpers)

## Summary

QIR v0.51 adds further bounded helper primitives across VFX, game, nano/IC, embedded,
and security namespaces.

## Implemented

- Expanded `stdlib/vfx.qm`: `clamp_color`, `lerp_scalar`.
- Expanded `stdlib/game.qm`: `step_toward_scalar`, `is_alive`.
- Expanded `stdlib/nano.qm`: `current_from_vr`, `power_vi`.
- Expanded `stdlib/embedded.qm`: `adc_percent`, `gpio_high`.
- Expanded `stdlib/security.qm`: `mask_high_nibble`, `is_all_ones_byte`.
- Added `tests/domain_v051_scalar.qm` and `tests/domain_v051.qm` (smoke + native).

## Verification

From the project root:

```bash
py -3 tests/run_tests.py
```

Result (local): **45/45 smoke tests passed, 30/30 native integration checks passed, exit code 0**.

## Boundaries

- Helper primitives on the existing verified substrate; not complete engines, runtimes,
  simulators, HAL/RTOS, or security suites.
- Subject to existing subset limitations and bootstrap-vs-native numeric formatting differences.

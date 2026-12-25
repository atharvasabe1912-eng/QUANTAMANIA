# Release notes — QIR v0.119 (game direction/distance/tolerance helpers)

## Summary

QIR v0.119 adds deterministic scalar game math helpers to `stdlib/game.qm`.

## Implemented

- `game.direction1d(current, target)` returns `-1`, `0` or `1` toward the target.
- `game.manhattan_distance2d(ax, ay, bx, by)` returns the 2D Manhattan distance.
- `game.chebyshev_distance2d(ax, ay, bx, by)` returns the 2D Chebyshev distance.
- `game.within_tolerance(a, b, tolerance)` checks scalar closeness.
- Added `tests/game_grid_helpers.qm` and `tests/native_game_grid_helpers.qm`.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **106/106 smoke tests passed, 76/76 native
integration checks passed, exit code 0**.

## Boundaries

These are scalar geometry helpers, not a game engine, physics solver, renderer, audio engine
or asset pipeline.

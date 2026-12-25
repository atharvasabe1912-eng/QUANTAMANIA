# Release notes — QIR v0.104 (game motion and collision helpers)

## Summary

QIR v0.104 adds a bounded motion and collision-predicate slice to the `game` standard library.

## Implemented

- `game.accelerate(velocity, acceleration, delta)` for vector velocity updates.
- `game.velocity_after_drag(velocity, drag, delta)` for clamped drag.
- `game.speed_after_friction(speed, friction, delta)` for scalar speed loss.
- `game.point_in_circle`, `game.circle_overlap` and `game.rect_contains` predicates.
- Scalar/predicate coverage in `tests/game_motion_helpers.qm`.
- Native vector coverage in `tests/native_game_motion.qm`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **92/92 smoke tests passed, 62/62 native integration checks passed, exit code 0**.

## Boundaries

Helper-library increment only. These are deterministic motion and overlap helpers, not a physics engine, broad-phase collision system, ECS, renderer, or complete game engine.

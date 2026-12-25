# Release notes — QIR v0.103 (VFX color compositing helpers)

## Summary

QIR v0.103 adds a bounded color-compositing slice to the `vfx` standard library.

## Implemented

- `vfx.overlay_channel` and `vfx.overlay` for overlay blending.
- `vfx.screen_channel` and `vfx.screen_blend` for screen blending.
- `vfx.alpha_channel` and `vfx.alpha_blend` for clamped alpha interpolation.
- Scalar helpers are covered by `tests/vfx_color_channels.qm`.
- Vector helpers are covered by `tests/native_vfx_color_compositing.qm` through the native C++ backend.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **91/91 smoke tests passed, 61/61 native integration checks passed, exit code 0**.

## Boundaries

Helper-library increment only. These are deterministic color-math functions, not a renderer, compositor, asset pipeline, GPU compute layer, or complete VFX stack.

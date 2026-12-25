# Release notes — QIR v0.118 (GPU tiling/offset/bank/occupancy helpers)

## Summary

QIR v0.118 adds bounded CPU-side dispatch/index helpers to `stdlib/gpu.qm` and packages the
v0.117 quantum measurement statistics helpers in the same release ZIP.

## Implemented

- `gpu.tile_end_exclusive(tile_id, tile_size, total)` returns the clamped exclusive end of a tile.
- `gpu.linear_byte_offset(x, y, width, bytes_per_element)` converts a 2D index to a byte offset.
- `gpu.shared_bank_stride(width, bank_count)` returns an odd stride for bank-conflict avoidance.
- `gpu.occupancy_fraction(active_warps, max_warps)` returns the active/max warps ratio as `real`.
- Extended `tests/gpu_dispatch_helpers.qm` with smoke and native regressions.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **105/105 smoke tests passed, 75/75 native
integration checks passed, exit code 0**.

## Boundaries

These are deterministic CPU-side dispatch/index math primitives. They do not provide a GPU
runtime, device allocator, kernel launcher, shader compiler or hardware backend.

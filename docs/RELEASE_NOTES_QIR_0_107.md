# Release notes — QIR v0.107 (GPU dispatch and memory-budget helpers)

## Summary

QIR v0.107 adds a bounded GPU dispatch and resource-budget helper slice to the `gpu` standard library.

## Implemented

- `gpu.is_active_thread(global_id, total)` checks a global lane against a work size.
- `gpu.required_threads(total_items, items_per_thread)` computes a budgeted thread count.
- `gpu.shared_mem_bytes(elements, bytes_per_element)` returns the byte budget, or `0` for non-positive inputs.
- `gpu.tile_linear(x, y, tiles_x)` linearizes a 2D tile coordinate.
- `gpu.occupancy_percent(active_warps, max_warps)` returns `0.0` for a non-positive maximum, otherwise the occupancy percentage.
- Regression coverage in `tests/gpu_dispatch_helpers.qm` through the bootstrap and native C++ backend.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **95/95 smoke tests passed, 65/65 native integration checks passed, exit code 0**.

## Boundaries

Deterministic indexing and budget helpers only. No GPU runtime, device memory allocator, kernel launcher, scheduler, shader compiler, or hardware backend is claimed.

# Release notes — QIR v0.106 (quantum measurement and gate helpers)

## Summary

QIR v0.106 adds a bounded quantum measurement/gate helper slice to the `quantum` standard library.

## Implemented

- `quantum.prob_from_amplitudes(real_part, imag_part)` computes amplitude magnitude squared.
- `quantum.measurement_probability(count, total)` returns a ratio, or `0.0` when `total <= 0`.
- `quantum.bloch_vector(state)` returns `[2*x0*x1, 0.0, p0-p1]` for a real 2-state vector.
- `quantum.pauli_y()`, `quantum.rotation_y(theta)`, and `quantum.cnot()` matrix helpers.
- `rotation_y` uses C++ `std::cos`/`std::sin` via FFI and normalizes `-0` for a zero angle.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **94/94 smoke tests passed, 64/64 native integration checks passed, exit code 0**.

## Boundaries

Deterministic helper slice only. No complex state-vector simulator, multi-qubit runtime, measurement/collapse engine, noise model, or quantum hardware stack is claimed.

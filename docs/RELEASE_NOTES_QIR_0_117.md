# QIR v0.117 release notes — quantum measurement statistics helpers

## Summary

QIR v0.117 adds four deterministic scalar helpers to `stdlib/quantum.qm` for bounded
measurement-statistics calculations. They build on the existing real-number substrate and
lower through the verified QIR/native C++ path.

## Implemented

- `quantum.expectation_z(p0, p1)` returns `p0 - p1`.
- `quantum.purity2(p0)` returns `p0 * p0 + (1 - p0) * (1 - p0)`.
- `quantum.visibility(max_count, min_count)` returns the normalized count difference,
  with `0.0` for a zero total.
- `quantum.estimated_counts(total, probability)` returns the scaled count estimate.
- Added `tests/quantum_statistics_helpers.qm` and
  `tests/native_quantum_statistics_helpers.qm`, wired into `tests/run_tests.py`.

## Verification

From the project root, `py -3 tests/run_tests.py` passes **105/105 smoke tests and
75/75 native integration checks, exit code 0**. A fresh extraction of
`Quantamania_QIR_v0_117_Release.zip` at
`C:\Users\athar\AppData\Local\Temp\opencode\qm_v117_verify` also exited 0 with 105/105
smoke tests and 75 native checks.

## Boundaries

This is a deterministic scalar probability-statistics increment only. It is not a full
quantum simulator, sampling/measurement/collapse engine, noise model, complex state vector,
or quantum hardware stack, and it makes no claim about quantum advantage.

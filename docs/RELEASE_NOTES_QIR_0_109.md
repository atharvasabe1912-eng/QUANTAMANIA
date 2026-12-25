# Release notes — QIR v0.109 (ML loss and similarity helpers)

## Summary

QIR v0.109 adds a bounded ML loss and vector-similarity slice to the `ml` standard library.

## Implemented

- `ml.hinge_loss(prediction, target, margin)` returns `max(0, abs(margin) - target * prediction)`.
- `ml.cosine_similarity(a, b)` returns `0.0` for a zero-norm operand.
- `ml.euclidean_distance(a, b)` and `ml.manhattan_distance(a, b)` compute bounded vector distances.
- `ml.normalize_vector(values)` returns the input unchanged for a zero-magnitude vector.
- Scalar smoke coverage in `tests/ml_loss_scalar.qm`; native vector coverage in `tests/native_ml_similarity.qm`.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **97/97 smoke tests passed, 67/67 native integration checks passed, exit code 0**.

## Boundaries

Deterministic numeric helpers only. No automatic differentiation, tensors, model runtime, embedding store, or complete ML/AI stack is claimed.

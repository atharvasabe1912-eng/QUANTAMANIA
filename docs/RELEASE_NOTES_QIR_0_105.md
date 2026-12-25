# Release notes — QIR v0.105 (ML metrics and optimizer primitives)

## Summary

QIR v0.105 adds a bounded classification-metrics and optimizer slice to the `ml` standard library.

## Implemented

- `ml.accuracy(correct, total)`, `ml.precision(true_positive, false_positive)`, `ml.recall(true_positive, false_negative)` and `ml.f1_score(precision, recall)`.
- Metric helpers return `0.0` when their denominator is non-positive.
- `ml.gradient_step(weight, gradient, learning_rate)` computes `weight - learning_rate * gradient`.
- `ml.huber_loss(error, delta)` uses `0.5 * error^2` up to `abs(delta)` and the linear form beyond it.
- Regression coverage in `tests/ml_metrics_optimizer.qm` through the bootstrap and native C++ backend.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **93/93 smoke tests passed, 63/63 native integration checks passed, exit code 0**.

## Boundaries

Deterministic scalar helpers only. No tensors, automatic differentiation, training loop, optimizer suite, model runtime, or complete machine-learning stack is claimed.

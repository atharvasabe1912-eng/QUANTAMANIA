# Release notes — QIR v0.110 (break/continue loop control flow)

## Summary

QIR v0.110 verifies and packages `break` and `continue` loop control flow across the existing compiler pipeline.

## Implemented

- `break` exits the nearest enclosing loop.
- `continue` skips to the next iteration / range increment.
- Semantic analysis rejects break/continue outside loops.
- QIR lowers break/continue to patched jumps; native C++ emits `break;` / `continue;`.
- Regressions cover while and numeric range-for loops in smoke and native builds.

## Verification target

Run `py -3 tests/run_tests.py`. Expected: **98/98 smoke tests passed, 68/68 native integration checks passed, exit code 0**.

## Boundaries

Existing loop forms only. No labeled break/continue, switch/match, or broader control-flow redesign is claimed.

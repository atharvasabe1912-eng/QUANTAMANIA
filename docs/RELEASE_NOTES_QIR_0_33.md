# Quantamania QIR v0.33 release notes — VFX and game helper libraries

## Summary

v0.33 adds vector/scalar arithmetic to the numeric core and two new field-specific
libraries authored in Quantamania source: `stdlib/vfx.qm` and `stdlib/game.qm`. Standard
library loading is now dependency-ordered so generated C++ namespaces are declared before
dependent calls.

This increment builds on the verified v0.32 baseline. It is math/state helper support for
VFX and game-style code, not a renderer, engine, ECS or GPU compute layer.

## Changes

- `compiler/cpp_codegen.qm` lowers `vector * real`, `real * vector` and `vector / real`
  through a generated `qm_vector_scale` helper.
- `compiler/semantic.qm` accepts vector/scalar multiplication and division and still
  rejects `vector / vector` with a diagnostic.
- `stdlib/vfx.qm` adds `sin_hash`, `floor_value`, `fade`, `value_noise`, `mix`, `color`
  and `add_color`. The FFI wrappers bind `std::sin` and `std::floor`.
- `stdlib/game.qm` adds `clamp01`, `distance`, `move_toward`, `health_after` and
  `deterministic_spawn` using `math`, `vfx` and vector-scalar arithmetic.
- `bootstrap/quantamania_bootstrap.py` loads standard libraries in dependency order:
  `core → math → vfx → quantum → game → collections`.
- `tests/semantic_vfx_game.qm` verifies valid calls, arity rejection, argument-type
  rejection and vector-division rejection.
- `tests/native_vfx_game.qm` verifies native output and generated C++ namespace lowering.
- Both regressions are wired into `tests/run_tests.py`.

## Native output verified

Input: `tests/native_vfx_game.qm`

```qm
aim to main:
    set a = vfx.color(0.0, 0.5, 1.0)
    set b = vfx.color(1.0, 0.0, 0.0)
    do print vfx.mix(a, b, 0.5)
    do print vfx.add_color(a, b)
    do print vfx.fade(0.5)
    do print vfx.floor_value(vfx.value_noise(1.0))

    set p = vector([0.0, 0.0])
    set target = vector([3.0, 4.0])
    do print game.distance(p, target)
    do print game.move_toward(p, target, 0.5)
    do print game.health_after(100.0, 30.0)
    do print game.clamp01(1.5)
```

Output:

```
[0.5, 0.25, 0.5]
[1, 0.5, 1]
0.5
0
5
[1.5, 2]
70
1
```

The generated C++ contains `namespace vfx {`, `namespace game {`, `qm_vector_scale(`,
`vfx::mix(a, b, 0.5)`, `game::distance(p, target)`, `std::sin(x)` and `std::floor(x)`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **28/28 smoke tests passed, 15/15 native integration checks passed, exit code 0**.

The release archive `D:\car 69\Quantamania_QIR_v0_33_Release.zip` contains 113 entries,
including the language specification, license, contributing guide, changelog, CI workflow
and this release note. It was verified from a fresh extraction with the same result. The
local MinGW GCC 6.3.0 toolchain compiled generated C++ with `-std=c++14`.

## Boundaries

- No renderer, GPU kernels, compute shaders or graphics API integration.
- No ECS, real-time loop, asset pipeline, collision system, physics engine or gameplay
  framework.
- `value_noise` is a simple deterministic hash/sine helper, not production-grade noise.
- No import statement, package manager or separate library linker model.
- No claims about ML, security, systems, HDL, nanotech or general field completeness.

# Changelog

## v0.119 — game direction/distance/tolerance helpers

- Added `game.direction1d`, `game.manhattan_distance2d`, `game.chebyshev_distance2d` and `game.within_tolerance` to `stdlib/game.qm`.
- Added smoke and native regressions covering direction, fractional distances and tolerance checks.
- Full suite: 106/106 smoke tests, 76/76 native integration checks, exit code 0.
- Boundaries: deterministic scalar game math helpers only; no full game engine, physics, rendering or audio stack.

## v0.118 — GPU tiling/offset/bank/occupancy helpers

- Added `gpu.tile_end_exclusive`, `gpu.linear_byte_offset`, `gpu.shared_bank_stride` and `gpu.occupancy_fraction` to `stdlib/gpu.qm`.
- Extended `tests/gpu_dispatch_helpers.qm` with smoke/native regressions for canonical values and invalid-size boundaries.
- Full suite: 105/105 smoke tests, 75/75 native integration checks, exit code 0.
- This release also packages the v0.117 quantum statistics helpers.
- Boundaries: dispatch/index math primitives only; no GPU runtime, device allocator, kernel launcher or hardware backend.

## v0.117 — quantum measurement statistics helpers

- Added `quantum.expectation_z(p0, p1)`, `quantum.purity2(p0)`, `quantum.visibility(max_count, min_count)` and `quantum.estimated_counts(total, probability)` to `stdlib/quantum.qm`.
- Added smoke and native regressions covering canonical values and zero/total boundaries in `tests/quantum_statistics_helpers.qm` and `tests/native_quantum_statistics_helpers.qm`.
- Full suite: 105/105 smoke tests, 75/75 native integration checks, exit code 0.
- Boundaries: deterministic scalar probability statistics only; no full quantum simulator, measurement/collapse engine, noise model, or quantum hardware.

## v0.116 — processor nibble/bit-position helpers

- Added `processor.swap_nibbles8`, `processor.parity8`, `processor.leading_zeros8` and `processor.trailing_zeros8`.
- Added smoke and native regressions covering canonical values and zero/all-ones boundaries.
- Full suite: 104/104 smoke tests, 74/74 native integration checks, exit code 0.
- Boundaries: byte-oriented helpers for non-negative values; not an ISA emulator or fixed-width integer type.

## v0.115 — processor bit helpers

- Added `processor.rotate_left8`, `processor.rotate_right8`, `processor.reverse_bits8` and `processor.popcount8`.
- Added smoke and native regressions covering canonical values, full-byte boundaries and count wrapping.
- Full suite: 103/103 smoke tests, 73/73 native integration checks, exit code 0.
- Boundaries: byte-oriented helpers for non-negative counts; not an ISA emulator or fixed-width integer type.

## v0.114 — bitwise XOR operator and compound assignment

- Added the word operator `bxor` for integer bitwise XOR, plus compound assignment `bxor=`.
- `bxor` sits between `|` and `&` in precedence, matching the Python bitwise precedence model.
- Lowering covers parser, semantic integer-operand checks, QIR, bytecode/VM and native C++ generation.
- Added smoke and native regressions for XOR expressions, precedence, name/array/buffer compound assignment.
- Full suite: 102/102 smoke tests, 72/72 native integration checks, exit code 0.
- Boundaries: integer XOR only; `^` remains exponentiation, and no fixed-width integer contract is claimed.

## v0.113 — compound bitwise assignments

- Added `&=`, `|=`, `<<=` and `>>=` for named variables, object fields, array elements and buffer elements.
- Extended the lexer with three-character operator scanning for `<<=`/`>>=` while preserving existing two-character tokens.
- VM lowering reuses the integer `BIT_AND`/`BIT_OR`/`SHIFT_LEFT`/`SHIFT_RIGHT` opcodes; native C++ emits guarded shift helpers for shift-assignment forms.
- Added smoke and native regressions covering name, array and buffer compound assignments.
- Full suite: 101/101 smoke tests, 71/71 native integration checks, exit code 0.
- Boundaries: integer targets only; no bitwise compound assignment for real/complex values, and no fixed-width overflow contract.

## v0.112 — integer bitwise and shift operators

- Added `&`, `|`, `<<` and `>>` binary operators plus unary `~` for integer values.
- Precedence follows the Python model: `|` binds below `&`, which binds below shifts, which bind below `+`/`-`.
- Lowering covers parser, semantic integer-operand checks, QIR, bytecode/VM and native C++ generation with guarded shift helpers.
- Added smoke and native regressions covering mask/or/shift/invert operations, precedence and negative shift rejection in the VM.
- Full suite: 100/100 smoke tests, 70/70 native integration checks, exit code 0.
- Boundaries: integer bitwise operations only; no bitwise-not on real/complex values, no fixed-width integer types or overflow semantics claims.

## v0.111 — elif chains and collection/repeat loop control flow

- Verified `elif` chains through the parser, semantic analysis, QIR lowering and native C++ generation, with fallthrough to `else`.
- Verified `break` and `continue` in collection `for` loops and `repeat` loops, extending the v0.110 while/range coverage.
- Added smoke and native regressions covering `elif` branch selection plus break/continue in collection and repeat loops.
- Full suite: 99/99 smoke tests, 69/69 native integration checks, exit code 0.
- Boundaries: existing branch/loop forms only; no match/switch, labeled break/continue, or generalized control-flow graph changes.

## v0.110 — break/continue loop control flow

- Verified `break` and `continue` in `while` and `for` loops through the parser, semantic loop-depth checks, QIR lowering, bytecode/VM jump patching and native C++ generation.
- Added smoke and native regressions covering continue-skip and break-exit behavior in while and numeric range loops.
- Full suite: 98/98 smoke tests, 68/68 native integration checks, exit code 0.
- Boundaries: loop control flow in existing loop forms only; no labeled break/continue, no pattern matching, no exceptions-as-control-flow model changes.

## v0.109 — ML loss and similarity helpers

- Added `ml.hinge_loss` for margin-based hinge loss with a non-negative clamp.
- Added `ml.cosine_similarity`, `ml.euclidean_distance`, `ml.manhattan_distance` and `ml.normalize_vector` over the existing vector substrate.
- Added scalar smoke coverage and a native vector similarity/distance compile/run regression.
- Full suite: 97/97 smoke tests, 67/67 native integration checks, exit code 0.
- Boundaries: deterministic loss/distance helpers only; no autodiff, tensors, model runtime, embedding store, or complete ML/AI stack.

## v0.108 — processor flags and HDL bus helpers

- Added `processor.carry_flag` and `processor.borrow_flag` for byte-level carry/borrow checks.
- Added `hdl.bus_mask(bits)` for building a low-bit mask of a requested width.
- Added a smoke/native regression that also re-checks the existing NAND/NOR/XNOR, majority, half-adder and logic-gate helpers.
- Full suite: 96/96 smoke tests, 66/66 native integration checks, exit code 0.
- Boundaries: deterministic scalar flag/mask helpers only; no CPU core, ISA emulator, HDL simulator, synthesis flow, or hardware design toolchain.

## v0.107 — GPU dispatch and memory-budget helpers

- Added `gpu.is_active_thread`, `gpu.required_threads`, `gpu.shared_mem_bytes`, `gpu.tile_linear` and `gpu.occupancy_percent`.
- Helpers cover active-lane checks, group/thread budgets, shared-memory byte counts, 2D tile linearization and warp occupancy percentages.
- Added a smoke/native regression covering the scalar dispatch helpers through the bootstrap and native C++ backend.
- Full suite: 95/95 smoke tests, 65/65 native integration checks, exit code 0.
- Boundaries: deterministic indexing/budget math only; no GPU runtime, device memory allocator, kernel launcher, scheduler, or hardware backend.

## v0.106 — quantum measurement and gate helpers

- Added `quantum.prob_from_amplitudes` and `quantum.measurement_probability` for bounded probability/measurement-ratio helpers.
- Added `quantum.bloch_vector`, `quantum.pauli_y`, `quantum.rotation_y` and `quantum.cnot` on the existing real-vector/matrix substrate.
- `quantum.rotation_y` uses C++ `std::cos`/`std::sin` via FFI and normalizes the -0 case for a zero angle.
- Added smoke and native regressions covering amplitude probability, measurement ratio, Hadamard/Bloch output, rotation matrix and CNOT matrix.
- Full suite: 94/94 smoke tests, 64/64 native integration checks, exit code 0.
- Boundaries: deterministic helper slice only; no complex state simulator, multi-qubit runtime, measurement/collapse engine, noise model, or quantum hardware stack.

## v0.105 — ML metrics and optimizer primitives

- Added `ml.accuracy`, `ml.precision`, `ml.recall` and `ml.f1_score` classification metrics with zero-denominator guards.
- Added `ml.gradient_step` for a bounded single-weight SGD update.
- Added `ml.huber_loss` for quadratic/linear Huber loss with an absolute-delta width.
- Added a compile/run regression covering scalar metrics, the optimizer step and both Huber branches.
- Full suite: 93/93 smoke tests, 63/63 native integration checks, exit code 0.
- Boundaries: deterministic scalar helpers only; no tensors, autodiff, training loop, model runtime, or complete ML stack.

## v0.104 — game motion and collision helpers

- Added `game.accelerate`, `game.velocity_after_drag` and `game.speed_after_friction` for bounded motion updates.
- Added `game.point_in_circle`, `game.circle_overlap` and `game.rect_contains` for simple collision predicates.
- Added scalar smoke tests and a native vector motion compile/run regression.
- Full suite: 92/92 smoke tests, 62/62 native integration checks, exit code 0.
- Boundaries: helper-library increment only; not a physics engine, broad-phase collision system, ECS, renderer, or complete game engine.

## v0.103 — VFX color compositing helpers

- Added `vfx.overlay_channel`, `vfx.overlay`, `vfx.screen_channel`, `vfx.screen_blend`, `vfx.alpha_channel` and `vfx.alpha_blend`.
- Helpers operate on clamped scalar channels and three-component color vectors, lowering through the existing QIR/native C++ path.
- Added a scalar smoke regression and a native vector compositing compile/run regression.
- Full suite: 91/91 smoke tests, 61/61 native integration checks, exit code 0.
- Boundaries: helper-library increment only; not a renderer, compositor, GPU pipeline, or complete VFX stack.

## v0.102 — negated membership (`not in`)

- Added `value not in collection_or_text` as a real word operator with membership precedence.
- Extended parser, semantic checks, bytecode/VM lowering, QIR tree/flat paths and native C++ generation.
- Added smoke, semantic and VM-parity regressions plus a native compile/run check.
- Full suite: 90/90 smoke tests, 60/60 native integration checks, exit code 0.
- Boundaries: syntax increment only; no modules, generics, memory model, GPU/AI/game-engine stack, or completion claim.

## v0.101 — compound assignment operators

- Added `+=`, `-=`, `*=`, `/=` and `%=` for named variables and indexed lvalues.
- Extended lexer, parser, semantic checks, bytecode/VM lowering, QIR flat/tree paths, and native C++ generation.
- Added smoke, semantic and VM-parity regressions plus a native compile/run check.
- Full suite: 87/87 smoke tests, 59/59 native integration checks, exit code 0.
- Boundaries: syntax increment only; no modules, generics, memory model, GPU/AI/game-engine stack, or completion claim.

## v0.100 — optional numeric range `step`

- Added `for i in start to end step value:` with inclusive bounds and positive or negative numeric steps.
- Semantic analysis rejects literal zero steps and non-numeric step expressions.
- Bytecode/VM and native C++ paths cache the step once, guard runtime zero steps, and use `step * (end - i) >= 0` for direction-safe inclusive iteration.
- Added smoke, semantic, VM-parity and native regressions; full suite 84/84 smoke, 58/58 native, exit 0.
- Boundaries: new loop-syntax increment only; no modules, generics, memory model, GPU/AI/game-engine stack, or completion claim.

## v0.99 — empty-string fold hardening

- Added QIR optimizer regression coverage for empty-string concatenation folding to an empty STRING literal and downstream len/structure validity.
- Boundaries: test/optimizer-hardening increment only; no new syntax, opcode, runtime service, or completion claim.

## v0.98 — empty literal array folding

- QIR optimizer folds `len([])` to `0` and `literal in []` to `false` (bounded/safe literal forms).
- Names, calls, and runtime-dependent expressions remain untouched.
- Extended `tests/qir_tests.qm` with empty-array folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.97 — literal string length folding

- QIR optimizer folds `len()` on literal STRING nodes into a NUMBER node.
- Names, calls, and runtime-dependent expressions remain untouched.
- Extended `tests/qir_tests.qm` with literal string length folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.96 — bounded literal array length folding

- QIR optimizer folds `len()` on literal arrays of 1-16 scalar literals into a NUMBER node.
- Arrays with names, calls, nested collections, or more than 16 elements remain untouched.
- Extended `tests/qir_tests.qm` with literal length folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.95 — literal text ordering folding

- QIR optimizer folds literal text `<`, `>`, `<=`, and `>=` using lexicographic comparison.
- Names, calls, mixed types, and runtime-dependent comparisons remain untouched.
- Extended `tests/qir_tests.qm` with text-ordering folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no locale-aware collation or new runtime behavior.

## v0.94 — literal boolean xor folding

- QIR optimizer folds literal `BOOLEAN xor BOOLEAN` expressions into BOOLEAN nodes.
- Names, calls, non-boolean operands, and runtime-dependent expressions remain untouched.
- Extended `tests/qir_tests.qm` with xor folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.93 — literal membership folding

- QIR optimizer folds literal text substring membership and scalar membership in literal arrays.
- Arrays larger than 16 elements, non-literal operands, names, calls, and mixed literal kinds remain untouched.
- Extended `tests/qir_tests.qm` with membership folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.92 — boolean xor operator

- Added `xor` word operator for booleans, binding between `or` and `and`.
- Added bytecode `XOR_BOOL` opcode with VM execution and QIR tree/flat lowering.
- Native C++ emits `!=` for boolean operands and infers `bool`.
- Added embedded VM-parity and native regressions; full suite 81/81 smoke, 57/57 native, exit 0.
- Boundaries: boolean operands only; no numeric bitwise xor.

## v0.91 — literal boolean equality folding

- QIR optimizer folds literal boolean `==` and `!=` into BOOLEAN nodes.
- Names, calls, mixed types, and runtime-dependent comparisons remain untouched.
- Extended `tests/qir_tests.qm` with boolean equality/inequality folding checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.90 — literal string equality folding

- QIR optimizer folds literal string `==` and `!=` into BOOLEAN nodes.
- Names, calls, mixed types, and runtime-dependent comparisons remain untouched.
- Extended `tests/qir_tests.qm` with equality/inequality folding checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.89 — membership operator

- Added `in` as a comparison-level word operator for text substring and array/vector/matrix element membership.
- Added bytecode `CONTAINS` opcode with VM execution, verifier support, and QIR tree/flat lowering.
- Native C++ emits `qm_text_contains` / `qm_collection_contains` helpers and infers `bool`.
- Added smoke, semantic, VM-parity, and native regressions; full suite 80/80 smoke, 56/56 native, exit 0.
- Boundaries: no set/map membership, no pattern matching, no custom `contains` protocol.

## v0.88 — bounded integer exponent folding

- QIR optimizer folds integer `^` literals when base <= 1000 and exponent <= 16.
- Larger exponents, negative bases, names, and calls remain untouched.
- Extended `tests/qir_tests.qm` with a `2 ^ 10 -> 1024` folding check.
- Boundaries: bounded compile-time arithmetic only; no runtime change or performance guarantee.

## v0.87 — literal string concatenation folding

- QIR optimizer now folds `STRING + STRING` literal expressions into a single `STRING` node.
- Names, calls, mixed-type expressions, and runtime-dependent concatenation remain untouched.
- Extended `tests/qir_tests.qm` with a joined-literal and tree-validity check.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.86 — boolean and/or literal folding

- QIR optimizer now folds literal boolean `and` and `or` expressions into a single `BOOLEAN` node.
- Runtime-dependent operands remain untouched; no bytecode or native semantics change.
- Extended `tests/qir_tests.qm` with folded boolean operator and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.85 — logical and/or operators

- Added word operators `and` and `or` with `or` binding loosest, then `and`, then comparisons.
- Semantic analysis requires boolean operands; bytecode/VM use new `AND` and `OR` opcodes.
- Native C++ emits `&&` and `||`; QIR tree and flat selectors lower both operators.
- Added smoke, semantic, VM-parity, and native regressions; full suite 77/77 smoke, 55/55 native, exit 0.
- Boundaries: boolean operands only; no short-circuit guarantee, no `&&`/`||` source syntax.

## v0.84 — compile-time boolean negation folding

- QIR optimizer now folds unary `not` applied to a boolean literal into the opposite `BOOLEAN` node.
- Runtime-dependent unary expressions remain untouched.
- Extended `tests/qir_tests.qm` with a folded boolean-literal and tree-validity check.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.83 — compile-time unary negation folding

- QIR optimizer now folds unary `-` applied to an integer literal into a signed `NUMBER` node.
- Runtime-dependent unary expressions remain untouched.
- Extended `tests/qir_tests.qm` with a folded negative-literal and tree-validity check.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.82 — compile-time comparison folding

- QIR optimizer now folds literal integer `==`, `!=`, `<`, `>`, `<=`, and `>=` into `BOOLEAN` nodes.
- Runtime-dependent, division, call, and name-based expressions remain untouched.
- Extended `tests/qir_tests.qm` with true/false folding and tree-validity checks.
- Boundaries: compile-time constant folding only; no new syntax, opcode, or runtime service.

## v0.81 — native range-bound hoisting

- Native C++ now evaluates a range-loop end expression once into a `const long long` local before entering the loop.
- Matches the bytecode VM cached-bound behavior and avoids repeated evaluation in the loop condition.
- Updated the native harness assertion; no new opcode or language syntax.
- Boundaries: optimization only; no claim of universal performance superiority.

## v0.80 — numeric range loops

- Added `for i in a to b` numeric range loops with inclusive integer iteration.
- Lowered to existing bytecode opcodes (`STORE`, `LOAD_NAME`, `LE`, `JUMP_IF_FALSE`, `ADD`, `JUMP`); no new opcodes.
- Native C++ emits an inclusive `for (long long i = a; i <= (b); ++i)` loop; `break` and `continue` patch correctly.
- Added smoke, VM-parity, semantic-validation, and native regressions; full suite 74/74 smoke, 54/54 native, exit 0.
- Boundaries: integer ranges only; no step form, no reversed-range normalization, no new runtime type.

## v0.79 — elif chains

- Added `elif` keyword and parser support; chains lower to nested `IF` nodes.
- No new opcodes; semantic, QIR, bytecode, and native backends reuse existing three-child `IF` handling.
- Added smoke, VM-parity, and native regressions; full suite 71/71 smoke, 53/53 native, exit 0.
- Boundaries: syntactic sugar only; native emits nested `else { if ... }` rather than literal `else if`.

## v0.78 — native re-assignment / mutable state

- `set x = x + 1` now lowers to assignment when `x` already exists; native C++ emits `x = ...;` instead of `auto x = ...;`.
- Enables mutable counters/accumulators across `while`, `for`, and `repeat` with `break`/`continue`.
- Updated native and semantic regressions; full suite 69/69 smoke, 52/52 native, exit 0.
- Boundaries: nearest existing binding is assigned; `set`-based shadowing no longer available; no explicit shadowing syntax.

## v0.77 — break and continue

- Added `break`/`continue` keywords with loop-context semantic validation.
- Bytecode lowering patches jumps to loop start/exit in AST generator, QIR tree selector, and flat QIR selector; native C++ emits `break;`/`continue;`.
- Added smoke, VM parity, semantic, and native regressions; full suite 69/69 smoke, 52/52 native, exit 0.
- Boundaries: innermost loop only; no labeled break/continue; native re-assignment limitation unchanged.

## v0.76 — assert statement

- Added `assert condition` across lexer, parser, semantic analysis, bytecode/QIR lowering, and native C++ codegen.
- Failed assertions throw catchable `Assertion failed` text exceptions (native: `std::runtime_error`).
- Added `tests/assert_statement.qm` plus smoke/native harness checks; full suite 66/66 smoke, 51/51 native, exit 0.
- Bounded subset: fixed assertion message; no typed assertion objects, optional messages, or full exception hierarchy.

## v0.75 — native nested array literals and matrix from array variable

- Native C++ codegen now supports nested integer array literals and non-literal `matrix(arr)` from array variables (via `qm_to_matrix`).
- Updated native regression; full suite 65/65 smoke, 50/50 native, exit 0.

## v0.74 — VM vector/matrix print formatting parity

- VM `PRINT` now formats vector/matrix values as readable numeric containers, improving VM/native parity.
- Full suite 65/65 smoke, 50/50 native, exit 0.

## v0.73 — native vector constructor from array variable

- Added native C++ support for `vector(arr)` from non-literal array variables via `qm_to_vector`/`qm_to_matrix` helpers.
- Added `tests/native_vector_matrix_from_array.qm` and native integration check; full suite 65/65 smoke, 50/50 native, exit 0.

## v0.72 — VM dense numeric constructor parity extension

- Added VM/bytecode support for `vector(arrayVar)` and `matrix(arrayVar)` via `VEC_FROM_ARRAY`/`MAT_FROM_ARRAY` opcodes in bytecode, VM, codegen, IR selectors, and EVIR.
- Extended `tests/vm_vector_matrix_parity.qm`; full suite 65/65 smoke, 49/49 native, exit 0.

## v0.71 — VM dense numeric parity first slice

- Added VM dense numeric parity first slice: `BUILD_VECTOR`/`BUILD_MATRIX` bytecode, VM vector/matrix runtime wrappers, literal lowering in codegen/IR/EVIR, and runtime support for `len`, indexing/nested assignment, iteration, supported arithmetic, and `EQ/NE`.
- Added `tests/vm_vector_matrix_parity.qm`; full suite 65/65 smoke, 49/49 native, exit 0.

## v0.70 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (clamp_real, is_between, count_below, energy_joules, ASCII octdigit, clear_bit,
  duty_cycle, can_afford).
- Added `tests/domain_v070_scalar.qm` and `tests/domain_v070.qm` (smoke + native); full suite 64/64 smoke, 49/49 native, exit 0.

## v0.69 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (negate, abs_number, count-above, power-kw, ASCII hex digit, set-bit,
  voltage-divider-ratio, has-mana).
- Added `tests/domain_v069_scalar.qm` and `tests/domain_v069.qm` (smoke + native); full suite 63/63 smoke, 49/49 native, exit 0.

## v0.68 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (saturate01, abs_int, has-zero, power watts, ASCII separator, toggle bit,
  rpm-from-hz, cooldown-ready).
- Added `tests/domain_v068_scalar.qm` and `tests/domain_v068.qm` (smoke + native); full suite 62/62 smoke, 47/47 native, exit 0.

## v0.67 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (inverse01, clamp_int, any-positive, resistance parallel, ASCII visible, is-low,
  adc-to-percent, mana-after-cast).
- Added `tests/domain_v067_scalar.qm` and `tests/domain_v067.qm` (smoke + native); full suite 61/61 smoke, 46/46 native, exit 0.

## v0.66 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (product3, is-nonzero, all-negative, current divider, ASCII blank, is-high,
  duty-from-percent, shield-after-hit).
- Added `tests/domain_v066_scalar.qm` and `tests/domain_v066.qm` (smoke + native);
  full suite 60/60 smoke, 45/45 native, exit 0.

## v0.65 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (sum3, signum, any-negative, voltage divider, ASCII graphic, zero bus,
  percent-from-duty, heal-clamped).
- Added `tests/domain_v065_scalar.qm` and `tests/domain_v065.qm` (smoke + native);
  full suite 59/59 smoke, 44/44 native, exit 0.

## v0.64 — additional math/collections/nano/game helpers

- Expanded `math`, `collections`, `nano`, and `game` stdlibs with additional deterministic helpers
  (fraction, count-zero, inductive energy, damage-after-armor) and verified existing helpers in regression.
- Added `tests/domain_v064_scalar.qm` and `tests/domain_v064.qm` (smoke + native);
  full suite 58/58 smoke, 43/43 native, exit 0.

## v0.63 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (delta/average3, positive/negative checks, count-negative,
  capacitive energy, ASCII whitespace, invert bus, ADC from voltage, xp-to-next).
- Added `tests/domain_v063_scalar.qm` and `tests/domain_v063.qm` (smoke + native);
  full suite 57/57 smoke, 42/42 native, exit 0.

## v0.62 — additional math/sys/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (average2/clamp01, number in-range, ohmic power IR,
  ASCII punctuation, clamp logic, watchdog reload, level-up check).
- Added `tests/domain_v062_scalar.qm` and `tests/domain_v062.qm` (smoke + native);
  full suite 56/56 smoke, 41/41 native, exit 0.

## v0.61 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (hypot_sq/copy_sign, wrap index, all-positive/none-zero, ohmic power,
  ASCII lower conversion, decrement mod, PWM period ticks, XP progress).
- Added `tests/domain_v061_scalar.qm` and `tests/domain_v061.qm` (smoke + native);
  full suite 55/55 smoke, 40/40 native, exit 0.

## v0.60 — additional math/sys/collections/nano/security/HDL/embedded/VFX helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `vfx` stdlibs with
  additional deterministic helpers (smoothstep01/step01, saturating sub, clamp value, pressure/acceleration,
  ASCII alnum, increment mod, timer prescaler, mix clamped).
- Added `tests/domain_v060_scalar.qm` and `tests/domain_v060.qm` (smoke + native);
  full suite 54/54 smoke, 39/39 native, exit 0.

## v0.59 — additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlibs with
  additional deterministic helpers (deadzone/lerp unclamped, min/max number, count nonzero/positive,
  work/power, ASCII control/upper-case, compare-ne, ADC voltage, critical-hit check).
- Added `tests/domain_v059_scalar.qm` and `tests/domain_v059.qm` (smoke + native);
  full suite 53/53 smoke, 38/38 native, exit 0.

## v0.58 — additional math/sys/collections/game/nano/security/HDL/VFX helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, `hdl`, and `vfx` stdlibs with
  additional deterministic helpers (fma/inv lerp clamped, clamp number, sum/mean abs, reset cooldown,
  resistance/voltage divider, ASCII hex, half subtract, invert01).
- Added `tests/domain_v058_scalar.qm` and `tests/domain_v058.qm` (smoke + native);
  full suite 52/52 smoke, 37/37 native, exit 0.

## v0.57 — additional math/sys/collections/game/nano/security/HDL helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, and `hdl` stdlibs with
  additional deterministic helpers (square diff/wrap01, GB conversion, all-equal/any-zero,
  health clamp, momentum/potential energy, ASCII lower/space checks, LTE/GTE compares).
- Added `tests/domain_v057_scalar.qm` and `tests/domain_v057.qm` (smoke + native);
  full suite 51/51 smoke, 36/36 native, exit 0.

## v0.56 — additional math/sys/collections/game/nano/security/HDL helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, and `hdl` stdlibs with
  additional deterministic helpers (clamped lerp/magnitude, byte conversions, min/max index,
  heal/direction, force/kinetic energy, ASCII class checks, numeric comparisons).
- Added `tests/domain_v056_scalar.qm` and `tests/domain_v056.qm` (smoke + native);
  full suite 50/50 smoke, 35/35 native, exit 0.

## v0.55 — additional math/sys/collections/VFX/game/nano/security helpers

- Expanded `math`, `sys`, `collections`, `vfx`, `game`, `nano`, and `security` stdlibs with
  additional deterministic helpers (distance/near-zero, byte units/even-odd, vector queries,
  scalar remap/progress, charge/conductance, printable ASCII check).
- Added `tests/domain_v055_scalar.qm` and `tests/domain_v055.qm` (smoke + native);
  full suite 49/49 smoke, 34/34 native, exit 0.

## v0.54 — additional math/embedded/game/nano/HDL/security helpers

- Expanded `math`, `embedded`, `game`, `nano`, `hdl`, and `security` stdlibs with additional
  deterministic helpers (scalar math, mapping/saturation, XP/level, wave/resistivity, logic/compare,
  byte-range and checksum helpers).
- Added `tests/domain_v054_scalar.qm` and `tests/domain_v054.qm` (smoke + native);
  full suite 48/48 smoke, 33/33 native, exit 0.

## v0.53 — additional ML/HDL/nano/GPU/game/security helpers

- Expanded `ml`, `hdl`, `nano`, `gpu`, `game`, and `security` stdlibs with additional
  deterministic helpers (vector error/norm helpers, logic gates, energy/time/frequency helpers,
  GPU indexing helpers, game state clamps, byte/mask helpers).
- Added `tests/domain_v053_scalar.qm` and `tests/domain_v053.qm` (smoke + native);
  full suite 47/47 smoke, 32/32 native, exit 0.

## v0.52 — additional math/sys/VFX/game/embedded/collections helpers

- Expanded `math`, `sys`, `vfx`, `game`, `embedded`, and `collections` stdlibs with additional
  deterministic helpers (angle conversion/approx eq, byte units, color/brightness/mix, distance/dead,
  GPIO/duty helpers, count/search helpers).
- Added `tests/domain_v052_scalar.qm` and `tests/domain_v052.qm` (smoke + native);
  full suite 46/46 smoke, 31/31 native, exit 0.

## v0.51 — additional VFX/game/nano/embedded/security helpers

- Expanded `vfx`, `game`, `nano`, `embedded`, and `security` stdlibs with additional
  deterministic helpers (color/lerp utilities, scalar movement/liveness, V/I/power, ADC/GPIO,
  nibble/byte helpers).
- Added `tests/domain_v051_scalar.qm` and `tests/domain_v051.qm` (smoke + native);
  full suite 45/45 smoke, 30/30 native, exit 0.

## v0.50 — additional systems/math/ML/HDL/collections helpers

- Expanded `sys`, `math`, `ml`, `hdl`, and `collections` stdlibs with additional
  deterministic helpers (alignment/indexing math, interpolation/step helpers, clip/abs-error,
  NAND/NOR/XNOR, product/index lookup).
- Added `tests/domain_v050_scalar.qm` and `tests/domain_v050.qm` (smoke + native);
  full suite 44/44 smoke, 29/29 native, exit 0.

## v0.49 — broader cross-domain helper primitives

- Expanded `math`, `ml`, `hdl`, `game`, `vfx`, `security`, `collections`, and `quantum`
  stdlibs with additional deterministic helper primitives on the existing substrate.
- Added `tests/domain_v049_scalar.qm` and `tests/domain_v049.qm` (smoke + native);
  full suite 43/43 smoke, 28/28 native, exit 0.

## v0.48 — additional domain helper primitives

- Expanded `stdlib/gpu.qm`, `processor.qm`, `embedded.qm`, and `nano.qm` with additional
  deterministic helpers (GPU group/stride helpers, processor alignment/sign-extend/branch/overflow
  helpers, embedded ring/register/timer helpers, and nano resistance/RC/density helpers).
- Added `tests/domain_v048_scalar.qm` and `tests/domain_v048.qm` (smoke + native);
  full suite 42/42 smoke, 27/27 native, exit 0.

## v0.47 — GPU, processor, and embedded helper libraries

- Added `stdlib/gpu.qm`, `stdlib/processor.qm`, and `stdlib/embedded.qm` with initial
  deterministic helper primitives for GPU indexing/tiling math, processor field/flag/ALU
  helpers, and embedded register/ring/peripheral abstractions.
- Added `tests/domain_v047_scalar.qm` and `tests/domain_v047.qm` (smoke + native);
  full suite 41/41 smoke, 26/26 native, exit 0.

## v0.46 — expanded domain helper libraries

- Expanded `stdlib/quantum.qm`, `ml.qm`, `hdl.qm`, `vfx.qm`, `game.qm`, `sys.qm`,
  `security.qm`, `nano.qm`, and `collections.qm` with additional deterministic helper
  functions for quantum state/gate primitives, ML/vector math, bit/logic/embedded helpers,
  VFX/game utilities, security buffer utilities, and IC/nano scalar formulas.
- Added `tests/field_libraries_expanded_scalar.qm` and `tests/field_libraries_expanded.qm`
  (smoke + native); full suite 40/40 smoke, 25/25 native, exit 0.

## v0.45 — VM exception parity

- Added bytecode/VM exception execution: `SETUP_TRY`, `POP_TRY`, `THROW` opcodes, handler
  stack with cross-function unwind, and catch binding in the bytecode VM.
- Updated bytecode verifier/CFG and QIR/AST bytecode generators to lower `try`/`catch`/`throw`.
- Added `tests/vm_exceptions.qm` regression; full suite 39/39 smoke, 24/24 native, exit 0.

## v0.44 — VM buffer parity

- Added byte buffer support to the bytecode VM: `BUILD_BUFFER`, `BUFFER_APPEND`,
  `BUFFER_SLICE`, `BUFFER_XOR`, `BUFFER_EQUAL` opcodes, tagged VM buffer values, checked
  indexing/assignment/iteration/len, and bytecode verifier/EVIR stack-effect support.
- Updated QIR bytecode selectors and AST-based generators to lower buffer builtins to VM
  opcodes.
- Added `tests/vm_buffer.qm` smoke regression; full suite 38/38 smoke, 24/24 native, exit 0.

## v0.43 — native exception handling

- Added `try`/`catch`/`throw` syntax with text-only throw values, semantic diagnostics,
  QIR preservation and native C++ `std::runtime_error` lowering.
- Added semantic and native regressions; full suite 37/37 smoke, 24/24 native, exit 0.

## v0.42 — import graph diagnostics

- Rejected cyclic and self imports in the temporary orchestration layer with a clear chain
  diagnostic; duplicate imports remain suppressed.
- Added import-cycle fixtures and a harness rejection check; full suite 36/36 smoke,
  23/23 native, exit 0.

## v0.41 — collection helpers

- Expanded `stdlib/collections.qm` with `count`, `sum`, `max`, `min`, `row_sum` and `trace`
  over dense numeric containers, authored in Quantamania source.
- Added semantic and native regressions; full suite 36/36 smoke, 23/23 native.

## v0.40 — initial field libraries

- Added `.qm` source libraries for `security`, `sys`, `ml`, `hdl` and `nano`, loaded in
  dependency order and lowered through the verified QIR/C++ path.
- Added scalar frontend and native field-library regressions; full suite 35/35 smoke,
  22/22 native.

## v0.39 — dense numeric indexing

- Added checked native indexing for vectors and matrices, including nested matrix
  `grid[row][column]` reads and writes and typed native loop variables.
- Added semantic and native regressions; full suite 34/34 smoke, 21/21 native.

## v0.38 — vector and matrix iteration

- Extended semantic `for ... in` support from arrays, text and buffers to vectors and matrices,
  with loop variables typed as `real` and `vector` respectively.
- Added semantic and native regressions; full suite 33/33 smoke, 20/20 native.

## v0.37 — interfaces and virtual dispatch

- Added `interface`, method-signature declarations, `class ... implements ...`, typed
  `set name: Interface = new Concrete(...)`, semantic implementation checks and C++ abstract
  base structs with virtual dispatch.
- Added semantic and native interface regressions; full suite 32/32 smoke, 19/19 native.

## v0.36 — buffer operations and iteration

- Added typed `buffer_append`, `buffer_slice`, `buffer_xor` and `buffer_equal` built-ins with
  checked native C++ helpers.
- Added native `for ... in buffer` support and QIR result-type tags for buffer operations.
- Added semantic and native buffer-operation regressions; full suite 31/31 smoke, 18/18 native.

## v0.35 — safe byte buffers

- Added `buffer([...])` with static byte-range checks and native bounds/byte-range checked
  C++ lowering through `qm_make_buffer` and `qm_buffer_set`.
- Added semantic and native buffer regressions; full suite 30/30 smoke, 17/17 native.

## v0.34 — textual source imports

- Added `import "path/to/file.qm"` parsing, semantic handling and bootstrap path resolution.
- Added semantic and native import regressions; full suite 29/29 smoke, 16/16 native.

## v0.33 — VFX and game helper libraries

- Added `vector * real`, `real * vector` and `vector / real` through `qm_vector_scale`.
- Added `stdlib/vfx.qm` and `stdlib/game.qm` with deterministic math helpers.
- Added dependency-ordered standard library loading.
- Added semantic and native VFX/game regressions; full suite 28/28 smoke, 15/15 native.

## v0.32 — initial quantum DSL

- Added `stdlib/quantum.qm` with `amplitude`, `conj`, `prob`, `apply_u`, `p0` and `p1`.
- Added semantic and native quantum regressions; full suite 27/27 smoke, 14/14 native.

## v0.31 — typed C++ FFI

- Added `ffi name(args) -> type external "qualified.cpp.symbol"` declarations with
  explicit parameter/return types and qualified identifier validation.
- Added semantic and native FFI regressions; full suite 26/26 smoke, 13/13 native.

## v0.30 — first domain library

- Added `stdlib/math.qm` with `abs`, `square`, `clamp`, `lerp`, `dot`, `norm`, `vec_add`,
  `mat_mul` and `mat_vec`.
- Added stdlib loading and generated `qm_len` support for vector/matrix `len()`.
- Full suite 25/25 smoke, 12/12 native.

## v0.29 — namespace DSL substrate

- Added `namespace name:` blocks, qualified calls, semantic checks and C++ namespace
  lowering. Full suite 24/24 smoke, 11/11 native.

## v0.28 — vector and matrix numerics

- Added `vector(...)` and `matrix(...)` with typed C++ arithmetic helpers and formatting.
  Full suite 23/23 smoke, 10/10 native.

## v0.27 — complex scalars

- Added `complex(...)` lowering to `std::complex<double>` with numeric semantics.
  Full suite 22/22 smoke, 9/9 native.

## v0.26 — native OOP

- Added classes, inheritance, fields, constructors, methods, `this`, `new` and `super`
  lowering to C++ structs. Full suite 21/21 smoke, 8/8 native.

## v0.25 — raw C++ interop

- Added `cpp include`, `cpp code` and `cpp expr` through QIR. Full suite 20/20 smoke,
  7/7 native.

## v0.24 — real scalars

- Added `real` → C++ `double` with widening rules and typed diagnostics. Full suite
  20/20 smoke, 6/6 native.

## v0.22 — explicit types

- Added explicit parameter/return annotations and native type-correct signatures. Full
  suite 19/19 smoke, 5/5 native.

Earlier QIR, bytecode, CFG, dominance, SSA-placement and EVIR increments are documented in
`docs/STATUS.md`.

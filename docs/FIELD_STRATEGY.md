# Quantamania field strategy — one core, nine domains

## Principle

Quantamania will not try to be nine different language cores. No single core can be
simultaneously optimized for OS kernels, quantum simulation, VFX and processor design.
Instead the language provides a **strong shared substrate** and hosts each domain as a
library or embedded DSL on top of it:

```
        domain DSLs / stdlib
   security  game  vfx  ml  quantum  nano  hdl  sys
                       |
            shared language substrate
   numeric types | deterministic memory | C++ interop | OOP | QIR | native C++
                       |
                  native C++ toolchain
```

This is the same pattern that lets one language serve many fields, except the substrate
here compiles to C++ instead of running in a VM.

## The substrate the nine fields actually need

1. **Distinct numeric types** — integer vs floating vs complex, with no silent truncation.
   Without this, maths, ML, VFX, quantum and nanotech are impossible.
2. **C++ interop** — the ability to call existing C/C++ libraries. This is how the
   language inherits "all of C++'s capability" without reimplementing it. Raw
   `cpp include/code/expr` shipped in v0.25; typed qualified-symbol wrappers shipped in
   v0.31. Full ABI/overload/template binding remains planned.
3. **Real OOP lowering** — classes, fields, constructors and method calls must survive
   into the C++ backend, not just the Python bootstrap. Value-style OOP shipped in
   v0.26; a narrow single-interface virtual-dispatch path shipped in v0.37. Ownership,
   multiple interfaces and interface inheritance remain planned.
4. **Deterministic memory** — explicit ownership/borrowing and an opt-in `unsafe` layer.
5. **QIR as the stable boundary** — every feature lowers to QIR, then to C++, then to a
   native binary. No feature is allowed to "work" only in an interpreter path.

## Field map

| Field | What it genuinely needs | Vehicle in Quantamania | Status |
|---|---|---|---|
| Mathematics | real, complex, vector, matrix, high precision | core numeric types + `math` stdlib | `real` v0.24; `complex` v0.27; vector/matrix v0.28; initial `math` stdlib v0.30 shipped |
| AI / ML | tensors, autodiff, BLAS/CUDA | `tensor` type + C++ FFI + `ml` DSL | planned |
| Quantum tech | complex amplitudes, linear algebra, sampling | `quantum` DSL on numeric core | initial helpers v0.32 shipped; simulator/sampling/hardware not claimed |
| VFX | vectors, matrices, noise, GPU kernels | `vfx` DSL + compute kernels | math/color/noise helpers v0.33 shipped; GPU kernels not claimed |
| Game engine | ECS, real-time loop, SIMD math | `game` DSL + native math | math/state helpers v0.33 shipped; ECS/SIMD not claimed |
| Cybersecurity | deterministic memory, bounds checks, C crypto libs | `security` stdlib + safe C++ interop + auditable core | planned |
| OS development | no GC, raw memory, volatile, C ABI | `sys` layer + explicit `unsafe` | planned |
| Processor | RTL/HDL simulation, bit-accurate models | embedded `hdl` DSL emitting C++ simulation | planned — **not a core-language feature** |
| Nanotech | molecular simulation kernels, precision math | `nano` DSL + numeric core | planned |

Processor and nanotech are the clearest examples of why the distinction matters: a
general-purpose language does not become "advanced at processors" by adding syntax — it
needs an HDL, and that HDL should be a DSL hosted inside Quantamania, lowering to C++
simulation models. Claiming otherwise would be dishonest.

## Staged roadmap

| Version | Milestone | Gate |
|---|---|---|
| v0.22 | explicit return types + native type correctness | shipped, verified |
| v0.24 | `real` scalars → C++ `double` | this increment |
| v0.25 | C++ interop (`cpp include/code/expr`) | shipped — raw embed, not yet typed FFI |
| v0.26 | class fields, constructors, inheritance, methods, `super` in C++ | shipped — value-style OOP, no virtual dispatch |
| v0.27 | native `complex` scalars | shipped — enables complex arithmetic foundation |
| v0.28 | vector/matrix native types | shipped — dense `double` linear algebra foundation |
| v0.29 | namespace-based embedded DSL substrate | shipped — typed qualified functions through QIR into C++ namespaces |
| v0.30 | first domain library: `math` | shipped — nine typed functions through QIR into C++ namespace |
| v0.31 | typed C++ FFI symbol bindings | shipped — declared signatures bind qualified C++ symbols through QIR |
| v0.32 | initial `quantum` DSL helpers | shipped — complex amplitudes and two-component state helpers |
| v0.33 | `vfx`/`game` math helpers | shipped — color/noise/motion/state helpers, no GPU or ECS claim |
| v0.34 | textual source imports | shipped — local source composition, no linker or visibility |
| v0.35 | safe byte-buffer memory substrate | shipped — bounds/byte-range checked native buffer, no VM parity |
| v0.36 | buffer operations and iteration | shipped — append/slice/xor/equal plus native `for`, no VM parity |
| v0.37 | interfaces and virtual dispatch | shipped — one interface per class, typed interface values, C++14 virtual base |
| v0.38 | vector and matrix iteration | shipped — native range loops over dense numeric containers |
| v0.39 | dense numeric indexing | shipped — checked vector/matrix element access, native-only |
| v0.40 | initial field libraries | shipped — `security`, `sys`, `ml`, `hdl`, `nano` helpers, not complete stacks |
| v0.41 | collection helpers | shipped — dense vector/matrix helpers in `.qm` source |
| v0.42 | import graph diagnostics | shipped — cycle/self-import rejection in orchestration |
| v0.43 | native exception handling | shipped — `try`/`catch`/`throw` in native backend, VM not claimed |
| v0.44 | VM buffer parity | shipped — buffer opcodes, iteration and builtins in bytecode VM |
| v0.45 | VM exception parity | shipped — `try`/`catch`/`throw` execution in bytecode VM with cross-call unwind |
| v0.46 | expanded domain helpers | shipped — additional tested stdlib primitives across quantum/ML/HDL/VFX/game/sys/security/nano/collections |
| v0.47 | GPU/processor/embedded helpers | shipped — initial tested stdlib primitives for GPU indexing/tiling, processor/ISA field-flag helpers, and embedded register/peripheral abstractions |
| v0.48 | additional domain helper primitives | shipped — further tested GPU/processor/embedded/nano helpers on the existing substrate |
| v0.49 | broader cross-domain helpers | shipped — further tested math/ML/HDL/game/VFX/security/collections/quantum helpers on the existing substrate |
| v0.50 | additional systems/math/ML/HDL/collections helpers | shipped — further tested helper primitives on the existing substrate |
| v0.51 | additional VFX/game/nano/embedded/security helpers | shipped — further tested helper primitives on the existing substrate |
| v0.52 | additional math/sys/VFX/game/embedded/collections helpers | shipped — further tested helper primitives on the existing substrate |
| v0.53 | additional ML/HDL/nano/GPU/game/security helpers | shipped — further tested helper primitives on the existing substrate |
| v0.54 | additional math/embedded/game/nano/HDL/security helpers | shipped — further tested helper primitives on the existing substrate |
| v0.55 | additional math/sys/collections/VFX/game/nano/security helpers | shipped — further tested helper primitives on the existing substrate |
| v0.56 | additional math/sys/collections/game/nano/security/HDL helpers | shipped — further tested helper primitives on the existing substrate |
| v0.57 | additional math/sys/collections/game/nano/security/HDL helpers | shipped — further tested helper primitives on the existing substrate |
| v0.58 | additional math/sys/collections/game/nano/security/HDL/VFX helpers | shipped — further tested helper primitives on the existing substrate |
| v0.59 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.60 | additional math/sys/collections/nano/security/HDL/embedded/VFX helpers | shipped — further tested helper primitives on the existing substrate |
| v0.61 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.62 | additional math/sys/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.63 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.64 | additional math/collections/nano/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.65 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.66 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.67 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.68 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.69 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.70 | additional math/sys/collections/nano/security/HDL/embedded/game helpers | shipped — further tested helper primitives on the existing substrate |
| v0.71 | VM dense numeric parity first slice | shipped — vector/matrix literals, len, indexing, iteration, basic arithmetic/EQ/NE on bytecode VM with diagnostics; not full VM parity |
| v0.72 | VM dense numeric constructor parity extension | shipped — non-literal array args for vector()/matrix() in bytecode/VM path; native literal boundary remains |
| v0.73 | native vector constructor from array variable | shipped — vector(arr) supported in native C++ backend; matrix non-literal bounded by native array typing |
| v0.74 | VM vector/matrix print formatting parity | shipped — VM PRINT formats vector/matrix containers; formatting parity improvement only |
| v0.75 | native nested array literals and matrix from array variable | shipped — native nested int array literals and matrix(arr) variable support; bounded by native typing |
| v0.76 | assert statement | shipped — catchable fixed-message text assertion across VM/native; bounded by exception subset |
| v0.77 | break/continue loop control | shipped — innermost-loop jump control in VM/native; no labeled variants |
| v0.78 | native re-assignment / mutable state | shipped — set-to-assign lowering enables mutable counters/accumulators; shadowing removed |
| v0.79 | elif chains | shipped — parsed as nested IF across VM/native; syntactic sugar only |
| v0.80 | numeric range loops | shipped — inclusive integer `for i in a to b` across VM/native; no step form |
| v0.81 | native range-bound hoisting | shipped — end expression cached in C++ local; optimization only |
| v0.82 | compile-time comparison folding | shipped — literal integer comparisons folded to BOOLEAN in QIR; optimization only |
| v0.83 | compile-time unary negation folding | shipped — unary minus on integer literals folded to signed NUMBER in QIR |
| v0.84 | compile-time boolean negation folding | shipped — unary not on boolean literals folded to opposite BOOLEAN in QIR |
| v0.85 | logical and/or operators | shipped — boolean word operators lowered through QIR, bytecode/VM, and native C++ |
| v0.86 | boolean and/or literal folding | shipped — literal boolean logical expressions folded to one BOOLEAN in QIR |
| v0.87 | literal string concatenation folding | shipped — STRING + STRING literals folded to one STRING in QIR |
| v0.88 | bounded integer exponent folding | shipped — safe integer power literals folded to NUMBER in QIR |
| v0.89 | membership operator | shipped — text substring and array/vector/matrix element membership via CONTAINS |
| v0.90 | literal string equality folding | shipped — STRING == / != literals folded to BOOLEAN in QIR |
| v0.91 | literal boolean equality folding | shipped — BOOLEAN == / != literals folded to BOOLEAN in QIR |
| v0.92 | boolean xor operator | shipped — boolean xor word operator through QIR, bytecode/VM, and native C++ |
| v0.93 | literal membership folding | shipped — literal text and bounded array membership folded to BOOLEAN in QIR |
| v0.94 | literal boolean xor folding | shipped — BOOLEAN xor BOOLEAN literals folded to BOOLEAN in QIR |
| v0.95 | literal text ordering folding | shipped — STRING relational literals folded to BOOLEAN in QIR |
| v0.96 | bounded literal array length folding | shipped — len() on bounded scalar literal arrays folded to NUMBER in QIR |
| v0.97 | literal string length folding | shipped — len() on literal strings folded to NUMBER in QIR |
| v0.98 | empty literal array folding | shipped — len([]) and literal in [] folded in QIR |
| v0.99 | empty-string fold hardening | shipped — qir regression hardening for empty-string literal fold path |
| v0.100 | optional numeric range step | shipped — inclusive positive/negative step loops through QIR, bytecode/VM and native C++ |
| v0.101 | compound assignment operators | shipped — +=/-=/*=//=/%= through QIR, bytecode/VM and native C++ |
| v0.102 | negated membership | shipped — `not in` through parser, semantic checks, QIR, bytecode/VM and native C++ |
| v0.103 | VFX color compositing helpers | shipped — overlay/screen/alpha blend helpers over bounded scalar and vector color values |
| v0.104 | game motion and collision helpers | shipped — acceleration/drag/friction updates and simple circle/rect predicates |
| v0.105 | ML metrics and optimizer primitives | shipped — accuracy/precision/recall/F1, gradient step and Huber loss over scalar values |
| v0.106 | quantum measurement and gate helpers | shipped — amplitude/measurement probabilities, Bloch vector, Pauli-Y, rotation and CNOT matrix helpers |
| v0.107 | GPU dispatch and memory-budget helpers | shipped — active-lane checks, thread/shared-memory budgets, tile linearization and warp occupancy math |
| v0.108 | processor flags and HDL bus helpers | shipped — carry/borrow byte flags, bus width masks and logic-gate regression coverage |
| v0.109 | ML loss and similarity helpers | shipped — hinge loss plus cosine/euclidean/manhattan distance and vector normalization |
| v0.110 | break/continue loop control flow | shipped — verified break/continue in while/range loops across parser, semantic, QIR, VM and native C++ |
| v0.111 | elif chains and collection/repeat loop control flow | shipped — verified elif branch chains plus break/continue in collection and repeat loops across parser, semantic, QIR, VM and native C++ |
| v0.112 | integer bitwise and shift operators | shipped — `&`/`|`/`<<`/`>>`/`~` with integer semantic checks, VM guards and native shift helpers |
| v0.113 | compound bitwise assignments | shipped — `&=`/`|=`/`<<=`/`>>=` for names, fields, arrays and buffers through VM and native C++ |
| v0.114 | bitwise XOR operator and compound assignment | shipped — `bxor` and `bxor=` with `BIT_XOR` opcode, integer checks and native `^`/`^=` emission |
| v0.115 | processor bit helpers | shipped — byte rotate/reverse/population-count helpers with smoke and native regressions |
| v0.116 | processor nibble/bit-position helpers | shipped — nibble swap, parity, leading/trailing-zero byte helpers with smoke and native regressions |
| v0.117 | quantum measurement statistics helpers | shipped — quantum expectation/purity/visibility/count helpers with smoke and native regressions |
| v0.118 | GPU tiling/offset/bank/occupancy helpers | shipped — bounded dispatch/index math with smoke and native regressions |
| v0.119 | game direction/distance/tolerance helpers | shipped — scalar 1D direction, 2D grid distances and tolerance checks with smoke and native regressions |
| v0.42 | import graph diagnostics | shipped — cycle/self-import rejection in temporary orchestration |
| v0.43 | native exception handling | shipped — text-only `throw`/`try`/`catch`, native-only, no typed hierarchy |
| later | deeper field stacks, `unsafe`, syscalls, hardware/nano simulation and ML training | staged; not claimed yet |

## Rules for every DSL and field library

1. A DSL is a library plus syntax sugar, never a second compiler.
2. Everything must lower through QIR to C++. If a feature only works in the Python
   bootstrap, it is not a language feature.
3. Every feature needs golden tests and a native compile-and-run check.
4. Unsafe or unchecked operations must be explicit (`unsafe`, `@fast`).
5. Unsupported syntax must produce a diagnostic, never silent wrong code.

## Current library boundary (v0.40)

`stdlib/*.qm` is currently loaded into every compilation unit by the temporary
orchestration layer. `import "path.qm"` performs textual source inclusion through that
layer; there is no package manager, visibility model or separate compilation/linking
model yet. The shipped `math` namespace proves that a domain library can be authored in
Quantamania source and lowered through QIR to native C++; it does not claim that the other
fields are complete. v0.31 adds typed FFI symbol wrappers, v0.32 adds initial `quantum`
helpers, v0.33 adds VFX/game math helpers, v0.34 adds textual source imports, v0.35–v0.36
add a native buffer substrate with checked operations, v0.37 adds narrow interface
virtual dispatch, v0.38 adds native vector/matrix iteration, v0.39 adds checked dense
numeric indexing, and v0.40 adds initial field-library helpers, but there is still no
linker model, module visibility, header parser,
ABI/overload resolution, package manager, general quantum simulator, GPU engine, ECS,
`unsafe` layer, syscalls or hardware backend. Buffers are native-only; the bytecode VM has
no buffer representation. Interfaces are native-only and support one interface per class.

## Publication target

GitHub open source with a written language specification, reference CLI, examples,
benchmarks and semver releases. The specification is the contract; the compiler is the
proof. No field capability is claimed in docs until it has a shipped, tested increment.

# Quantamania

Quantamania is an experimental language whose compiler logic is written in Quantamania
source (`.qm`). It targets native C++ through a verified QIR boundary. Python is used
only as a temporary bootstrap/orchestration layer; it does not implement the parser,
semantic analyzer, QIR, optimizer or C++ backend.

Current release increment: **QIR v0.119** — game direction/distance/tolerance helpers.

## Verified status

From the project root:

```bash
py -3 tests/run_tests.py
```

Latest verified result: **106/106 smoke tests passed, 76/76 native integration checks
passed, exit code 0**. The release ZIP is
`Quantamania_QIR_v0_119_Release.zip` in the parent workspace,
fresh-extraction verified at
`C:\Users\athar\AppData\Local\Temp\opencode\qm_v119_verify` (exit 0, 106/106 smoke,
76 native checks).

Generated C++ is C++14-compatible. The CLI probes for C++20, then C++17, then C++14 and
uses the newest standard the installed compiler accepts. The local MinGW GCC 6.3.0
toolchain uses `-std=c++14`; no local C++20 support is claimed.

## Quick start

Run a frontend program:

```bash
py -3 bootstrap/quantamania_bootstrap.py compiler/main.qm
```

Compile and run native code:

```bash
py -3 quantc.py tests/native_backend_input.qm -o app --emit-cpp app.cpp
```

Compile without running:

```bash
py -3 quantc.py tests/native_backend_input.qm -o app --build-only
```

On Unix systems replace `py -3` with `python3` and `app` with `./app`.

## Implemented subset

- Core syntax: `aim to main`, `set`, assignment, `do print`, indentation-defined blocks,
  `if`/`else`, `while`, `for ... in`, and `repeat ... times`.
- Functions with parameters, explicit return types, inference for unannotated returns,
  forward references, arity/type checks and recursion.
- Value-style OOP: classes, inheritance, fields, constructors, methods, `this`,
  `new Class(...)` and `super(...)` lowering to C++ structs.
- Interface-style polymorphism: `interface`, method signatures, `class ... implements ...`,
  typed `set name: Interface = new Concrete(...)` and native C++ virtual dispatch.
- Distinct numeric types: `number`/`integer` → `long long`, `real` → `double`,
  `complex` → `std::complex<double>`.
- Dense numerics: `vector([...])` → `std::vector<double>` and
  `matrix([[...]])` → `std::vector<std::vector<double>>`, with checked arithmetic helpers
  native `for ... in` iteration, and checked read/write indexing including nested matrix
  `grid[row][column]` access.
- Safe byte buffers: `buffer([...])` with static byte-range checks, checked reads and
  writes, `buffer_append`/`buffer_slice`/`buffer_xor`/`buffer_equal` and `for ... in`
  iteration in both the native backend and the bytecode VM.
- Namespaces for typed embedded DSL libraries.
- Standard library source under `stdlib/`: initial `math`, `quantum`, `vfx`, `game`,
  `security`, `sys`, `ml`, `hdl`, `nano` and `collections` namespaces.
- Raw C++ interop: `cpp include`, `cpp code` and `cpp expr` (explicitly unsafe).
- Typed C++ FFI: `ffi name(args) -> type external "qualified.cpp.symbol"` wrappers.
- QIR v0.1 structural IR, verifier, conservative constant folding, QIR-driven bytecode
  selection and a QIR-rebuilt AST bridge for the C++ backend.
- Textual source imports with local path resolution, duplicate-file suppression and
  cycle/self-import diagnostics.
- Native exception handling: `throw "message"`, `try`, `catch` and optional catch binding,
  lowered to C++ `std::runtime_error` and `try`/`catch`.

Example: math library and typed FFI

```qm
cpp include "<cmath>"
ffi c_sqrt(x: real) -> real external "std::sqrt"

aim to main:
    do print math.square(3.0)
    do print c_sqrt(16.0)
```

Output:

```
9
4
```

## Architecture

```
compiler/lexer.qm      character scanner
compiler/parser.qm     recursive-descent parser and AST
compiler/semantic.qm   scopes, types, call checks
compiler/ir.qm         QIR, verifier, optimizer, rebuilders, bytecode/EVIR
compiler/cpp_codegen.qm
                       C++ source generator
bootstrap/*.py         temporary orchestration only
quantc.py              temporary CLI bridge
stdlib/*.qm            standard library source
```

See `docs/ARCHITECTURE.md`, `docs/LANGUAGE_SPECIFICATION.md`, `docs/STATUS.md` and
`docs/FIELD_STRATEGY.md` for the exact contract and boundaries.

## Field strategy

Quantamania uses one shared numeric/systems substrate with field-specific libraries and
DSLs on top, rather than nine incompatible language cores. v0.30 shipped the first
`math` library, v0.31 shipped typed C++ FFI, v0.32 shipped initial `quantum` helpers,
v0.33 shipped `vfx`/`game` math helpers, v0.34 shipped textual source imports, v0.35
shipped a safe byte-buffer substrate, v0.36 shipped checked buffer operations and
iteration, v0.37 shipped narrow interface virtual dispatch, v0.38 added vector/matrix
iteration, v0.39 added checked dense numeric indexing, and v0.40 added initial helpers for
security, systems, ML, HDL and nano domains. General quantum simulation, rendering,
engines, processor/HDL simulation and nanotech simulation remain staged work and are **not
claimed** as complete.

## Documentation

- `docs/LANGUAGE_SPECIFICATION.md` — current language contract
- `docs/STATUS.md` — verified feature status and increment history
- `docs/FIELD_STRATEGY.md` — one-core/nine-domains architecture and roadmap
- `docs/SECURITY_ROADMAP.md` — security direction, not implemented guarantees
- `docs/RELEASE_NOTES_QIR_0_30.md` — first domain library
- `docs/RELEASE_NOTES_QIR_0_31.md` — typed C++ FFI
- `docs/RELEASE_NOTES_QIR_0_32.md` — quantum DSL helpers
- `docs/RELEASE_NOTES_QIR_0_33.md` — VFX/game helper libraries
- `docs/RELEASE_NOTES_QIR_0_34.md` — textual source imports
- `docs/RELEASE_NOTES_QIR_0_35.md` — safe byte buffers
- `docs/RELEASE_NOTES_QIR_0_36.md` — buffer operations and iteration
- `docs/RELEASE_NOTES_QIR_0_37.md` — interfaces and virtual dispatch
- `docs/RELEASE_NOTES_QIR_0_38.md` — vector and matrix iteration
- `docs/RELEASE_NOTES_QIR_0_39.md` — dense numeric indexing
- `docs/RELEASE_NOTES_QIR_0_40.md` — initial field libraries
- `docs/RELEASE_NOTES_QIR_0_41.md` — collection helpers
- `docs/RELEASE_NOTES_QIR_0_42.md` — import graph diagnostics
- `docs/RELEASE_NOTES_QIR_0_43.md` — native exception handling
- `docs/RELEASE_NOTES_QIR_0_44.md` — VM buffer parity
- `docs/RELEASE_NOTES_QIR_0_45.md` — VM exception parity
- `docs/RELEASE_NOTES_QIR_0_46.md` — expanded domain helper libraries
- `docs/RELEASE_NOTES_QIR_0_47.md` — GPU, processor, and embedded helper libraries
- `docs/RELEASE_NOTES_QIR_0_48.md` — additional domain helper primitives
- `docs/RELEASE_NOTES_QIR_0_49.md` — broader cross-domain helper primitives
- `docs/RELEASE_NOTES_QIR_0_50.md` — additional systems/math/ML/HDL/collections helpers
- `docs/RELEASE_NOTES_QIR_0_51.md` — additional VFX/game/nano/embedded/security helpers
- `docs/RELEASE_NOTES_QIR_0_52.md` — additional math/sys/VFX/game/embedded/collections helpers
- `docs/RELEASE_NOTES_QIR_0_53.md` — additional ML/HDL/nano/GPU/game/security helpers
- `docs/RELEASE_NOTES_QIR_0_54.md` — additional math/embedded/game/nano/HDL/security helpers
- `docs/RELEASE_NOTES_QIR_0_55.md` — additional math/sys/collections/VFX/game/nano/security helpers
- `docs/RELEASE_NOTES_QIR_0_56.md` — additional math/sys/collections/game/nano/security/HDL helpers
- `docs/RELEASE_NOTES_QIR_0_57.md` — additional math/sys/collections/game/nano/security/HDL helpers
- `docs/RELEASE_NOTES_QIR_0_58.md` — additional math/sys/collections/game/nano/security/HDL/VFX helpers
- `docs/RELEASE_NOTES_QIR_0_59.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_60.md` — additional math/sys/collections/nano/security/HDL/embedded/VFX helpers
- `docs/RELEASE_NOTES_QIR_0_61.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_62.md` — additional math/sys/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_63.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_64.md` — additional math/collections/nano/game helpers
- `docs/RELEASE_NOTES_QIR_0_65.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_66.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_67.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_68.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_69.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_70.md` — additional math/sys/collections/nano/security/HDL/embedded/game helpers
- `docs/RELEASE_NOTES_QIR_0_71.md` — VM dense numeric parity first slice
- `docs/RELEASE_NOTES_QIR_0_72.md` — VM dense numeric constructor parity extension
- `docs/RELEASE_NOTES_QIR_0_73.md` — native vector constructor from array variable
- `docs/RELEASE_NOTES_QIR_0_74.md` — VM vector/matrix print formatting parity
- `docs/RELEASE_NOTES_QIR_0_75.md` — native nested array literals and matrix from array variable
- `docs/RELEASE_NOTES_QIR_0_76.md` — assert statement with catchable text failure
- `docs/RELEASE_NOTES_QIR_0_77.md` — break/continue loop control
- `docs/RELEASE_NOTES_QIR_0_78.md` — native re-assignment / mutable state
- `docs/RELEASE_NOTES_QIR_0_79.md` — elif chains
- `docs/RELEASE_NOTES_QIR_0_80.md` — numeric range loops
- `docs/RELEASE_NOTES_QIR_0_81.md` — native range-bound hoisting
- `docs/RELEASE_NOTES_QIR_0_82.md` — compile-time comparison folding
- `docs/RELEASE_NOTES_QIR_0_83.md` — compile-time unary negation folding
- `docs/RELEASE_NOTES_QIR_0_84.md` — compile-time boolean negation folding
- `docs/RELEASE_NOTES_QIR_0_85.md` — logical and/or operators
- `docs/RELEASE_NOTES_QIR_0_86.md` — boolean and/or literal folding
- `docs/RELEASE_NOTES_QIR_0_87.md` — literal string concatenation folding
- `docs/RELEASE_NOTES_QIR_0_88.md` — bounded integer exponent folding
- `docs/RELEASE_NOTES_QIR_0_89.md` — membership operator
- `docs/RELEASE_NOTES_QIR_0_90.md` — literal string equality folding
- `docs/RELEASE_NOTES_QIR_0_91.md` — literal boolean equality folding
- `docs/RELEASE_NOTES_QIR_0_92.md` — boolean xor operator
- `docs/RELEASE_NOTES_QIR_0_93.md` — literal membership folding
- `docs/RELEASE_NOTES_QIR_0_94.md` — literal boolean xor folding
- `docs/RELEASE_NOTES_QIR_0_95.md` — literal text ordering folding
- `docs/RELEASE_NOTES_QIR_0_96.md` — bounded literal array length folding
- `docs/RELEASE_NOTES_QIR_0_97.md` — literal string length folding
- `docs/RELEASE_NOTES_QIR_0_98.md` — empty literal array folding
- `docs/RELEASE_NOTES_QIR_0_99.md` — empty-string fold hardening
- `docs/RELEASE_NOTES_QIR_0_100.md` — optional numeric range `step`
- `docs/RELEASE_NOTES_QIR_0_101.md` — compound assignment operators
- `docs/RELEASE_NOTES_QIR_0_102.md` — negated membership (`not in`)
- `docs/RELEASE_NOTES_QIR_0_103.md` — VFX color compositing helpers
- `docs/RELEASE_NOTES_QIR_0_104.md` — game motion and collision helpers
- `docs/RELEASE_NOTES_QIR_0_105.md` — ML metrics and optimizer primitives
- `docs/RELEASE_NOTES_QIR_0_106.md` — quantum measurement and gate helpers
- `docs/RELEASE_NOTES_QIR_0_107.md` — GPU dispatch and memory-budget helpers
- `docs/RELEASE_NOTES_QIR_0_108.md` — processor flags and HDL bus helpers
- `docs/RELEASE_NOTES_QIR_0_109.md` — ML loss and similarity helpers
- `docs/RELEASE_NOTES_QIR_0_110.md` — break/continue loop control flow
- `docs/RELEASE_NOTES_QIR_0_111.md` — elif chains and collection/repeat loop control flow
- `docs/RELEASE_NOTES_QIR_0_112.md` — integer bitwise and shift operators
- `docs/RELEASE_NOTES_QIR_0_113.md` — compound bitwise assignments
- `docs/RELEASE_NOTES_QIR_0_114.md` — bitwise XOR operator and compound assignment
- `docs/RELEASE_NOTES_QIR_0_115.md` — processor bit helpers
- `docs/RELEASE_NOTES_QIR_0_116.md` — processor nibble/bit-position helpers
- `docs/RELEASE_NOTES_QIR_0_117.md` — quantum measurement statistics helpers
- `docs/RELEASE_NOTES_QIR_0_118.md` — GPU tiling/offset/bank/occupancy helpers
- `docs/RELEASE_NOTES_QIR_0_119.md` — game direction/distance/tolerance helpers

## Explicit limitations

This is not a production compiler. There is no self-hosting, package manager, module
system beyond textual source inclusion, module linker, GC, ownership model, typed
exception hierarchy, `finally`, multiple interfaces, interface inheritance, dynamic cast,
typed ABI/overload/template resolver, GPU backend, WebAssembly backend or complete field
library. Raw embedded C++ can bypass the type system. `try`/`catch`/`throw` executes in
the native backend and bytecode VM for the verified subset (text messages, optional catch
binding, propagation/unwind), but there is no typed exception hierarchy, `finally`,
rethrow, exception objects, or catchable VM runtime diagnostics for all native-style runtime
errors. Buffers execute in the native backend and bytecode VM but slices return copies
rather than views and there is no generic/unsafe memory model.
Interfaces are native-only and allow one interface per class; there is no ownership or
deletion model for interface pointers. Dense numeric indexing and vector/matrix iteration
are native-only and runtime-checked; there is no slicing or generic element type. The
field libraries are initial helpers, not complete domain stacks. See `docs/STATUS.md` for
the exact unsupported list.

## License

MIT. See `LICENSE`.

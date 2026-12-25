# Verified implementation status — Phase 1 compiler increment

## Implemented in `.qm` and tested
- Character-scanning lexer with token kind/value/line/column, comments, strings, numbers, operators, punctuation, newline, EOF and lexical error tokens.
- Recursive-descent statement parser and AST construction using source-column indentation for blocks.
- AST node kinds for program/block/entry, variable declaration, assignment, print, expression statements, literals, names, arrays, unary/binary expressions, calls, member access, indexing, if/else, while, for, repeat, functions, parameters, classes, methods and return.
- Semantic AST traversal with nested scopes, duplicate declarations, undefined-name checks, function parameter scopes, basic expression typing, array/text indexing checks, iterable checks and assignment type compatibility. Function names and parameter counts are predeclared in a collection pass, so calls can resolve later declarations and validate argument counts; duplicate function declarations remain diagnostics. Flexible `unknown` types remain permissive.
- AST-to-bytecode generation for numeric/text/boolean constants, variable loads/stores, array literals, array/text indexing reads, indexed array assignment (`ARRAY_SET`), `len()` for arrays/text, arithmetic, comparisons, unary operations, print, if/else, while, for-over-array/text, repeat-count loops and direct named function calls.
- Bytecode VM with variable storage, array construction/read/write/length, reference-preserving mutation through aliases and function parameters, nested iterator and repeat state, arithmetic/comparison operations, conditional/unconditional jumps, stack checks, division-by-zero and bounds diagnostics, function frames, returns and recursive function calls.
- Loop state is stored per active function frame, so nested loops and loops inside called functions do not share temporary state.
- `CompilerFrontend.compile_and_run(source_text)` connects lexer → parser → semantic analysis → bytecode generation → VM. `inspect` provides frontend diagnostics.
- Conservative optimizer, symbol table, type foundation and safe diagnostic suggestion module retained.
- Temporary Python bootstrap remains execution infrastructure only; compiler algorithms are in `.qm`.

- Numeric range for-loops (`for i in a to b`) are parsed as a three-child `FOR` node (start, end, body), validated as numeric, lowered with existing bytecode opcodes, and emitted as inclusive native C++ `for` loops.

## Parsed or semantically traversed but not yet fully executable
- General array mutation APIs such as append/remove, slices and iterator protocols beyond arrays/text are not implemented in bytecode. Indexed writes are supported for arrays; text remains immutable and cannot be an indexed assignment target.
- Class bytecode for the stack VM remains unimplemented. Native C++ class lowering (fields, constructors, inheritance, methods and `super`) is implemented and tested in v0.26; see the increment section below.
- Function declarations, parameters, direct calls, returns and recursion are compiled for the supported subset. Default/optional arguments, closures, first-class functions and cross-module linking are not implemented.
- `and`/`or`, break/continue, exceptions, module systems beyond textual imports, complete static typing and full overload resolution remain future work.
- Semantic analysis accepts `len()` for arrays, vectors, matrices, buffers and text. The
  native backend emits a generated `qm_len` helper for sized containers; the bytecode VM
  supports buffers through tagged `QuantamaniaVMBuffer` values and buffer opcodes, in
  addition to its list/string representation for arrays/text.

## Explicitly not complete
- WebAssembly/GPU backends, domain-standard libraries beyond the initial `math`, `quantum`, `vfx` and `game` helper namespaces, package manager, module linker beyond textual imports, concurrency/async, garbage collection, hardware, AI/ML, graphics/game, VFX, robotics or quantum hardware backends. The native C++ backend is implemented for the tested subset; it is not a production compiler.
- The current VM uses the bootstrap host's list/string value representation; a standalone native runtime and memory model are not yet implemented.
- Self-healing remains suggestion-only. It does not rewrite code or autonomously repair the compiler.
- No claim of self-hosting, production readiness or parity with Python/Java/C++.

## Regression tests
- v0.15 semantic forward-function regression: calls to later declarations are accepted and duplicate function declarations are rejected.
Run `py -3 tests/run_tests.py` from the project root. The harness checks 65 example/test programs plus an import-cycle rejection check and native integration builds, and fails if any `FAIL` marker appears. The suite covers bootstrap examples, lexer/expression behavior, statement AST, semantic diagnostics, arithmetic bytecode, branches, while loops, function calls, recursive frames, array literals/indexing/length/writes, alias and nested-array mutation, mutation through function parameters, nested for/repeat loops, function-local iteration, empty collections, zero repeat counts, runtime bounds diagnostics, real/complex scalars, vector/matrix numerics including scalar scaling, native iteration and checked indexing, namespace DSL calls, the `math`, `quantum`, `vfx`, `game`, `security`, `sys`, `ml`, `hdl`, `nano`, `collections`, `gpu`, `processor` and `embedded` libraries (including expanded domain helpers), typed C++ FFI, raw C++ interop, textual source imports with cycle diagnostics, native OOP, safe byte buffers, buffer operations/iteration, VM buffer parity, interface virtual dispatch, native exception handling and VM exception parity.

## Native C++20 backend — first verified increment
- Added `compiler/cpp_codegen.qm`, an AST-to-C++20 source generator authored in Quantamania. It emits scalar declarations, named-variable assignments, arithmetic/comparison/unary expressions, direct named function calls, `if/else`, `while`, print and return statements.
- Added `quantc.py` as a temporary CLI/orchestration bridge. It invokes the `.qm` lexer, parser, semantic analyzer and C++ generator, then invokes an installed native C++ toolchain. It contains no language parser or code-generation implementation.
- Added `--native`, `--emit-cpp`, `--compiler` and optimization-level options to the temporary bootstrap CLI.
- Verified a native C++20 build using `g++ -O3`; the generated executable printed `native-ok` and `302`.
- Current native backend limitations: arrays/indexing/for/repeat lowering, class/object layout and dispatch, inheritance, modules, exceptions, async/concurrency, full static types and a standalone Quantamania runtime are not yet implemented. Unsupported AST nodes produce backend diagnostics rather than being silently translated.
- `-O3` is a toolchain request, not proof of superior performance; benchmark comparisons are still required. Native execution currently depends on an installed C++20 compiler.
- Security direction documented in `docs/SECURITY_ROADMAP.md`: secure defaults, memory safety, vetted cryptography, TLS/authentication, defensive auditing and authorized assessment. These APIs and protections are roadmap items, not implemented features.


## Native CLI execution behavior — verified increment
- `python quantc.py program.qm` now compiles the supported subset to a native C++20 executable and runs it by default.
- `--build-only` compiles without executing; `--emit-cpp`, `--compiler` and `--opt` remain available.
- The process exit status is propagated from the native executable. Build diagnostics go to stderr so stdout contains the program output.
- Verified with the native integration test and all ten existing smoke-test programs. This improves the run workflow; it does not expand the currently supported native AST subset.


## Native arrays and loop lowering — verified increment
- Native C++20 generation now supports homogeneous numeric array literals (`std::vector<long long>`), reads and writes through checked indexing, and negative indexes (`-1` means the final element).
- Native `for name in collection` loops lower to range-based C++ loops for named collections. Native `repeat N times` lowers to a counted loop.
- The temporary bootstrap now accepts the documented optional `times` keyword on repeat statements.
- Added `tests/native_arrays_loops.qm`; it verifies array construction, indexed mutation, positive/negative indexed reads, iteration and repeat execution in a compiled native executable.
- Current restrictions: native array literals are numeric-only and accept numeric literals/arithmetic expressions; indexing currently requires a named array; native `for` currently requires a named collection. String arrays, nested arrays, slices, append/remove, inferred element types, iterator protocols and object collections are not yet native-lowered.
- Bounds checks throw `std::out_of_range`; a user-facing Quantamania exception/diagnostic runtime is still future work.


## Increment: QIR v0.1

- Added `QIRInstruction`, a source-mapped structural intermediate record.
- Added `IRProgram` with balanced-tree/depth verification.
- Added `QuantamaniaQIRLowerer` in `.qm`, including conservative static type tags.
- Connected QIR lowering to `CompilerFrontend.inspect` and `compile_and_run`.
- Connected the temporary native-build orchestration to the `.qm` QIR pass.
- Added `tests/qir_tests.qm` and wired it into the regression harness.
- Release check: 11/11 smoke/integration tests pass with the available C++20 toolchain.

Limit: QIR is currently a verified structural representation. Bytecode and native
code generation still consume AST nodes directly; QIR-based optimization and
code generation are not claimed as complete.
- Added deterministic QIR v0.1 dump serialization and the `quantc --emit-qir`
  option; the native integration test verifies the emitted file header and AST
  root record.

## Increment: QIR v0.2 conservative constant-folding pass

- Added `QuantamaniaQIROptimizer` in `compiler/ir.qm` (Quantamania source).
- The pass folds integer-literal `+`, `-`, and `*` operations in the structural QIR stream, preserving source location and tree depth metadata.
- The optimizer repeats passes to a fixed point, so nested literal expressions can fold from the inside out.
- Runtime-dependent expressions, calls, names, division, and unsupported arithmetic remain unchanged; this pass does not evaluate user code.
- Connected the optimizer to `CompilerFrontend.inspect`, `CompilerFrontend.compile_and_run`, and the temporary native CLI's QIR emission/verification pipeline.
- Added regressions for nested folding, QIR structural validity, non-literal arithmetic preservation, and native CLI optimized-QIR output.
- Verified with `python tests/run_tests.py`: 11/11 smoke tests and all three native C++ integration checks pass.

Important boundary: the current C++ backend still generates C++ from the AST. Optimized QIR is verified and emitted for inspection, but QIR is not yet the source of native code generation or bytecode generation. This increment establishes the first safe QIR optimization pass; it does not yet claim QIR-driven code generation.

## Increment: QIR-driven backend input (compiler increment v0.3)

- Added `QuantamaniaQIRRebuilder` in `compiler/ir.qm`. It reconstructs the AST shape from verified `BEGIN_NODE` / `END_NODE` QIR records, preserving node kinds, values, source lines and columns.
- The rebuilder rejects malformed instruction streams, mismatched terminators and multiple roots instead of returning a partial tree.
- `CompilerFrontend.compile_and_run` now sends the optimized QIR through the rebuilder before bytecode generation. The VM therefore executes the optimized QIR-derived tree, not the parser's original AST.
- The native bootstrap orchestration now invokes the same `.qm` rebuilder and passes the reconstructed optimized tree to `QuantamaniaCppGenerator`. Python remains orchestration only; it does not decode QIR or implement compiler passes.
- Added regressions for source-mapped AST reconstruction, malformed-QIR rejection, and a native-output assertion proving `6 * 7` is lowered as the folded literal `42` in generated C++.
- Verification: `python tests/run_tests.py` passes all 11 smoke tests and all native C++20 integration checks.

Boundary: QIR still reconstructs the current AST model before backend code generation. This is an integration milestone, not yet a direct instruction-level QIR-to-bytecode or QIR-to-machine-code backend. The QIR serialization schema remains version 0.1; the project increment is v0.3.


## Increment: QIR structural verifier hardening (v0.4)

- `IRProgram.verify()` now rejects empty streams, unknown opcodes, multiple roots, orphan terminators, negative child counts, child-count overflow/underflow, invalid nesting depth, mismatched node kinds, mismatched source locations and malformed `END_NODE` records.
- The verifier requires exactly one complete root node and validates each child's position against the declared parent child count before accepting it.
- Added Quantamania regression cases for empty streams, unknown opcodes, multiple roots, source-location mismatches and malformed terminators.
- Verified with `python tests/run_tests.py`: all 11 smoke tests and all available native integration checks pass.

Boundary: this is an integrity and malformed-input hardening increment. It does not yet provide direct QIR instruction-to-bytecode selection; the compatibility AST reconstruction path remains in use.

## Increment: QIR-native bytecode path (v0.5)

- Added `QIRTreeNode` and `QuantamaniaQIRTreeReader` in `compiler/ir.qm`. The reader validates and consumes the verified flat QIR stream using declared child counts and matching terminators, producing a transient QIR-specific node view; it does not construct `ASTNode` objects.
- Added `QuantamaniaQIRBytecodeGenerator`. `CompilerFrontend.compile_and_run` now sends optimized QIR through this reader and into bytecode selection, bypassing `QuantamaniaQIRRebuilder` entirely on the VM path.
- The bytecode selector is deliberately shared with the existing AST reference generator for this first parity increment. This avoids duplicating opcode semantics while proving that optimized QIR can drive VM execution without AST reconstruction.
- Added a differential regression comparing bytecode emitted from the QIR-native tree with bytecode emitted from the compatibility AST tree. Existing compiler execution tests also exercise the new default VM path.
- Verification from a fresh extraction: `python tests/run_tests.py` passes all 11 smoke programs and all available native C++20 integration checks; `tests/qir_tests.qm` prints `PASS QIR-native bytecode matches AST reference bytecode`.

Boundary: this is a QIR-to-bytecode path with a transient QIR-specific structural view, not yet a flat-record instruction selector with zero intermediate tree. The native C++ backend still uses the compatibility AST rebuilder. Direct QIR-to-native-code, advanced stack-effect verification, and full QIR opcode coverage remain future work.


## v0.6 — Independent QIR instruction selection

The QIR bytecode backend now owns a separate `QuantamaniaQIRInstructionSelector` implementation. It no longer instantiates or calls `QuantamaniaCodeGenerator`; the AST generator remains a differential reference. The QIR selector consumes `QIRTreeNode` values produced from verified QIR. This is independent instruction selection over a QIR-native tree view, not yet a flat-stream/no-tree backend. The native C++ backend still uses the compatibility AST reconstruction route.

## v0.7 — Bytecode structural verification

- Added `QuantamaniaBytecodeVerifier` in `compiler/bytecode.qm` (Quantamania source).
- The verifier rejects empty programs, malformed instruction records, unknown opcodes, invalid name operands, negative/invalid array construction counts, out-of-range branch targets, malformed iterator/repeat operands, invalid linked function targets/parameter metadata, and programs without a `HALT` instruction.
- `QuantamaniaQIRBytecodeGenerator` now verifies emitted bytecode before returning it to the frontend.
- `QuantamaniaVM.execute()` repeats verification at the execution boundary and refuses malformed instruction streams before changing VM state.
- Added `tests/bytecode_verifier_tests.qm` for valid bytecode, unknown opcodes, bad jumps, invalid array counts, invalid call targets and VM rejection of malformed code.
- Updated the external regression harness to include the new verifier suite.
- Verified: 12/12 smoke tests and all three available native C++20 integration checks pass.

Boundary: v0.7 is structural bytecode validation, not full control-flow stack-height/type verification. The next increment should implement control-flow-aware stack-effect analysis, then flat-QIR cursor-based selection. QIR currently still passes through a temporary QIRTreeNode view for bytecode selection.

## v0.8 — Control-flow-aware operand-stack verification

- Extended `QuantamaniaBytecodeVerifier` with a worklist-based control-flow data-flow pass.
- Tracks operand-stack heights from the program entry and linked function entry points.
- Models the stack effects of constants, names, arithmetic, comparisons, arrays, indexing/mutation, calls, returns, printing and loop instructions.
- Models both edges of conditional branches and iterator/repeat loop exits; rejects underflow, inconsistent stack heights at control-flow merges, non-empty stacks at `HALT`, unbalanced function returns and reachable fall-through beyond the bytecode stream.
- The structural checks still run first; stack analysis runs only after instruction/operand validation succeeds.
- Added regressions for stack underflow and mismatched branch-merge stack heights. Existing nested loop, array mutation and recursive function programs exercise valid control-flow paths.
- Verified: 12/12 smoke tests and all three available native C++20 integration checks pass from the project workspace and a fresh release extraction.

Boundary: stack-height analysis covers reachable paths from the main entry and linked `CALL` targets. It does not perform operand-type verification, prove dynamic runtime values safe, or analyze unreachable/unreferenced function bodies. The bytecode selector still uses a temporary QIRTreeNode view; flat-stream QIR selection remains future work.

## v0.9 — Direct flat-QIR bytecode selection

- Added `QuantamaniaQIRFlatInstructionSelector` in `compiler/ir.qm`.
- It verifies the QIR stream, builds an offset table mapping each `BEGIN_NODE` record to its matching `END_NODE`, and locates children by skipping complete subtrees in the original flat instruction array.
- Expressions, statements, branches, loops, arrays, indexing, direct calls, and function bodies are selected directly from QIR record offsets. No `QIRTreeNode` or `ASTNode` objects are allocated on the production VM bytecode path.
- `QuantamaniaQIRBytecodeGenerator` now uses the flat selector. The earlier QIR-tree selector remains only as a differential reference in tests.
- Added differential parity coverage against the tree selector, malformed-stream rejection, and end-to-end regression coverage through the existing programs.
- Verification: `python tests/run_tests.py` passes all smoke programs and available native C++20 integration checks.

Boundary: the offset table is an auxiliary index over the flat QIR stream, not a second tree. The native C++ backend still uses the AST compatibility route. QIR coverage remains limited to the currently executable Phase 1 constructs; classes and methods do not yet have a VM object runtime.


## Increment: bytecode CFG construction and dominator analysis (v0.10 development)

- Added `QuantamaniaBasicBlock` and `QuantamaniaBytecodeCFG` in `compiler/bytecode.qm`, implemented in Quantamania source.
- Builds a contiguous basic-block partition from verified bytecode, using jump targets, conditional fall-throughs, loop exits/backedges, function call targets and post-terminator instructions as leaders.
- Builds instruction-to-block mapping plus reciprocal predecessor/successor edges. Function entry points are recorded as separate intraprocedural roots; `CALL` remains a fall-through edge in the caller rather than being incorrectly modelled as a normal branch.
- Added CFG structural verification for complete bytecode coverage, block ranges, instruction mapping, edge reciprocity, branch destinations, fall-throughs, exits and function-entry bounds.
- Added graph reachability and iterative dominator computation for a selected entry block. Dominator results are a boolean matrix indexed `[block][candidate_dominator]`; separate function components require separate entry analyses.
- Integrated CFG construction and verification into `QuantamaniaQIRBytecodeGenerator.generate`. The verified graph is retained as `generator.cfg` for subsequent optimization passes.
- Added `tests/cfg_tests.qm` covering conditional branches, loop backedges/exits, unreachable blocks, function entries, invalid branch rejection, reciprocal-edge corruption, dominators and production-pipeline integration.
- Verification: 13/13 smoke programs pass; native C++20 compile/run, native arrays/loops and optimized-QIR native pipeline checks pass.

Scope boundary: this is a bytecode-level CFG built after QIR-to-bytecode selection, not yet a target-independent QIR CFG. It does not yet perform SSA conversion, phi placement, liveness, dead-code elimination, loop-invariant code motion or register allocation. Dominator analysis is currently intraprocedural and computed per selected entry.

## Increment: dominator tree and dominance frontiers (v0.11 development)

- Added immediate-dominator computation derived from the verified CFG dominator matrix. Unreachable blocks and the selected entry use `-1` as their parent.
- Added dominator-tree construction as a parent-indexed child adjacency list.
- Added dominance-frontier analysis using the standard predecessor-runner algorithm, including loop backedges and join points.
- Extended `tests/cfg_tests.qm` with immediate-dominator, dominator-tree, diamond-join frontier and loop-frontier regressions.
- Verification: the CFG suite passes all 14 checks; `python tests/run_tests.py` passes 13/13 smoke programs and all three available native integration checks.

Scope boundary: this is the analysis infrastructure required for SSA construction, not SSA conversion itself. No variable renaming, phi-node insertion, use-def chains or SSA verifier is claimed yet. Analysis remains bytecode-CFG based and intraprocedural.

## Increment: iterated dominance-frontier SSA phi placement (v0.12 development)

- Added `QuantamaniaSSAPlacement` in `compiler/bytecode.qm`, implemented in Quantamania source.
- Scans reachable basic blocks for named `STORE` definitions and records distinct variable definition sites per block.
- Computes iterated dominance-frontier placement candidates per variable, including loop-carried merge points; avoids duplicate phi placements and processes newly placed phi blocks as additional definition sites.
- Keeps the result explicitly as an SSA placement plan (`variables`, `definition_sites`, `phi_nodes`). It does not rewrite stack bytecode, rename variables, or claim the bytecode is in SSA form.
- Added `tests/ssa_placement_tests.qm` for diamond-join phi placement, multiple definition sites, loop-carried phi placement and invalid CFG rejection; integrated it into the smoke harness.
- Verification: 14/14 smoke tests pass, plus native C++20 compile/run, native arrays/loops and optimized-QIR native pipeline checks.

Scope boundary: this is a bytecode-CFG-based phi-placement analysis prototype. It does not yet materialize phi instructions, construct use-def chains, perform dominator-tree renaming, handle memory/array aliasing, or verify SSA form. Function components must be analyzed separately using their own CFG entry points.


## Increment: explicit-value IR with CFG edge arguments (v0.14 development)

- Added `QuantamaniaIRValue`, `QuantamaniaIRInstruction`, `QuantamaniaIREdge`, `QuantamaniaIRBlock`, `QuantamaniaExplicitValueIR`, and `QuantamaniaExplicitValueIRBuilder` in `compiler/ir.qm` (Quantamania source).
- Added deterministic EVIR dumping with explicit `%value` IDs, block parameters, operands, opcode immediates, source bytecode indices, and `EDGE` argument lists.
- Added bytecode-to-EVIR conversion over verified CFGs and exposed it through `QuantamaniaQIRBytecodeGenerator.lower_explicit_value_ir`. Each reachable block receives explicit parameters for incoming operand-stack slots; outgoing CFG edges carry the values passed to those parameters.
- Added stack-height propagation across CFG edges, including conditional branches, loop backedges, function-entry roots, calls, repeat loops, and iterator-next's distinct body/exit stack states.
- Added value-based lowering for constants, names, stores, arithmetic, comparisons, unary operations, arrays, indexing/mutation, print/pop, calls, returns, iterator/repeat operations, branches and halt.
- Added EVIR verification for unique IDs, exactly-one definitions, local definition-before-use, valid edge endpoints, edge argument arity, and edge-value availability.
- Added `tests/explicit_value_ir_tests.qm` covering straight-line lowering, diamond-join block parameters, explicit edge arguments, loop backedges, function-call continuation values, iterator edge-specific values, repeat control flow, arrays, and undefined-use rejection.
- Verification: `python tests/run_tests.py` passes 15/15 smoke programs plus all three available native C++20 integration checks, including from a fresh extraction of the release archive.

Scope boundary: EVIR is now control-flow-aware and carries stack values across CFG edges, but this is not yet full variable SSA. Named `LOAD_NAME`/`STORE` operations remain memory-like variable operations; phi nodes for named variables, dominator-tree renaming, use-def chains, alias/memory modeling, type verification, and optimization passes are still future work. Existing VM/native execution paths are unchanged.

## Semantic type-safety increment (v0.17)
- Known-type arithmetic validation now rejects incompatible `+` operands and nonnumeric operands for `-`, `*`, `/`, `%` and `^`.
- Known-type relational comparisons require two numeric values or two text values.
- Return statements outside functions/methods and duplicate function/method parameter names are diagnosed.
- Added five semantic regression cases in `tests/semantic_type_safety.qm` (four rejection cases and one valid-operator acceptance case).
- Verification from a clean project extraction: 17/17 smoke tests and all three native integration checks passed.
- Boundaries: `unknown` values remain permissive; parameter annotations and declared/inferred function return types are not yet implemented.

## Increment: QIR v0.18 semantic operator and condition validation

- Unary minus rejects known nonnumeric operands; unary `not` rejects known nonboolean operands.
- `if` and `while` reject known nonboolean conditions while retaining permissive behavior for dynamic `unknown` values.
- Equality operators diagnose comparisons between known incompatible types.
- Added four focused semantic regression cases.
- Verification: `python3 tests/run_tests.py` passes all 17 smoke programs and all available native C++20 integration checks.

Boundary: this increment strengthens expression/condition checking; it does not yet add parameter annotations or declared/inferred function return types.


## Increment: built-in result typing for v0.19

- Semantic analysis now assigns `number` as the known result type of valid one-argument `len(array_or_text)` calls. This allows downstream known-type checks to reason about expressions such as `len(items) + 1`.
- `len` now rejects known argument types other than arrays and text, in addition to its existing arity check; dynamically unknown values remain permissive.
- The built-in `print` expression is typed as `null` (no value), rather than an unknown value.
- Added regressions for invalid `len(number)` calls and valid array/text `len` calls.
- Verification: `python3 tests/run_tests.py` passes all 17 smoke programs and all available native C++20 integration checks.

Boundary: this is built-in function result typing only. User-defined function return inference, parameter annotations, and interprocedural type propagation remain unimplemented.


## Increment: QIR v0.20 user-function return inference

- Semantic analysis now infers conservative return types for function bodies when return expressions have statically recognizable types (numeric/text/boolean/array literals, supported unary/binary forms, and built-in `len`/`print`).
- Calls to functions with an inferred result propagate that known type to call sites, enabling existing assignment compatibility checks to catch mismatches.
- Multiple statically known return paths with incompatible result types are diagnosed; bare returns contribute the `null` result type.
- Added regressions for call-site propagation and inconsistent return paths; full smoke and native integration suite passes.
- Boundaries: inference is conservative and syntax-based; parameter-dependent expressions, recursive fixed-point inference, full control-flow reachability, explicit return annotations, and inter-module inference remain future work.

## Increment: QIR v0.21 function parameter annotations

- Parser now accepts optional `name: type` annotations in function and method parameter lists while preserving unannotated parameters.
- Supported declared types: `number`, `text`, `boolean`, `array`, `object`, and `null`; unknown type names are diagnosed.
- Semantic function metadata retains parameter types; annotated parameters enter function scope with their declared type.
- Known call arguments are checked against declared parameter types, alongside existing arity validation.
- Added `tests/semantic_parameter_types.qm` for valid signatures, argument mismatch, assignments violating a parameter type, and unknown annotations.
- Verification: `python3 tests/run_tests.py` passes 18/18 smoke tests and all available native integration checks.
- Boundaries: explicit return annotations, generic/union types, and method-dispatch-aware call checking remain future work. Unannotated parameters remain dynamically typed.

## Increment: QIR v0.22 explicit return types and native type correctness

- Explicit `function name(...) -> type` annotations are tokenized, parsed, checked against return expressions, and propagated to call sites. Unknown **function** return type names are rejected.
- Native C++ emitter now maps declared return and parameter types (`long long`, `bool`, `std::string`, `std::vector<long long>`, `void`) instead of emitting `long long` for every signature. Unsupported types produce explicit diagnostics.
- A bare `return` in a `-> null` function emits `return;`; non-`void` functions get a correctly typed default return value.
- Bootstrap no longer rewrites type words inside string literals; native toolchain selection probes C++20/C++17/C++14 and QIR dumps are LF-only.
- Added native regressions `tests/native_return_types_input.qm` and `tests/native_return_types_unsupported.qm`, wired into `tests/run_tests.py` alongside the existing integration checks.
- Verification from the isolated work copy with `py -3 tests/run_tests.py`: **19/19 smoke tests passed, 5/5 native integration checks passed, exit code 0**. Local native compile used `-std=c++14` (MinGW GCC 6.3.0 rejects C++20/C++17).
- Boundaries: METHOD return annotations are parsed but not yet registered/validated; `-> object` is unsupported natively; OOP still runs only through the Python bootstrap; v0.23 type-propagation work from the authoritative tree is not part of this release. Full audit: `docs/AUDIT_QIR_0_22.md`.

## Increment: QIR v0.24 real (floating-point) scalars

- Added `real` as a distinct numeric type. A literal containing `.` is typed `real`; integer literals remain `number`/`integer`.
- Native backend maps `real` to C++ `double` with a typed default return of `0.0`. Previously every `number` became `long long`, so floating-point literals were silently truncated — a blocker for maths, ML, VFX, quantum and nanotech.
- Semantic analysis now treats `number`, `integer` and `real` as numeric operands, promotes mixed arithmetic to `real`, permits integer→real widening, and rejects real→integer narrowing in returns and arguments.
- Index expressions remain permissive at compile time so the VM keeps its existing runtime integer-index diagnostic.
- Native array literals containing real values are diagnosed instead of emitting narrowing-invalid C++.
- Added `tests/semantic_real_numbers.qm` (five cases) and `tests/native_real_numbers.qm`; wired both into `tests/run_tests.py`.
- Added `docs/FIELD_STRATEGY.md`: the nine requested domains are served by one numeric/systems substrate plus embedded DSLs, not nine language cores.
- Verification: `py -3 tests/run_tests.py` → **20/20 smoke tests passed, 6/6 native integration checks passed, exit code 0**. The real regression prints `3.5` and `12` from generated `double half(double x)` / `double area(double radius)`.
- Boundaries: complex numbers, vectors/matrices, C++ interop and class lowering are still planned; see `docs/FIELD_STRATEGY.md`.

## Increment: QIR v0.25 safe C++ interop

- Added three embed forms, all parsed into real AST nodes and preserved through QIR:
  - `cpp include "<cmath>"` emits a file-scope `#include`.
  - `cpp code "raw C++ statement;"` emits raw C++ at the current statement level.
  - `cpp expr "raw C++ expression"` is usable anywhere an expression is accepted.
- This is the "inherit all of C++'s capability" gate: existing C/C++ libraries can be included and called from Quantamania source without adding a fake wrapper.
- Embedded text is restricted to one line without `|` so the QIR v0.1 stream format stays unambiguous; violations are diagnosed.
- Added `tests/native_cpp_interop.qm`; wired a native integration check that verifies output (`4`, `raw-ok`), emitted C++, and QIR preservation of all three node kinds.
- Verification: `py -3 tests/run_tests.py` → **20/20 smoke tests passed, 7/7 native integration checks passed, exit code 0**.
- Boundaries: embedding raw C++ is explicitly unsafe and can bypass Quantamania's type system; a safer typed FFI layer is future work. OOP class lowering remains the next milestone.

## Increment: QIR v0.26 native OOP lowering

- `class Name:`, `class Name extends Parent:`, `init(...)`, `method name(...)`,
  `this.field`, `new Class(...)`, member calls and `super(...)` now lower to real
  C++ structs, fields, constructors, inheritance, base initializers and methods.
- Field and parameter types are inferred from constructor call sites, literal
  assignments, member usage in return expressions and parent field assignments;
  parameters may still be annotated explicitly.
- Constructor arguments use a base-member initializer list (`Player(...) : Entity(...)`)
  rather than unsafe calls in the constructor body.
- Fixed a bootstrap bug where `this` was rewritten to `self` inside compiler
  string literals, which had corrupted semantic token comparisons. `this` is now
  rewritten outside string literals only, matching the earlier type-word fix.
- Added `super(...)` as explicit parent-constructor syntax; the temporary Python
  bootstrap maps it to `super().__init__(...)`, while the native backend maps it
  to the C++ base initializer. It lowers through the existing QIR CALL/NAME nodes.
- Added `tests/native_oop.qm`; the native integration check asserts output
  (`Entity Warrior`, `80`), generated C++ (`struct Player : Entity`,
  `Player(std::string name) : Entity(name)`, methods) and QIR CLASS/METHOD/MEMBER
  preservation.
- Verification: `py -3 tests/run_tests.py` → **21/21 smoke tests passed, 8/8 native
  integration checks passed, exit code 0**.
- Boundaries: at v0.26 this was value-object style C++ lowering, not a full object model.
  Virtual dispatch and interfaces were future work then; v0.37 adds a narrow single-interface
  path. Access control, destructors, ownership, dynamic allocation management, exceptions
  and class bytecode in the stack VM remain future work.

## Increment: QIR v0.27 native complex scalars

- Added `complex` as a distinct numeric type. `complex(real, imaginary)` is a built-in
  constructor lowering to C++ `std::complex<double>`.
- Semantic analysis accepts complex parameter/return annotations, treats complex as
  numeric for `+`, `-`, `*`, `/` and `^`, promotes mixed real/complex arithmetic to
  complex, rejects complex relational comparisons, validates the constructor arity
  and numeric components, and allows real→complex widening.
- Native codegen emits `#include <complex>`, maps `complex` to `std::complex<double>`,
  adds a typed default return, and gives complex functions real C++ signatures.
- Added `tests/semantic_complex.qm` (five semantic cases) and `tests/native_complex.qm`;
  wired both into `tests/run_tests.py`.
- Verification at v0.27: `py -3 tests/run_tests.py` → **22/22 smoke tests passed, 9/9 native
  integration checks passed, exit code 0**. Native output at that point was
  `(1.5,-2)`, `(3.5,1)`, `(9,0.5)`, `(3.5,1)`. v0.28 improves complex printing to
  `1.5-2i`, `3.5+1i`, `9+0.5i`, `3.5+1i` and adds typed function-return propagation.
- Boundaries at v0.27: complex equality was same-type only; there was no complex literal
  suffix, polar constructor, `.real`/`.imag` member lowering, or vector/matrix type yet.
  Vector/matrix support is added in v0.28 below.

## Increment: QIR v0.28 native vector and matrix numerics

- Added `vector([...])` and `matrix([[...]])` built-ins. They lower to
  `std::vector<double>` and `std::vector<std::vector<double>>` in the native backend.
- Added typed arithmetic helpers in generated C++: vector add/subtract/dot product,
  matrix add/subtract/multiply, and matrix-vector multiply. Size mismatches raise
  C++ `std::invalid_argument` rather than silently producing wrong results.
- `do print` now selects `qm_vector_to_string`, `qm_matrix_to_string` or
  `qm_complex_to_string` from the native type environment. Complex output uses
  conventional `a+bi` / `a-bi` formatting.
- Native `type_env` tracks declared variables, function parameters and now function
  return types, so `add(z, w)` is recognized as complex instead of falling back to
  raw C++ streaming.
- Semantic analysis accepts `vector` and `matrix` annotations, supports the tested
  operator set, rejects unsupported mixed vector/matrix operators, rejects vector
  relational comparisons, and validates constructor arity and argument shape.
- Added `tests/semantic_vector_matrix.qm` (five semantic cases) and
  `tests/native_vector_matrix.qm`; wired both into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **23/23 smoke tests passed, 10/10 native
  integration checks passed, exit code 0**. Native output is
  `[1, 2, 3]`, `[5, 7, 9]`, `32`, `[[1, 2], [3, 4]]`, `[[19, 22], [43, 50]]`, `[50, 110]`.
- Boundaries at v0.28: this is dense `double` linear algebra with array-literal constructors
  and the operators above. There is no indexing into vector/matrix values, generics,
  sparse layout, BLAS integration, GPU execution, automatic differentiation, tensor
  rank abstraction, or domain-specific `math`/`quantum`/`vfx` library yet. The first
  `math` library is added in v0.30 below.

## Increment: QIR v0.29 namespace-based embedded DSL substrate

- Added `namespace name:` blocks containing functions. This is the structural substrate
  for domain libraries: a DSL can add named functions without adding new keywords to
  the core language grammar.
- Calls use `namespace.function(...)`. Semantic analysis resolves qualified names,
  checks arity and parameter types, reports unknown namespace functions, and infers
  unannotated namespace-function return types.
- QIR v0.1 accepts `NAMESPACE` nodes and preserves them through optimization and AST
  rebuilding. Native lowering emits real C++ `namespace` blocks with unqualified
  declarations inside and `ns::fn(...)` at call sites.
- The temporary Python bootstrap maps `namespace name:` to a Python class solely so the
  orchestration layer can parse and execute source text. Native output comes from the
  `.qm` parser/semantic/QIR/codegen path, not from the Python mapping.
- Added `tests/semantic_namespace.qm` (four semantic cases) and
  `tests/native_namespace.qm`; wired both into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **24/24 smoke tests passed, 11/11 native
  integration checks passed, exit code 0**. Native output is `9` and `10`.
- Boundaries at v0.29: this is name scoping and typed function lowering, not a macro system,
  custom parser generator, operator-overloading framework, import/package manager,
  or actual `math`/`quantum`/`vfx`/`game` library. The first actual library, `math`,
  is added in v0.30 below; the remaining domains remain staged work.

## Increment: QIR v0.30 first real domain library (`math`)

- Added `stdlib/math.qm`, a Quantamania-source standard library namespace with
  `abs`, `square`, `clamp`, `lerp`, `dot`, `norm`, `vec_add`, `mat_mul` and `mat_vec`.
  It is authored in `.qm` and lowers through QIR into a real C++ `namespace math`.
- The temporary orchestration layer now loads every `stdlib/*.qm` source alongside the
  compiler modules. No `import` statement exists yet; library loading is orchestration,
  not a compiler grammar feature.
- Fixed the earlier `stdlib/core.qm` and `stdlib/collections.qm` stubs so they carry
  explicit types. `collection_count(items: vector) -> number` now lowers correctly.
- Semantic analysis accepts `len()` for `vector` and `matrix` in addition to arrays and
  text. Native codegen emits `qm_len(const T&)` and maps `len(...)` calls to it with a
  `long long` result type.
- Added `tests/semantic_math.qm` (valid calls, arity rejection, argument-type rejection)
  and `tests/native_math.qm`; both are wired into `tests/run_tests.py`.
- Fixed the optimized-QIR regression assertion so the constant-folding check inspects
  only the user `main` entry after stdlib functions began appearing in every QIR dump.
- Verification: `py -3 tests/run_tests.py` → **25/25 smoke tests passed, 12/12 native
  integration checks passed, exit code 0**. Native math output is
  `9`, `7`, `19`, `[6, 9]`, `5`.
- Boundaries: this is one initial domain library, not a package manager or a complete
  numerical stack. There is no import syntax, generics, high-precision arithmetic,
  BLAS/LAPACK binding, autodiff, GPU execution or quantum/VFX/game library. Typed FFI
  is added in v0.31 below; raw C++ interop remains unsafe and is documented as such.

## Increment: QIR v0.31 typed C++ FFI symbol bindings

- Added `ffi name(args) -> type external "qualified.cpp.symbol"` declarations. The parser
  requires an explicit return type, explicit parameter types and an external symbol made
  only of identifier components separated by `::`. It rejects arbitrary C++ expressions
  in the external-name position.
- An FFI declaration is lowered as a normal typed Quantamania function whose body is a
  verified `CPP_EXPR` call through QIR. The native backend emits a real typed C++ wrapper
  such as `double c_sqrt(double x) { return std::sqrt(x); }`.
- Call-site arity and argument types are checked through the existing semantic function
  registry. Return types propagate to `do print` formatting and assignments.
- The temporary bootstrap maps FFI declaration lines to `pass` so orchestrated source
  remains valid Python; the native output is produced only by the `.qm` lexer/parser/
  semantic/QIR/codegen path.
- Added `tests/semantic_ffi.qm` (valid declarations, arity, argument type, invalid symbol
  and missing parameter type) and `tests/native_ffi.qm`; both are wired into
  `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **26/26 smoke tests passed, 13/13 native
  integration checks passed, exit code 0**. Native FFI output is `4` and `9`.
- Boundaries: this binds exported C++ symbols by name with Quantamania-visible scalar
  signatures. There is no header parser, ABI/overload resolver, template binding,
  pointer/reference type, ownership model, exception translation, library linker model
  or package manager. Raw `cpp include/code/expr` remains available but explicitly unsafe.

## Increment: QIR v0.32 quantum DSL helpers

- Added `stdlib/quantum.qm`, a Quantamania-source namespace built on the verified numeric
  core: `amplitude`, `conj`, `prob`, `apply_u`, `p0` and `p1`.
- Complex amplitudes use the existing `complex` type and native `.real`/`.imag` lowering.
  Two-component state helpers use the existing `vector`/`matrix` types and call
  `math.square` through the namespace substrate.
- Added `tests/semantic_quantum.qm` (valid calls, arity, argument type and unknown function)
  and `tests/native_quantum.qm`; both are wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **27/27 smoke tests passed, 14/14 native
  integration checks passed, exit code 0**. Native output is `3+4i`, `3-4i`, `25`,
  `0.36`, `0.64`, `[0.8, 0.6]`.
- Boundaries: this is a small, tested library for complex amplitudes and two-component
  real state vectors. It is not a general quantum simulator: no complex vector type,
  multi-qubit tensor products, measurement sampling, noise models, gate decomposition,
  hardware backend, optimizers or claims about quantum advantage.

## Increment: QIR v0.33 VFX and game helper libraries

- Added vector/scalar arithmetic to the core numeric substrate: `vector * real`,
  `real * vector` and `vector / real` lower through a generated `qm_vector_scale` helper.
  Unsupported `vector / vector` remains a semantic diagnostic.
- Added `stdlib/vfx.qm` with `sin_hash`, `floor_value`, `fade`, `value_noise`, `mix`,
  `color` and `add_color`. FFI wrappers bind `std::sin` and `std::floor`.
- Added `stdlib/game.qm` with `clamp01`, `distance`, `move_toward`, `health_after` and
  `deterministic_spawn`, built from `math`, `vfx` and vector-scalar arithmetic.
- Standard library loading now uses an explicit dependency order
  (`core → math → vfx → quantum → game → collections`) so generated C++ namespaces are
  declared before dependent calls.
- Added `tests/semantic_vfx_game.qm` and `tests/native_vfx_game.qm`; wired both into
  `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **28/28 smoke tests passed, 15/15 native
  integration checks passed, exit code 0**. Native output includes `[0.5, 0.25, 0.5]`,
  `5`, `[1.5, 2]`, `70` and `1`.
- Boundaries: these are deterministic math helpers, not a renderer, engine, ECS, asset
  pipeline, GPU compute layer, collision system, physics engine or gameplay framework.
  `value_noise` is a simple hash/sine helper, not production-grade noise.

## Increment: QIR v0.34 textual source imports

- Added `import "path/to/file.qm"` statements. The lexer reserves `import`, the parser
  creates an `IMPORT` node and validates a one-line string path, semantic analysis treats
  it as an orchestration directive, and QIR accepts it as a supported structural kind.
- The temporary bootstrap resolves paths relative to the source file and project root,
  recursively inlines imported source before lexing, and loads each resolved file once.
  The native backend ignores `IMPORT` nodes because imported definitions are already
  inlined into the compilation unit.
- Added `tests/import_lib.qm`, `tests/semantic_import.qm` and `tests/native_import.qm`;
  wired the two regressions into `tests/run_tests.py`. The native check verifies that
  `imported.triple(14)` lowers to C++ and prints `42`.
- Verification: `py -3 tests/run_tests.py` → **29/29 smoke tests passed, 16/16 native
  integration checks passed, exit code 0**.
- Boundaries: this is textual source inclusion, not modules. There is no visibility
  control, export list, separate compilation, package manager, versioning, linker, cyclic
  module diagnostics or namespace isolation. Imported names share one global semantic scope.

## Increment: QIR v0.35 safe byte buffers

- Added `buffer([...])` as a built-in constructor for integer byte values from 0 to 255.
  Semantic analysis validates arity, array shape, literal element ranges, indexed reads,
  indexed writes, `len()`, operator rejection and typed function parameters/returns.
- Native C++ lowering maps `buffer` to `using qm_buffer = std::vector<long long>;`.
  Construction emits `qm_make_buffer(...)`, writes emit `qm_buffer_set(...)`, reads reuse
  the bounds-checked `qm_index(...)` helper, and `len()` reuses `qm_len(...)`.
- Added `tests/semantic_buffer.qm` with six positive/negative cases and
  `tests/native_buffer.qm` with native output, generated-C++ and QIR assertions. Updated
  `tests/semantic_type_safety.qm` for the expanded `len()` diagnostic and
  `tests/run_tests.py` for the new native check.
- Verification: `py -3 tests/run_tests.py` → **30/30 smoke tests passed, 17/17 native
  integration checks passed, exit code 0**. Native output is `200`, `255`, `3`.
- Boundaries: native backend only; the bytecode VM has no buffer representation. There is
  no `unsigned char` storage, slices, append/remove, iteration protocol, string/object
  buffers, pointer view, `unsafe` layer or syscalls. Range violations throw C++
  `std::out_of_range`, not a Quantamania-level exception type.

## Increment: QIR v0.36 buffer operations and iteration

- Added typed built-ins `buffer_append`, `buffer_slice`, `buffer_xor` and `buffer_equal`.
  Semantic analysis validates arity, argument types, literal byte ranges and numeric slice
  indexes; QIR result types and native type inference now tag their results explicitly.
- Native C++ lowering emits `qm_buffer_append`, `qm_buffer_slice`, `qm_buffer_xor` and
  `qm_buffer_equal` with byte, bounds and size checks. `for byte in buffer_value:` is
  accepted and lowers to a range-based C++ loop over the native buffer.
- Added `tests/semantic_buffer_ops.qm` and `tests/native_buffer_ops.qm`, wired into
  `tests/run_tests.py`. The native check verifies XOR, append, slice, equality and loop
  output together with emitted C++ calls and QIR call records.
- Verification: `py -3 tests/run_tests.py` → **31/31 smoke tests passed, 18/18 native
  integration checks passed, exit code 0**.
- Boundaries: native only; the VM still has no buffer representation. `buffer_slice`
  returns a copy, not a view. There is no insertion/removal at arbitrary positions, no
  iterator protocol beyond native `for`, no string/object buffers, no pointer views and no
  `unsafe` layer. Range/size violations throw C++ exceptions, not a Quantamania exception type.

## Increment: QIR v0.37 interfaces and virtual dispatch

- Added `interface Name:` declarations with body-less `method name(args) -> Type` signatures
  and `class Name implements Interface:` declarations. Semantic analysis collects interface
  signatures, checks that implementing classes provide matching methods and rejects typed
  interface assignments from non-implementing classes.
- Added typed `set name: Interface = new Concrete(...)` declarations. QIR `static_type`
  now preserves `DECLARE` and `METHOD` annotations, so the annotation survives the verified
  IR/rebuild boundary instead of being lost before code generation.
- Native C++ lowering emits an abstract base struct with pure virtual methods and a virtual
  destructor, derives implementing structs from it, marks matching methods `override`, and
  lowers interface-typed declarations to `Interface* name = new Concrete(...)`. Member calls
  on interface pointers use `->` and are typed from the interface method's declared return.
- Added `tests/semantic_interface.qm` with valid implementation, missing method, wrong
  return type and non-implementing assignment cases, plus `tests/native_interface.qm` with
  virtual dispatch across two implementing classes. The native check verifies emitted C++
  and QIR markers in addition to output `12` and `9`.
- Verification: `py -3 tests/run_tests.py` → **32/32 smoke tests passed, 19/19 native
  integration checks passed, exit code 0**.
- Boundaries: native backend only; the bytecode VM has no interface representation. One
  interface per class is supported; there is no multiple-interface implementation, interface
  inheritance, interface fields, access control, overload resolution, dynamic cast,
  ownership/deletion model or VM parity. Interface values use raw C++ pointers with no
  automatic memory management.

## Increment: QIR v0.38 vector and matrix iteration

- Extended semantic `for ... in` validation to accept `vector` and `matrix` iterables.
  Loop variables are typed `real` for vectors and `vector` for matrices, enabling nested
  matrix-row iteration and numeric accumulation in source libraries.
- Native C++ lowering already emitted range-based loops for named collections; this
  increment makes the frontend accept dense numeric containers so the existing lowering is
  used honestly. No new backend primitive was added.
- Added `tests/semantic_vector_iteration.qm` (accepted vector/matrix loops and rejected
  scalar loop) and `tests/native_vector_iteration.qm` (row sums `3`, `7` and total `6`),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **33/33 smoke tests passed, 20/20 native
  integration checks passed, exit code 0**.
- Boundaries: the native loop requires a named collection. The bytecode VM's existing
  `for ... in` support remains array/text oriented; vector/matrix iteration is native-only.

## Increment: QIR v0.39 dense numeric indexing

- Extended semantic indexing to accept `vector` and `matrix` values for reads and indexed
  assignment. Vector elements are typed `real`; matrix elements are typed `vector`, so
  `grid[row][column]` is typed `real`. Non-numeric indexes are rejected.
- Native C++ lowering supports nested `qm_index(...)` lvalues, records element types for
  native loop variables, and emits a const `qm_index` overload for reads through const
  loop rows. Runtime bounds checking reuses the existing C++ helper.
- Added `tests/semantic_numeric_indexing.qm` and `tests/native_numeric_indexing.qm`, wired
  into `tests/run_tests.py`. Native output is `1`, `[1, 9, 3]`, `3`, `[1, 8]`, `[3, 4]`.
- Verification: `py -3 tests/run_tests.py` → **34/34 smoke tests passed, 21/21 native
  integration checks passed, exit code 0**.
- Boundaries: native backend only; the bytecode VM has no vector/matrix indexing. There is
  no slicing, generics, sparse layout, BLAS integration or tensor abstraction. Out-of-range
  access throws C++ `std::out_of_range`, not a Quantamania-level exception.

## Increment: QIR v0.40 initial field libraries

- Added `stdlib/security.qm`, `stdlib/sys.qm`, `stdlib/ml.qm`, `stdlib/hdl.qm` and
  `stdlib/nano.qm` with deterministic helpers authored in Quantamania source. The temporary
  orchestration layer loads them in dependency order.
- Added `tests/field_libraries_scalar.qm` for the temporary frontend and
  `tests/field_libraries.qm` for native compile-and-run, wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **35/35 smoke tests passed, 22/22 native
  integration checks passed, exit code 0**.
- Boundaries: these are initial helpers, not complete domain stacks. `security` is buffer
  arithmetic, not cryptography; `sys` exposes no syscalls or `unsafe`; `ml` has no training
  or tensors; `hdl` is integer math, not simulation; `nano` is scalar unit math. There is
  still no module linker, package manager or visibility model.

## Increment: QIR v0.41 collection helpers

- Expanded `stdlib/collections.qm` with `count`, `sum`, `max`, `min`, `row_sum` and `trace`
  for dense numeric containers. The legacy top-level `collection_count` is preserved.
- Added `tests/semantic_collections.qm` (qualified calls accepted, wrong argument type
  rejected) and `tests/native_collections.qm` (output `3`, `8`, `4`, `1`, `8`, `5`), wired
  into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **36/36 smoke tests passed, 23/23 native
  integration checks passed, exit code 0**.
- Boundaries: dense numeric containers only; no generic collections, maps, sets, views,
  parallel algorithms, BLAS integration or GPU execution.

## Increment: QIR v0.42 import graph diagnostics

- The temporary orchestration layer now seeds the entry file into the import seen/active
  sets, tracks the active import chain and rejects cyclic or self imports with a clear
  `a -> b -> a` diagnostic. Duplicate imports remain suppressed.
- Added `tests/import_cycle_a.qm` and `tests/import_cycle_b.qm` fixtures plus a harness
  check for non-zero exit and the cycle diagnostic.
- Verification: `py -3 tests/run_tests.py` → **36/36 smoke tests passed, 23/23 native
  integration checks passed, exit code 0**, with the new import-cycle check passing.
- Boundaries: imports remain textual source inclusion in Python orchestration. There is no
  separate compilation unit, export table, module linker, package manager, visibility rule,
  namespace alias or incremental build graph.

## Increment: QIR v0.43 native exception handling

- Added `try`, `catch` and `throw` to the `.qm` lexer/parser, accepted `TRY` and `THROW` in
  QIR, added semantic checks for text-only throw expressions and mandatory catch blocks,
  and lowered the nodes to C++ `std::runtime_error` plus `try`/`catch` blocks.
- A catch binding is a scoped text message. `catch` may omit the binding.
- Added `tests/semantic_exceptions.qm` (accepted syntax, non-text throw rejection, missing
  catch rejection) and `tests/native_exceptions.qm` (output `8`, `negative value`,
  `generic catch` plus generated C++ marker assertions), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **37/37 smoke tests passed, 24/24 native
  integration checks passed, exit code 0**.
- Boundaries: native backend only; the bytecode VM does not execute `TRY`/`THROW`. There is
  no typed exception hierarchy, `finally`, rethrow, exception filter, exception object,
  ABI-safe cross-FFI exception propagation or `try`-with-resources.

## Increment: QIR v0.44 VM buffer parity

- Added byte buffer support to the bytecode VM: tagged `QuantamaniaVMBuffer` runtime values,
  `BUILD_BUFFER`, `BUFFER_APPEND`, `BUFFER_SLICE`, `BUFFER_XOR` and `BUFFER_EQUAL` opcodes,
  and VM handling for buffer reads, checked byte writes, `len()`, and `for ... in buffer`.
- Extended the bytecode verifier and EVIR stack-effect/lowering logic for buffer opcodes.
- Updated AST and QIR-driven bytecode selectors (`compiler/codegen.qm`, `compiler/ir.qm`) to
  lower `buffer`, `buffer_append`, `buffer_slice`, `buffer_xor` and `buffer_equal` calls to
  buffer opcodes when using a literal buffer constructor argument for `buffer(...)`.
- Added `tests/vm_buffer.qm` covering construction/indexing/assignment/len, iteration and
  builtin operations, runtime bounds diagnostics, byte-range write rejection and buffer_xor
  size mismatch diagnostics through the QIR-to-bytecode VM path.
- Verification: `py -3 tests/run_tests.py` ? **38/38 smoke tests passed, 24/24 native
  integration checks passed, exit code 0**.
- Boundaries: VM buffer support covers the existing byte-buffer subset; slices return copies.
  Exceptions, interfaces, dense vector/matrix runtime/indexing/iteration parity and OOP
  execution remain native-only or unimplemented in the VM as documented.


## Increment: QIR v0.45 VM exception parity

- Added bytecode/VM exception execution for the verified `try`/`catch`/`throw` subset:
  `SETUP_TRY`, `POP_TRY`, `THROW` opcodes, handler stack state in `compiler/vm.qm`, and
  cross-function/frame unwind that restores stack/frames/return addresses and delivers the
  text exception message to the catch target.
- Updated bytecode verifier and CFG handling for exception opcodes/edges, and extended
  EVIR stack-effect/lowering logic for the new control-flow behavior.
- Updated AST and QIR/flat bytecode generators (`compiler/codegen.qm`, `compiler/ir.qm`) to
  lower `TRY`/`THROW` statements for VM execution.
- Added `tests/vm_exceptions.qm` covering basic throw/catch, propagation across function
  calls, bare `catch`, nested try/catch, and unhandled-exception diagnostics through the
  QIR-to-bytecode VM path.
- Verification: `py -3 tests/run_tests.py` ? **39/39 smoke tests passed, 24/24 native
  integration checks passed, exit code 0**.
- Boundaries: text-only `throw` values, optional text catch binding, no typed exception
  hierarchy, `finally`, rethrow, exception objects/filters, or ABI-safe cross-FFI
  propagation. VM runtime diagnostics (bounds/type/operator errors, etc.) are not generally
  converted into catchable Quantamania exceptions. Interfaces, dense vector/matrix
  runtime/indexing/iteration and class/OOP execution remain outside full VM parity.

## Increment: QIR v0.46 expanded domain helper libraries

- Expanded `.qm` stdlib helper namespaces with additional deterministic primitives:
  `quantum` (kets/gates/normalization/fidelity helpers), `ml` (activations, norm/dot/mse/linear helpers),
  `hdl` (bit logic, mux, full-adder helpers, mask), `vfx` (color scale/luminance/saturate/smoothstep),
  `game` (distance_sq, lerp, range/multiplier helpers), `sys` (align/ring/page/bit helpers),
  `security` (buffer equality/checksum/zero/clamp helpers), `nano` (geometry/unit/IC-scale scalar helpers),
  and `collections` (mean/contains/dot/matrix_rows helpers).
- Added regressions: `tests/field_libraries_expanded_scalar.qm` (smoke) and
  `tests/field_libraries_expanded.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **40/40 smoke tests passed, 25/25 native
  integration checks passed, exit code 0**.
- Boundaries: these are initial helper libraries on the existing numeric/buffer substrate,
  not complete quantum simulators, ML training runtimes, HDL synthesis/verification, GPU
  backends, game/VFX engines, embedded RTOS/HAL, security/crypto systems, or IC/nano
  fabrication/simulation stacks.

## Increment: QIR v0.47 GPU, processor, and embedded helper libraries

- Added `.qm` stdlib helper namespaces: `gpu` (global/tile/warp/lane indexing, 2D/3D linearization,
  coalesced offset, shared-bank helpers), `processor` (PC/field/flag/encode helpers, add-with-carry, mux),
  and `embedded` (register bit ops/mask, peripheral offset, baud divisor, ring-buffer state, PWM helper).
- Added regressions: `tests/domain_v047_scalar.qm` (smoke) and `tests/domain_v047.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **41/41 smoke tests passed, 26/26 native
  integration checks passed, exit code 0**.
- Boundaries: deterministic helper libraries on the existing substrate, not a GPU backend/runtime,
  processor simulator/emulator/ISA implementation, or embedded RTOS/HAL/driver stack.

## Increment: QIR v0.48 additional domain helper primitives

- Expanded `gpu`, `processor`, `embedded`, and `nano` stdlib namespaces with additional deterministic
  helpers (group/work-item and stride helpers; alignment/sign-extend/branch/overflow helpers; ring
  advance, register field read, timer and duty helpers; resistance, RC, and feature-density helpers).
- Added regressions: `tests/domain_v048_scalar.qm` (smoke) and `tests/domain_v048.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **42/42 smoke tests passed, 27/27 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives on the existing substrate, not complete GPU/processor/embedded/IC
  runtimes, simulators, or toolchains; subject to existing subset limits and bootstrap/native
  numeric formatting differences in some integer-division cases.

## Increment: QIR v0.49 broader cross-domain helper primitives

- Expanded `math`, `ml`, `hdl`, `game`, `vfx`, `security`, `collections`, and `quantum` stdlib
  namespaces with additional deterministic helpers (scalar/vector math, ML metrics/thresholds,
  bit/combinational helpers, game timing/collision helpers, VFX color helpers, security byte
  helpers, collection aggregates, and bounded 2-state quantum helpers).
- Added regressions: `tests/domain_v049_scalar.qm` (smoke) and `tests/domain_v049.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **43/43 smoke tests passed, 28/28 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only, not complete domain stacks/runtimes/simulators/backends;
  subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.50 additional systems/math/ML/HDL/collections helpers

- Expanded `sys`, `math`, `ml`, `hdl`, and `collections` stdlib namespaces with additional
  deterministic helpers (align_down/is_aligned, inverse_lerp/step_edge/frac, clip/abs_error,
  nand/nor/xnor, product/index_of).
- Added regressions: `tests/domain_v050_scalar.qm` (smoke) and `tests/domain_v050.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **44/44 smoke tests passed, 29/29 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete runtime/OS/ISA/HDL/DSA stacks; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.51 additional VFX/game/nano/embedded/security helpers

- Expanded `vfx`, `game`, `nano`, `embedded`, and `security` stdlib namespaces with additional
  deterministic helpers (color clamp/lerp, scalar movement/liveness, electrical primitives,
  ADC/GPIO abstractions, byte/nibble helpers).
- Added regressions: `tests/domain_v051_scalar.qm` (smoke) and `tests/domain_v051.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **45/45 smoke tests passed, 30/30 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete engines/runtimes/simulators/HAL/security stacks;
  subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.52 additional math/sys/VFX/game/embedded/collections helpers

- Expanded `math`, `sys`, `vfx`, `game`, `embedded`, and `collections` stdlib namespaces with
  additional deterministic helpers (angle conversion/approx equality, byte-unit helpers, scalar
  color/brightness helpers, distance/dead checks, GPIO/duty helpers, count/search helpers).
- Added regressions: `tests/domain_v052_scalar.qm` (smoke) and `tests/domain_v052.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **46/46 smoke tests passed, 31/31 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains; subject to existing
  subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.53 additional ML/HDL/nano/GPU/game/security helpers

- Expanded `ml`, `hdl`, `nano`, `gpu`, `game`, and `security` stdlib namespaces with additional
  deterministic helpers (L1/max-error, majority/implies, energy/frequency/period, GPU thread/block
  helpers, speed/score helpers, byte/mask helpers).
- Added regressions: `tests/domain_v053_scalar.qm` (smoke) and `tests/domain_v053.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **47/47 smoke tests passed, 32/32 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.54 additional math/embedded/game/nano/HDL/security helpers

- Expanded `math`, `embedded`, `game`, `nano`, `hdl`, and `security` stdlib namespaces with
  additional deterministic helpers (cube/reciprocal/midpoint, mapping/saturation, XP/level,
  wavelength/resistivity, buffer/compare, byte-range/checksum helpers).
- Added regressions: `tests/domain_v054_scalar.qm` (smoke) and `tests/domain_v054.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **48/48 smoke tests passed, 33/33 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.55 additional math/sys/collections/VFX/game/nano/security helpers

- Expanded `math`, `sys`, `collections`, `vfx`, `game`, `nano`, and `security` stdlib namespaces with
  additional deterministic helpers (distance/near-zero, byte-unit/even-odd checks, vector empty/first/last
  helpers, scalar remap/progress, charge/conductance, printable ASCII check).
- Added regressions: `tests/domain_v055_scalar.qm` (smoke) and `tests/domain_v055.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **49/49 smoke tests passed, 34/34 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.56 additional math/sys/collections/game/nano/security/HDL helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, and `hdl` stdlib namespaces with
  additional deterministic helpers (lerp/clamp magnitude, byte conversions, min/max index, heal/direction,
  force/kinetic energy, ASCII digit/upper checks, numeric comparisons).
- Added regressions: `tests/domain_v056_scalar.qm` (smoke) and `tests/domain_v056.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **50/50 smoke tests passed, 35/35 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.57 additional math/sys/collections/game/nano/security/HDL helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, and `hdl` stdlib namespaces with
  additional deterministic helpers (square diff/wrap01, GB conversion, all-equal/any-zero, clamp health,
  momentum/potential energy, ASCII lower/space checks, LTE/GTE compares).
- Added regressions: `tests/domain_v057_scalar.qm` (smoke) and `tests/domain_v057.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **51/51 smoke tests passed, 36/36 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.58 additional math/sys/collections/game/nano/security/HDL/VFX helpers

- Expanded `math`, `sys`, `collections`, `game`, `nano`, `security`, `hdl`, and `vfx` stdlib namespaces with
  additional deterministic helpers (fma/inv lerp clamped, clamp number, sum/mean abs, reset cooldown,
  resistance/voltage divider, ASCII hex, half subtract, invert01).
- Added regressions: `tests/domain_v058_scalar.qm` (smoke) and `tests/domain_v058.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **52/52 smoke tests passed, 37/37 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.59 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (deadzone/lerp unclamped, min/max number, count nonzero/positive, work/power,
  ASCII control/upper-case conversion, compare-ne, ADC voltage, critical-hit check).
- Added regressions: `tests/domain_v059_scalar.qm` (smoke) and `tests/domain_v059.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **53/53 smoke tests passed, 38/38 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.60 additional math/sys/collections/nano/security/HDL/embedded/VFX helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `vfx` stdlib namespaces with
  additional deterministic helpers (smoothstep01/step01, saturating sub, clamp value, pressure/acceleration,
  ASCII alnum, increment mod, timer prescaler, mix clamped).
- Added regressions: `tests/domain_v060_scalar.qm` (smoke) and `tests/domain_v060.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **54/54 smoke tests passed, 39/39 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.61 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (hypot_sq/copy_sign, wrap index, all-positive/none-zero, ohmic power,
  ASCII lower conversion, decrement mod, PWM period ticks, XP progress).
- Added regressions: `tests/domain_v061_scalar.qm` (smoke) and `tests/domain_v061.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **55/55 smoke tests passed, 40/40 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.62 additional math/sys/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (average2/clamp01, number in-range, ohmic power IR, ASCII punctuation,
  clamp logic, watchdog reload, level-up check).
- Added regressions: `tests/domain_v062_scalar.qm` (smoke) and `tests/domain_v062.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **56/56 smoke tests passed, 41/41 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.63 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (delta/average3, positive/negative checks, count-negative, capacitive energy,
  ASCII whitespace, invert bus, ADC from voltage, xp-to-next with integer remainder semantics).
- Added regressions: `tests/domain_v063_scalar.qm` (smoke) and `tests/domain_v063.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **57/57 smoke tests passed, 42/42 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.64 additional math/collections/nano/game helpers

- Expanded `math`, `collections`, `nano`, and `game` stdlib namespaces with additional deterministic helpers
  (fraction, count-zero, inductive energy, damage-after-armor); regression also exercises existing verified helpers.
- Added regressions: `tests/domain_v064_scalar.qm` (smoke) and `tests/domain_v064.qm` (native),
  wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **58/58 smoke tests passed, 43/43 native
  integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to
  existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.65 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (sum3, signum, any-negative, voltage divider, ASCII graphic, zero bus,
  percent-from-duty, heal-clamped).
- Added regressions: `tests/domain_v065_scalar.qm` (smoke) and `tests/domain_v065.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **59/59 smoke tests passed, 44/44 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.66 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (product3, is-nonzero, all-negative, current divider, ASCII blank, is-high,
  duty-from-percent, shield-after-hit).
- Added regressions: `tests/domain_v066_scalar.qm` (smoke) and `tests/domain_v066.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **60/60 smoke tests passed, 45/45 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.67 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (inverse01, clamp_int, any-positive, resistance parallel, ASCII visible, is-low, adc-to-percent, mana-after-cast).
- Added regressions: `tests/domain_v067_scalar.qm` (smoke) and `tests/domain_v067.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **61/61 smoke tests passed, 46/46 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.68 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (saturate01, abs_int, has-zero, power watts, ASCII separator, toggle bit, rpm-from-hz, cooldown-ready).
- Added regressions: `tests/domain_v068_scalar.qm` (smoke) and `tests/domain_v068.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **62/62 smoke tests passed, 47/47 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.69 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (negate, abs_number, count-above, power-kw, ASCII hex digit, set-bit, voltage-divider-ratio, has-mana).
- Added regressions: `tests/domain_v069_scalar.qm` (smoke) and `tests/domain_v069.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **63/63 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.70 additional math/sys/collections/nano/security/HDL/embedded/game helpers

- Expanded `math`, `sys`, `collections`, `nano`, `security`, `hdl`, `embedded`, and `game` stdlib namespaces with
  additional deterministic helpers (clamp_real, is_between, count_below, energy_joules, ASCII octdigit, clear_bit, duty_cycle, can_afford).
- Added regressions: `tests/domain_v070_scalar.qm` (smoke) and `tests/domain_v070.qm` (native), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **64/64 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: helper primitives only; not complete domain stacks/toolchains/runtimes; subject to existing subset limits and bootstrap/native numeric formatting differences.

## Increment: QIR v0.71 VM dense numeric parity first slice

- Added `BUILD_VECTOR`/`BUILD_MATRIX` opcodes, bytecode verifier/EVIR support, and VM runtime wrappers/dispatch for vector/matrix literals, `len`, indexing/nested assignment, iteration, supported arithmetic, and `EQ/NE` with runtime diagnostics.
- Mirrored `vector([...])`/`matrix([[...], ...])` literal lowering in `compiler/codegen.qm`, `QuantamaniaQIRInstructionSelector`, and `QuantamaniaQIRFlatInstructionSelector`; EVIR handles build opcodes.
- Added regression: `tests/vm_vector_matrix_parity.qm` (smoke), wired into `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: first VM dense-numeric slice only; not full VM parity (no VM OOP/interfaces/object model, no broad backend parity claim), not complete domain stacks/toolchains/runtimes.

## Increment: QIR v0.72 VM dense numeric constructor parity extension

- Added `VEC_FROM_ARRAY`/`MAT_FROM_ARRAY` opcodes and VM/codegen/IR/EVIR support for non-literal `vector(array)` and `matrix(array)` constructors in the bytecode/VM path, with numeric/shape diagnostics.
- Extended `tests/vm_vector_matrix_parity.qm` with a non-literal array-variable constructor case.
- Verification: `py -3 tests/run_tests.py` → **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: VM/bytecode extension only; native C++ codegen still requires literal array arguments for `vector()`/`matrix()`. Not full VM parity, not whole-language completion.

## Increment: QIR v0.73 native vector constructor from array variable

- Added `qm_to_vector`/`qm_to_matrix` helpers in `compiler/cpp_codegen.qm` and allowed non-literal single-arg `vector(x)`/`matrix(x)` lowering to those helpers in the native backend.
- Added `tests/native_vector_matrix_from_array.qm` and native integration check in `tests/run_tests.py`.
- Verification: `py -3 tests/run_tests.py` → **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: verified native case is `vector(arr)` from integer array variable; non-literal native `matrix(x)` remains bounded by existing native array typing. Not full VM/native parity, not whole-language completion.

## Increment: QIR v0.74 VM vector/matrix print formatting parity

- `compiler/vm.qm`: `PRINT` formats `QuantamaniaVMVector`/`QuantamaniaVMMatrix` via `format_vm_value`, improving VM/native display parity.
- Verification: `py -3 tests/run_tests.py` → **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: formatting parity improvement only; not full VM/native parity, not whole-language completion.

## Increment: QIR v0.75 native nested array literals and matrix from array variable

- `compiler/cpp_codegen.qm`: supports nested integer array literals in general ARRAY lowering and non-literal `matrix(x)` via `qm_to_matrix`.
- Updated `tests/native_vector_matrix_from_array.qm` and native integration check to cover `matrix(rows)` from variable.
- Verification: `py -3 tests/run_tests.py` → **65/65 smoke tests passed, 50/50 native integration checks passed, exit code 0**.
- Boundaries: native nested array literal support currently integer/numeric-literal focused; not full VM/native parity, not whole-language completion.

## Increment: QIR v0.76 assert statement

- Added `assert` lexing/parsing/semantic support and lowering in both bytecode selectors (`compiler/codegen.qm`, `compiler/ir.qm`) via `JUMP_IF_FALSE` + `THROW`.
- Native C++ backend lowers `assert` to `std::runtime_error("Assertion failed")`; bootstrap translation uses a checked runtime failure rather than Python optimizable `assert`.
- Added `tests/assert_statement.qm` and wired smoke plus native harness checks.
- Verification: `py -3 tests/run_tests.py` → **66/66 smoke tests passed, 51/51 native integration checks passed, exit code 0**.
- Boundaries: fixed text message only; no typed assertion objects, optional messages, or broadened exception model; not whole-language completion.

## Increment: QIR v0.77 break and continue

- Added `break`/`continue` lexing/parsing and loop-depth semantic validation (rejected outside loops).
- Bytecode generators now keep per-loop break/continue jump lists and patch them in AST, QIR tree, and flat QIR selectors.
- Native C++ backend emits `break;`/`continue;`; added smoke, VM parity, semantic, and native regressions.
- Verification: `py -3 tests/run_tests.py` → **69/69 smoke tests passed, 52/52 native integration checks passed, exit code 0**.
- Boundaries: innermost loop only, no labeled variants; native `set x = x + 1` re-assignment remains a separate backend limitation; not whole-language completion.

## Increment: QIR v0.78 native re-assignment / mutable state

- Semantic analysis now converts `set` to `ASSIGN` when the target name already exists in lexical scope, with assignment type checks.
- Native C++ emits `x = ...;` for re-assignment instead of `auto x = ...;`, enabling mutable counters/accumulators in loops.
- Updated `tests/loop_control.qm` native integration check and `tests/semantic_loop_control.qm` re-assignment acceptance check.
- Verification: `py -3 tests/run_tests.py` → **69/69 smoke tests passed, 52/52 native integration checks passed, exit code 0**.
- Boundaries: nearest existing binding is assigned; `set`-based shadowing removed; no explicit shadowing syntax; not whole-language completion.

## Increment: QIR v0.79 elif chains

- Added `elif` keyword and parser support; chained branches become nested `IF` AST nodes with an optional trailing `else`.
- Reused existing semantic/QIR/bytecode/native `IF` handling; no new opcodes or runtime behavior.
- Added `tests/elif_statement.qm` and `tests/vm_elif.qm` plus native harness check.
- Verification: `py -3 tests/run_tests.py` → **71/71 smoke tests passed, 53/53 native integration checks passed, exit code 0**.
- Boundaries: syntactic sugar for nested `if`/`else`; native emits `else { if ... }`; not whole-language completion.

## Increment: QIR v0.80 numeric range loops

- `for i in a to b` now parses in the compiled language (not only the Python bootstrap path) as a `FOR` node with start, end, and body children.
- Semantic analysis requires numeric start/end expressions and defines the loop variable as `number`; body verification uses the new child order.
- AST bytecode, QIR tree selector, and QIR flat selector lower ranges to existing `STORE`/`LOAD_NAME`/`LE`/`JUMP_IF_FALSE`/`ADD`/`JUMP` instructions; `continue` jumps to the increment block and `break` to the loop exit.
- Native C++ emits inclusive integer `for (long long i = start; i <= (end); ++i)` loops with the loop variable restored after the body.
- Added `tests/range_loop.qm`, `tests/vm_range_loop.qm`, and `tests/semantic_range_loop.qm` plus a native harness check.
- Verification: `py -3 tests/run_tests.py` → **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.
- Boundaries: integer ranges only; no step form or reversed-range normalization; no new opcode, runtime type, or domain stack.

## Increment: QIR v0.81 native range-bound hoisting

- Native C++ codegen emits a `const long long __qm_internal_range_end_N` local before numeric range loops and compares against it each iteration.
- Bytecode VM already cached the end expression in a temporary; both backends now share that behavior.
- Updated the existing native range-loop harness assertion to check the hoisted local and generated loop header.
- Verification target: `py -3 tests/run_tests.py` → **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.82 compile-time comparison folding

- `QuantamaniaQIROptimizer` folds two-child integer literal comparisons (`==`, `!=`, `<`, `>`, `<=`, `>=`) into `BOOLEAN` QIR nodes.
- Existing safeguards still reject names, calls, division, and non-literal operands; arithmetic folding remains limited to `+`, `-`, `*`.
- Extended `tests/qir_tests.qm` with folded true/false and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.83 compile-time unary negation folding

- `QuantamaniaQIROptimizer` folds `UNARY "-" -> NUMBER` patterns into signed `NUMBER` QIR nodes.
- Names, calls, division, and non-literal operands remain untouched; comparison and arithmetic folding are unchanged.
- Extended `tests/qir_tests.qm` with a folded negative integer literal and structural-verification check.
- Verification target: `py -3 tests/run_tests.py` → **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.84 compile-time boolean negation folding

- `QuantamaniaQIROptimizer` folds `UNARY "not" -> BOOLEAN` patterns into the opposite boolean `BOOLEAN` QIR node.
- Names, calls, division, and non-literal operands remain untouched; other folding paths are unchanged.
- Extended `tests/qir_tests.qm` with a folded `not true` literal and structural-verification check.
- Verification target: `py -3 tests/run_tests.py` → **74/74 smoke tests passed, 54/54 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.85 logical and/or operators

- Added `and` and `or` as word operators with precedence below comparisons (`or` < `and` < comparisons).
- Semantic analysis accepts boolean operands only and reports `requires boolean operands` otherwise.
- Added bytecode `AND` / `OR` opcodes with VM execution and verifier stack effects.
- QIR tree and flat selectors emit the new opcodes; native C++ emits `&&` and `||`.
- Verification target: `py -3 tests/run_tests.py` → **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.
- Boundaries: boolean operands only; bytecode evaluates both operands, so no short-circuit guarantee.

## Increment: QIR v0.86 boolean and/or literal folding

- `QuantamaniaQIROptimizer` folds `BOOLEAN and BOOLEAN` and `BOOLEAN or BOOLEAN` literal patterns into one `BOOLEAN` node.
- Names, calls, comparisons with runtime operands, and non-literal logical expressions remain untouched.
- Extended `tests/qir_tests.qm` with folded boolean operator and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.87 literal string concatenation folding

- `QuantamaniaQIROptimizer` folds `STRING "+" STRING` literal patterns into one `STRING` node.
- Names, calls, mixed types, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with a joined literal and structural-verification check.
- Verification target: `py -3 tests/run_tests.py` → **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.88 bounded integer exponent folding

- `QuantamaniaQIROptimizer` folds integer `^` literals when base <= 1000 and exponent <= 16.
- `2 ^ 10` becomes NUMBER `1024`; larger exponents, negative bases, names, and calls remain untouched.
- Extended `tests/qir_tests.qm` with a bounded-power and structural-verification check.
- Verification target: `py -3 tests/run_tests.py` → **77/77 smoke tests passed, 55/55 native integration checks passed, exit code 0**.
- Boundaries: bounded compile-time arithmetic only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.89 membership operator

- Added `in` as a comparison-level operator at parse time; `for x in ...` loop syntax is unchanged.
- Semantic analysis accepts `text in text` and scalar-in-array/vector/matrix; other right operand types are rejected.
- Added bytecode `CONTAINS` opcode with VM execution and verifier stack effects.
- QIR tree and flat selectors emit `CONTAINS`; native C++ emits text/collection helper calls.
- Verification target: `py -3 tests/run_tests.py` → **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.
- Boundaries: no set/map membership, no pattern matching, no custom containment protocol.

## Increment: QIR v0.90 literal string equality folding

- `QuantamaniaQIROptimizer` folds literal string `==` and `!=` patterns into `BOOLEAN` nodes.
- Names, calls, mixed types, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with equality/inequality and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.91 literal boolean equality folding

- `QuantamaniaQIROptimizer` folds literal boolean `==` and `!=` patterns into `BOOLEAN` nodes.
- Names, calls, mixed types, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with boolean equality/inequality and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **80/80 smoke tests passed, 56/56 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.92 boolean xor operator

- Added `xor` as a word operator with precedence between `or` and `and`.
- Semantic analysis accepts boolean operands only and returns `boolean`.
- Added bytecode `XOR_BOOL` opcode with VM execution and verifier stack effects.
- QIR tree and flat selectors emit `XOR_BOOL`; native C++ emits `!=` for booleans.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: no numeric bitwise xor and no `^` bitwise reinterpretation.

## Increment: QIR v0.93 literal membership folding

- `QuantamaniaQIROptimizer` folds `STRING in STRING` and scalar-in-literal-array patterns into BOOLEAN nodes.
- Array folding is bounded to 1-16 homogeneous literal elements; names, calls, and mixed kinds remain untouched.
- Extended `tests/qir_tests.qm` with membership folding and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.94 literal boolean xor folding

- `QuantamaniaQIROptimizer` folds `BOOLEAN xor BOOLEAN` literal patterns into one BOOLEAN node.
- Names, calls, non-boolean operands, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with xor folding and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.95 literal text ordering folding

- `QuantamaniaQIROptimizer` folds literal text `<`, `>`, `<=`, and `>=` into BOOLEAN nodes.
- Comparison follows the host lexicographic string order already used by the runtime paths.
- Names, calls, mixed types, and runtime-dependent operands remain untouched.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: no locale-aware collation; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.96 bounded literal array length folding

- `QuantamaniaQIROptimizer` folds `len([literal, ...])` to a NUMBER when the array has 1-16 scalar literal elements.
- Names, user calls, nested collections, and larger arrays remain untouched.
- Extended `tests/qir_tests.qm` with literal length folding and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.97 literal string length folding

- `QuantamaniaQIROptimizer` folds `len("...")` literal string calls into NUMBER nodes.
- Names, calls, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with string-length folding and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.98 empty literal array folding

- `QuantamaniaQIROptimizer` folds `len([])` to NUMBER 0 and scalar-literal `in []` to BOOLEAN false.
- Bounded to literal forms only; names, calls, and runtime-dependent operands remain untouched.
- Extended `tests/qir_tests.qm` with empty-array folding and structural-verification checks.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: compiler optimization only; no new syntax, opcode, runtime service, or performance guarantee.

## Increment: QIR v0.99 empty-string fold hardening

- Added qir_tests regression for empty-string concatenation folding/verification.
- Verification target: `py -3 tests/run_tests.py` → **81/81 smoke tests passed, 57/57 native integration checks passed, exit code 0**.
- Boundaries: test-hardening increment only; no new syntax, opcode, runtime service, or whole-language completion claim.

## Increment: QIR v0.100 optional numeric range step

- Added `for i in start to end step value:` with inclusive bounds, positive/negative numeric steps, static rejection of literal zero, and a runtime zero-step diagnostic.
- Added `tests/range_step.qm`, `tests/vm_range_step.qm` and `tests/semantic_range_step.qm`; native regression verifies emitted cached step and direction-safe loop condition.
- Verification target: `py -3 tests/run_tests.py` → **84/84 smoke tests passed, 58/58 native integration checks passed, exit code 0**.
- Boundaries: loop-syntax increment only; no modules, generics, memory model, GPU/WASM/AI/game-engine stack, or whole-language completion claim.

## Increment: QIR v0.101 compound assignment operators

- Added `+=`, `-=`, `*=`, `/=` and `%=` for named variables and indexed lvalues.
- Semantic analysis rejects undefined targets and incompatible operand types; bytecode paths use a temporary for indexed read-modify-write.
- Added `tests/compound_assignment.qm`, `tests/vm_compound_assignment.qm` and `tests/semantic_compound_assignment.qm`; native regression checks emitted C++ compound operators.
- Verification target: `py -3 tests/run_tests.py` → **87/87 smoke tests passed, 59/59 native integration checks passed, exit code 0**.
- Boundaries: syntax increment only; no modules, generics, memory model, GPU/WASM/AI/game-engine stack, or whole-language completion claim.

## Increment: QIR v0.102 negated membership (`not in`)

- Added `value not in collection_or_text` as a real word operator at the same precedence as `in`.
- Semantic analysis applies the same text/collection membership rules to `in` and `not in`.
- Bytecode/VM and QIR tree/flat paths lower membership to `CONTAINS` followed by `NOT`; native C++ wraps the generated membership helper with `!`.
- Added `tests/not_in_operator.qm`, `tests/semantic_not_in.qm` and `tests/vm_not_in.qm`; native regression checks emitted negated `qm_collection_contains`/`qm_text_contains` calls.
- Verification target: `py -3 tests/run_tests.py` → **90/90 smoke tests passed, 60/60 native integration checks passed, exit code 0**.
- Boundaries: syntax increment only; no modules, generics, memory model, GPU/WASM/AI/game-engine stack, or whole-language completion claim.

## Increment: QIR v0.103 VFX color compositing helpers

- Added per-channel and vector color compositing helpers: `vfx.overlay_channel`, `vfx.overlay`, `vfx.screen_channel`, `vfx.screen_blend`, `vfx.alpha_channel` and `vfx.alpha_blend`.
- Overlay and screen blends clamp channel results through `vfx.saturate`; alpha blend clamps the blend factor before interpolation.
- Added `tests/vfx_color_channels.qm` for scalar helper output and `tests/native_vfx_color_compositing.qm` for native vector color output.
- Verification target: `py -3 tests/run_tests.py` → **91/91 smoke tests passed, 61/61 native integration checks passed, exit code 0**.
- Boundaries: deterministic color-math helpers only; not a renderer, compositor, asset pipeline, GPU executor or complete VFX stack.

## Increment: QIR v0.104 game motion and collision helpers

- Added `game.accelerate`, `game.velocity_after_drag` and `game.speed_after_friction` for bounded vector/scalar motion updates.
- Added `game.point_in_circle`, `game.circle_overlap` and `game.rect_contains` for simple collision predicates.
- Added `tests/game_motion_helpers.qm` for scalar and predicate output and `tests/native_game_motion.qm` for native vector motion output.
- Verification target: `py -3 tests/run_tests.py` → **92/92 smoke tests passed, 62/62 native integration checks passed, exit code 0**.
- Boundaries: deterministic helper functions only; not a physics engine, broad-phase collision system, ECS, renderer or complete game engine.

## Increment: QIR v0.105 ML metrics and optimizer primitives

- Added `ml.accuracy`, `ml.precision`, `ml.recall` and `ml.f1_score` with non-positive denominator guards returning `0.0`.
- Added `ml.gradient_step` for a bounded single-weight gradient update.
- Added `ml.huber_loss` with quadratic and linear branches split at `abs(delta)`.
- Added `tests/ml_metrics_optimizer.qm` covering scalar metrics, the optimizer step and both Huber branches through the bootstrap and native C++ backend.
- Verification target: `py -3 tests/run_tests.py` → **93/93 smoke tests passed, 63/63 native integration checks passed, exit code 0**.
- Boundaries: deterministic scalar helpers only; no tensors, autodiff engine, training loop, model runtime or complete ML stack.

## Increment: QIR v0.106 quantum measurement and gate helpers

- Added `quantum.prob_from_amplitudes` and `quantum.measurement_probability` (returns `0.0` when total is non-positive).
- Added `quantum.bloch_vector`, `quantum.pauli_y`, `quantum.rotation_y` (std::cos/std::sin FFI, normalized -0 for zero angle) and `quantum.cnot()`.
- Added `tests/quantum_measurement_helpers.qm` and `tests/native_quantum_gates.qm` covering scalar measurement helpers and native vector/matrix gate behavior.
- Verification target: `py -3 tests/run_tests.py` → **94/94 smoke tests passed, 64/64 native integration checks passed, exit code 0**.
- Boundaries: deterministic helper slice only; no complex state simulator, multi-qubit runtime, measurement/collapse engine, noise model, or quantum hardware stack.

## Increment: QIR v0.107 GPU dispatch and memory-budget helpers

- Added `gpu.is_active_thread`, `gpu.required_threads`, `gpu.shared_mem_bytes`, `gpu.tile_linear` and `gpu.occupancy_percent`.
- Budget helpers return `0`/`0.0` for non-positive capacities; `tile_linear` reuses the existing row-major indexing convention.
- Added `tests/gpu_dispatch_helpers.qm` covering the scalar helpers through both the bootstrap and native C++ backend.
- Verification target: `py -3 tests/run_tests.py` → **95/95 smoke tests passed, 65/65 native integration checks passed, exit code 0**.
- Boundaries: deterministic indexing/budget math only; no GPU runtime, device memory allocator, kernel launcher, scheduler, shader compiler, or hardware backend.

## Increment: QIR v0.108 processor flags and HDL bus helpers

- Added `processor.carry_flag` and `processor.borrow_flag` for byte-level carry/borrow checks.
- Added `hdl.bus_mask(bits)` for building a low-bit mask, returning `0` for non-positive widths.
- Added `tests/processor_hdl_logic.qm`, which also re-checks existing NAND/NOR/XNOR, majority, half-adder and logic-gate helpers.
- Verification target: `py -3 tests/run_tests.py` → **96/96 smoke tests passed, 66/66 native integration checks passed, exit code 0**.
- Boundaries: deterministic scalar helpers only; no CPU core, ISA emulator, HDL simulator, synthesis flow, or hardware design toolchain.

## Increment: QIR v0.109 ML loss and similarity helpers

- Added `ml.hinge_loss(prediction, target, margin)` with a non-negative clamp.
- Added `ml.cosine_similarity`, `ml.euclidean_distance`, `ml.manhattan_distance` and `ml.normalize_vector`.
- Zero-norm guards return `0.0` for cosine similarity and the unchanged vector for normalization.
- Added `tests/ml_loss_scalar.qm` for scalar smoke coverage and `tests/native_ml_similarity.qm` for native vector output.
- Verification target: `py -3 tests/run_tests.py` → **97/97 smoke tests passed, 67/67 native integration checks passed, exit code 0**.
- Boundaries: deterministic numeric helpers only; no autodiff, tensors, model runtime, embedding store, or complete ML/AI stack.

## Increment: QIR v0.110 break/continue loop control flow

- Verified `break` and `continue` across parser, semantic loop-depth checks, QIR lowering/jump patching, bytecode VM and native C++ generation.
- Added `tests/break_continue.qm` (smoke) and `tests/native_break_continue.qm` (native) covering continue-skip and break-exit in while and range-for loops.
- Verification target: `py -3 tests/run_tests.py` → **98/98 smoke tests passed, 68/68 native integration checks passed, exit code 0**.
- Boundaries: existing loop forms only; no labeled break/continue, no switch/match, no generalized control-flow graph changes.

## Increment: QIR v0.111 elif chains and collection/repeat loop control flow

- Verified `elif` chains through parser, semantic analysis, QIR lowering and native C++ generation, including fallthrough to `else`.
- Verified `break` and `continue` in collection `for` loops and `repeat` loops, extending v0.110 while/range coverage.
- Added `tests/control_flow_elif_loops.qm` (smoke) and `tests/native_control_flow_elif_loops.qm` (native) covering branch selection plus break/continue behavior.
- Verification target: `py -3 tests/run_tests.py` → **99/99 smoke tests passed, 69/69 native integration checks passed, exit code 0**.
- Boundaries: existing branch/loop forms only; no match/switch, labeled break/continue, or generalized control-flow graph changes.

## Increment: QIR v0.112 integer bitwise and shift operators

- Added `&`, `|`, `<<`, `>>` binary operators and unary `~` for integer-valued operands.
- Precedence: comparisons < `|` < `&` < shifts < additive < multiplicative < power.
- Semantic analysis rejects real/complex operands for bitwise operators; the VM rejects non-integer operands and negative shift counts.
- Native C++ emits direct `&`/`|`/`~` expressions and guarded `qm_shift_left`/`qm_shift_right` helpers.
- Added `tests/bitwise_ops.qm` (smoke) and `tests/native_bitwise_ops.qm` (native) covering masks, or-shift-invert, precedence and non-negative shifts.
- Verification target: `py -3 tests/run_tests.py` → **100/100 smoke tests passed, 70/70 native integration checks passed, exit code 0**.
- Boundaries: integer bitwise semantics only; no fixed-width integer types, overflow/UB contracts, or bitwise support for real/complex values.

## Increment: QIR v0.113 compound bitwise assignments

- Added `&=`, `|=`, `<<=` and `>>=` for named variables, object fields, array elements and buffer elements.
- Lexer scans `<<=`/`>>=` as three-character operators; existing two-character operators are unchanged.
- VM lowering reuses the v0.112 integer bitwise/shift opcodes; native C++ emits guarded shift helpers for shift-assignment forms.
- Added `tests/compound_bitwise_assign.qm` (smoke) and `tests/native_compound_bitwise_assign.qm` (native, including buffers).
- Verification target: `py -3 tests/run_tests.py` → **101/101 smoke tests passed, 71/71 native integration checks passed, exit code 0**.
- Boundaries: integer targets only; no real/complex bitwise assignment and no fixed-width overflow contract.

## Increment: QIR v0.114 bitwise XOR operator and compound assignment

- Added `bxor` as an integer bitwise XOR word operator and `bxor=` as its compound assignment form.
- `bxor` precedence sits between `|` and `&`; `^` remains the exponentiation operator.
- Added `BIT_XOR` bytecode opcode with VM execution and native C++ XOR/`^=` emission.
- Added `tests/bitwise_xor_ops.qm` (smoke) and `tests/native_bitwise_xor_ops.qm` (native, including buffers).
- Verification target: `py -3 tests/run_tests.py` → **102/102 smoke tests passed, 72/72 native integration checks passed, exit code 0**.
- Boundaries: integer XOR only; no fixed-width integer type or overflow contract is claimed.

## Increment: QIR v0.115 processor bit helpers

- Added `processor.rotate_left8(value, count)`, `processor.rotate_right8(value, count)`, `processor.reverse_bits8(value)` and `processor.popcount8(value)`.
- Added `tests/processor_bit_helpers.qm` (smoke) and `tests/native_processor_bit_helpers.qm` (native).
- Verification target: `py -3 tests/run_tests.py` → **103/103 smoke tests passed, 73/73 native integration checks passed, exit code 0**.
- Boundaries: byte-oriented helper math for non-negative counts; no fixed-width integer type or ISA simulation is claimed.

## Increment: QIR v0.116 processor nibble/bit-position helpers

- Added `processor.swap_nibbles8(value)`, `processor.parity8(value)`, `processor.leading_zeros8(value)` and `processor.trailing_zeros8(value)`.
- Added `tests/processor_bit_helpers2.qm` (smoke) and `tests/native_processor_bit_helpers2.qm` (native).
- Verification target: `py -3 tests/run_tests.py` → **104/104 smoke tests passed, 74/74 native integration checks passed, exit code 0**.
- Boundaries: byte-oriented helper math for non-negative values; no fixed-width integer type or ISA simulation is claimed.

## Increment: QIR v0.117 quantum measurement statistics helpers

- Added `quantum.expectation_z(p0, p1)`, `quantum.purity2(p0)`, `quantum.visibility(max_count, min_count)` and `quantum.estimated_counts(total, probability)` to `stdlib/quantum.qm`.
- Added `tests/quantum_statistics_helpers.qm` (smoke) and `tests/native_quantum_statistics_helpers.qm` (native) covering canonical values and zero/total boundaries.
- Verification target: `py -3 tests/run_tests.py` → **105/105 smoke tests passed, 75/75 native integration checks passed, exit code 0**.
- Boundaries: deterministic scalar probability statistics only; no full quantum simulator, sampling/measurement engine, noise model, complex state vector, or quantum hardware stack is claimed.

## Increment: QIR v0.118 GPU tiling/offset/bank/occupancy helpers

- Added `gpu.tile_end_exclusive(tile_id, tile_size, total)`, `gpu.linear_byte_offset(x, y, width, bytes_per_element)`, `gpu.shared_bank_stride(width, bank_count)` and `gpu.occupancy_fraction(active_warps, max_warps)` to `stdlib/gpu.qm`.
- Extended `tests/gpu_dispatch_helpers.qm` (smoke and native) with canonical values and non-positive size boundaries.
- Verification target: `py -3 tests/run_tests.py` → **105/105 smoke tests passed, 75/75 native integration checks passed, exit code 0**.
- This release increment also packages the v0.117 quantum statistics helpers.
- Boundaries: deterministic CPU-side dispatch/index math only; no GPU runtime, device allocator, kernel launcher, shader compiler or hardware backend is claimed.

## Increment: QIR v0.119 game direction/distance/tolerance helpers

- Added `game.direction1d(current, target)`, `game.manhattan_distance2d(ax, ay, bx, by)`, `game.chebyshev_distance2d(ax, ay, bx, by)` and `game.within_tolerance(a, b, tolerance)` to `stdlib/game.qm`.
- Added `tests/game_grid_helpers.qm` (smoke) and `tests/native_game_grid_helpers.qm` (native).
- Verification target: `py -3 tests/run_tests.py` → **106/106 smoke tests passed, 76/76 native integration checks passed, exit code 0**.
- Boundaries: deterministic scalar game math only; no game engine, physics solver, renderer, audio engine or asset pipeline is claimed.


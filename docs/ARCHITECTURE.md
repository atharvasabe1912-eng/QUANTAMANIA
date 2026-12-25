# Quantamania compiler architecture

Implemented execution path:

`source text → lexer → token stream → statement parser → AST → semantic analysis → bytecode generator → stack VM`

Compiler algorithms are authored in `compiler/*.qm`. `bootstrap/quantamania_bootstrap.py` is a temporary syntax bridge used to execute `.qm` files; it is not the compiler implementation.

## AST/parser

The parser is recursive descent with precedence climbing for expressions. It uses each token's source line and column to determine indentation-based block boundaries. It constructs explicit AST nodes for declarations, assignments, print, expressions, if/else, while, for, repeat, functions, parameters, classes, methods, returns, arrays, calls, member access and indexing.

## Semantic analysis

The semantic pass traverses the AST and uses nested symbol scopes. It checks duplicate declarations, undefined names, parameter visibility, direct function names, basic type compatibility, index types and known non-iterable loop values. Flexible/unknown types are accepted where inference is not yet available; this is not a complete static type system.

## Bytecode and VM

The executable subset includes constants, variable loads/stores, `BUILD_ARRAY`, `ARRAY_GET`, `ARRAY_SET`, `ARRAY_LEN`, `ITER_INIT`/`ITER_NEXT`, `REPEAT_INIT`/`REPEAT_NEXT`, arithmetic, comparisons, unary operators, print, jumps, conditional jumps, calls, returns and halt. The VM maintains an operand stack, global memory and per-call local frames. Loop temporaries are frame-local to support nesting and function calls. `ARRAY_SET` validates the array and integral index, normalizes negative indexes, checks bounds and mutates the referenced array in place.

Array reads support arrays and text. Indexed writes mutate arrays only; text is immutable. Because the bootstrap currently represents arrays as host lists, aliases and function parameters observe the same in-place mutation. The VM does not yet define a standalone native object or memory representation.

## Current execution boundary

General array mutation APIs, class construction/method dispatch, native backends and advanced runtime facilities remain outside the verified subset. See `STATUS.md` for the exact feature boundary.

## Native C++20 backend (initial supported subset)

`QuantamaniaCppGenerator` in `compiler/cpp_codegen.qm` consumes the same parser AST after semantic validation and emits C++20 source. The supported subset includes scalar literals and expressions, named variable declarations/assignments, direct named function calls, `if/else`, `while`, print and return. Unsupported nodes fail with explicit backend diagnostics. The backend currently emits C++ source; the temporary `quantc.py`/bootstrap bridge writes the file and invokes `g++`/`clang++`. Parsing, semantic analysis and C++ generation remain in `.qm`; Python is orchestration/bootstrap only.

This is not yet a complete language transpiler. Array and loop lowering beyond `while`, full OOP lowering, a stable ABI, native runtime, security library and GPU backend remain future work.


## QIR v0.1 (implemented)

The frontend now lowers the validated AST into a target-independent structural
QIR stream before bytecode execution. Each node is represented by paired
`BEGIN_NODE` / `END_NODE` records carrying node kind, value, child count,
source line/column, nesting depth, and a conservative static type tag. The
QIR verifier checks balanced nesting and depth consistency. Both the `.qm`
frontend driver and the temporary native-build bootstrap invoke this pass.

This is a structural IR foundation, not yet an executable SSA/data-flow IR:
control-flow blocks, typed virtual registers, explicit branch targets, and
backend consumption of QIR remain future work. The current bytecode and C++20
backends still consume the AST directly after QIR validation.

### QIR inspection output

The native CLI supports `--emit-qir <path>` to write the verified QIR stream
for inspection and regression debugging. The dump begins with a version header
and then records each node's opcode, kind, escaped value, child count, source
location, nesting depth, and conservative result type. This is a diagnostic
serialization format for QIR v0.1, not a stable cross-version interchange ABI.

## QIR pipeline status (v0.3 increment)

The frontend now lowers the parser AST into source-mapped structural QIR, verifies it, applies conservative constant folding, and reconstructs an AST from the optimized QIR. Both bytecode generation and native C++ generation receive this reconstructed tree. This makes optimized QIR authoritative for downstream compilation while preserving existing backend interfaces during migration.

The next architectural step is direct QIR instruction selection for bytecode and native targets, removing the compatibility reconstruction layer. Until that work is complete, QIR is an authoritative optimized representation but backends still consume the AST-shaped compatibility view.

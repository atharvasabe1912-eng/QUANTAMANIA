# Quantamania language specification — Phase 1 working subset

This document describes the subset that is actually implemented and tested. It is a
contract for the current compiler, not a claim of future domain completeness.

## 1. Core syntax

- `aim to main:` declares the program entry block.
- `set name = expression` declares a variable.
- `name = expression` assigns an existing variable. Compound assignment forms `+=`, `-=`, `*=`, `/=`, `%=`, `&=`, `|=`, `bxor=`, `<<=` and `>>=` are also supported for named variables and indexed lvalues.
- `do print expression` prints a value with a trailing newline.
- Indentation defines nested blocks.
- `if condition:` / `elif condition:` / `else:` and `while condition:` are supported.
- `for item in collection:` iterates arrays, text and buffers in the bytecode VM; the
  native backend requires a named collection and also accepts arrays, text, buffers,
  vectors and matrices.
- `for i in start to end:` iterates inclusive numeric ranges with an implicit step of 1;
  `for i in start to end step value:` accepts a numeric positive or negative step. A
  literal zero step is rejected statically and a runtime zero step raises a diagnostic.
- `break` exits the nearest enclosing `while`/`for`/`repeat` loop; `continue` jumps to the next loop iteration (or range increment). Using either outside a loop is a semantic error.
- Indexed reads and writes use `collection[index]`; native dense numeric indexing also
  supports nested matrix access with `grid[row][column]`.
- `repeat count times:` executes an integer count of iterations. The `times` keyword
  is optional in the current parser.
- `function name(args) -> type:` defines a function. Direct calls, parameters,
  declared/inferred return types and recursion are supported.
- `class Name:` and `class Name extends Parent:` define value-style C++ structs.
- `interface Name:` declares method signatures; `class Name implements Interface:` implements
  one interface. `set name: Interface = new Concrete(...)` declares a typed interface value
  with native virtual dispatch (section 13).
- `namespace name:` groups functions under a qualified name for embedded DSL libraries.
- `init(args):` defines a constructor; `method name(args) -> type:` defines a method.
- `super(args)` calls the parent constructor. In native code it becomes a C++ base
  initializer; in the temporary bootstrap it becomes `super().__init__(...)`.
- `this.field` accesses a field from inside a method or constructor.
- `new Class(args)` constructs an object.
- `cpp include "<header>"`, `cpp code "statement;"`, and `cpp expr "expression"` embed
  raw C++ through QIR. Embedded text must be one line and must not contain `|`.
- `ffi name(args) -> type external "qualified.cpp.symbol"` declares a typed wrapper
  around an exported C++ symbol. The external name may contain only identifiers and `::`.
- `import "path/to/file.qm"` includes local Quantamania source text. This is textual
  inclusion during temporary orchestration, not a module or linker system.

## 2. Types

- `number` / `integer` lower to C++ `long long`.
- `real` lowers to C++ `double`; a literal containing `.` is `real`.
- `complex` lowers to C++ `std::complex<double>`; construct one with
  `complex(real, imaginary)`. Printing uses `a+bi` / `a-bi` formatting.
- `vector` lowers to `std::vector<double>`; construct one with `vector([...])`.
- `matrix` lowers to `std::vector<std::vector<double>>`; construct one with
  `matrix([[...], [...]])`.
- `buffer` lowers to `using qm_buffer = std::vector<long long>;`; construct one with
  `buffer([0, 1, 255])`. Elements and writes must be integer byte values from 0 to 255.
- `text` lowers to `std::string`.
- `boolean` lowers to `bool`.
- `array` lowers to `std::vector<long long>` in the native backend.
- `null` is used for void returns.
- `object` is accepted by semantic checks but is not a supported native return type.
- Unannotated values may remain `unknown` and are treated flexibly.
- `len(value)` accepts arrays, vectors, matrices, buffers and text. Native lowering emits
  a generated `qm_len` helper and returns `long long`. The bytecode VM supports `len()`
  for arrays, text and buffers.
- Mixed integer/real arithmetic promotes to `real`; mixed real/complex arithmetic
  promotes to `complex`. Integer→real and real/number→complex widening are allowed,
  but narrowing is rejected when types are known. Complex values do not support
  relational comparisons.
- Vectors support `+`, `-` and `*` between vectors (dot product, returning `real`), plus
  `vector * real`, `real * vector` and `vector / real` scalar scaling (returning `vector`).
  Matrices support `+`, `-` and `*` (matrix product, returning `matrix`).
  `matrix * vector` returns `vector`. Size mismatches are runtime errors in generated C++.

## 3. Expressions and operators

- Literals: numbers, strings, `true`, `false`, arrays `[a, b, c]`.
- Arithmetic: `+`, `-`, `*`, `/`, `%`, `^` (power).
- Bitwise: `&`, `|`, `bxor`, `<<`, `>>` on integer values, plus unary `~`. These reject
  real/complex operands; the VM rejects non-integer operands and negative shift counts.
  `^` remains the exponentiation operator.
- Comparison: `==`, `!=`, `<`, `>`, `<=`, `>=`.
- Logical: `and`, `or`, `xor` (`xor` requires boolean operands).
- Membership: `value in collection_or_text` and `value not in collection_or_text`.
  Membership supports text substring checks and array/vector/matrix element checks in the tested subset.
- Unary: `-`, `not` and `~`.
- Calls: direct named calls, member calls, `len(value)`, built-in `print`, `new`, `super`,
  `complex(real, imaginary)`, `vector([...])`, `matrix([[...]])`, `buffer([...])`,
  `buffer_append(buffer, byte)`, `buffer_slice(buffer, start, end)`,
  `buffer_xor(left, right)` and `buffer_equal(left, right)`.
- Indexing: `values[index]`, with negative indexes addressing from the end. Native
  arrays and buffers use checked `qm_index`; buffer writes use checked `qm_buffer_set`.
  Text indexing is read-only in the bytecode VM.

## 4. Object model (v0.26)

```qm
class Entity:
    init(identifier):
        set this.identifier = identifier
    method describe():
        return "Entity " + this.identifier

class Player extends Entity:
    init(name):
        super(name)
        set this.name = name
        set this.health = 100
    method damage(amount):
        set this.health = this.health - amount

aim to main:
    set hero = new Player("Warrior")
    do print hero.describe()
    hero.damage(20)
    do print hero.health
```

Output:

```
Entity Warrior
80
```

Generated C++ uses `struct Entity`, `struct Player : Entity`, a typed constructor,
`Player(std::string name) : Entity(name)`, and inline method bodies. Field and
parameter types are inferred from constructor calls, literal assignments, method
returns and parent field assignments; explicit annotations are also accepted.

Boundaries: ordinary classes still use value-object style lowering. v0.37 adds a separate
native interface path (section 13) with virtual dispatch through typed interface pointers;
it is not a full object model. No access control, destructors, ownership management,
dynamic allocation API, dynamic cast or class bytecode in the stack VM is claimed.

## 5. Numeric containers (v0.28, v0.38–v0.39)

```qm
aim to main:
    set a = vector([1.0, 2.0, 3.0])
    set b = vector([4.0, 5.0, 6.0])
    do print a + b
    do print a * b
    set m = matrix([[1.0, 2.0], [3.0, 4.0]])
    set n = matrix([[5.0, 6.0], [7.0, 8.0]])
    do print m * n
    set c = vector([10.0, 20.0])
    do print m * c
```

Native output:

```
[5, 7, 9]
32
[[19, 22], [43, 50]]
[50, 110]
```

Vectors and matrices are dense `double` containers created from array literals. They
support the operators listed in section 3. v0.38 adds native range iteration over a named
vector or matrix:

```qm
aim to main:
    set values = vector([1.0, 2.0, 3.0])
    set total = 0.0
    for value in values:
        total = total + value
    set grid = matrix([[1.0, 2.0], [3.0, 4.0]])
    for row in grid:
        set row_total = 0.0
        for cell in row:
            row_total = row_total + cell
        do print row_total
    do print total
```

Native output is `3`, `7`, `6`. A vector loop variable is typed `real`; a matrix loop
variable is typed `vector`, so nested row iteration is possible. Native lowering emits
C++ range-based loops. v0.39 adds checked indexing: `values[0]` reads a vector element,
`grid[row]` reads a matrix row, and `grid[row][column]` reads a scalar. Indexed assignment
is supported for both containers. The bytecode VM still uses its array/text iterator, and
there is no slicing, generics, sparse layout, BLAS integration, GPU execution or
tensor-rank abstraction yet.

## 6. Namespaces and embedded DSL substrate (v0.29)

```qm
namespace vmath:
    function square(x: real) -> real:
        return x * x
    function blend(a: real, b: real) -> real:
        return a + b * 2.0

aim to main:
    do print vmath.square(3.0)
    do print vmath.blend(2.0, 4.0)
```

Native output:

```
9
10
```

`namespace name:` groups typed functions under a qualified name. Calls use
`namespace.function(...)`. Semantic analysis validates qualified names, arity and
parameter types; native lowering emits a C++ `namespace` block and `ns::fn(...)` calls.
This is the substrate for future domain libraries, not a macro system or package
manager.

## 7. Standard library (v0.30–v0.41)

Quantamania source files under `stdlib/` are loaded by the temporary orchestration layer
into every native compilation unit. Local source files may also be included with
`import "path"`; see section 11. The shipped namespaces are `math`, `quantum`, `vfx`,
`game`, `security`, `sys`, `ml`, `hdl`, `nano` and `collections`. These helpers are initial
deterministic utilities over the existing numeric/buffer substrate, not complete domain
stacks; see `docs/RELEASE_NOTES_QIR_0_40.md` and `docs/RELEASE_NOTES_QIR_0_41.md` for
boundaries. The first shipped domain namespace is
`math`:

```qm
namespace math:
    function abs(x: real) -> real:
        if x < 0.0:
            return -x
        else:
            return x
    function square(x: real) -> real:
        return x * x
    function dot(a: vector, b: vector) -> real:
        return a * b
    function norm(a: vector) -> real:
        return (a * a) ^ 0.5
    function vec_add(a: vector, b: vector) -> vector:
        return a + b

aim to main:
    do print math.square(3.0)
    do print math.abs(-7.0)
    set a = vector([1.0, 2.0])
    set b = vector([5.0, 7.0])
    do print math.dot(a, b)
    do print math.vec_add(a, b)
    do print math.norm(vector([3.0, 4.0]))
```

Native output:

```
9
7
19
[6, 9]
5
```

The full `math` namespace also contains `clamp`, `mat_mul` and `mat_vec`. Calls are
resolved semantically as `math.function(...)`, checked for arity and parameter types, and
lowered to C++ `math::function(...)`. This is a first field library, not a package
manager, generic numerical framework, BLAS binding or other domain DSL.

## 8. Typed C++ FFI (v0.31)

```qm
cpp include "<cmath>"
ffi c_sqrt(x: real) -> real external "std::sqrt"
ffi c_abs(x: number) -> number external "std::abs"

aim to main:
    do print c_sqrt(16.0)
    do print c_abs(-9)
```

Native output:

```
4
9
```

An `ffi` declaration requires explicit parameter and return types. The parser validates
the external symbol as a qualified identifier such as `std::sqrt` or `::std::abs`; it does
not accept arbitrary C++ expressions in that position. The declaration becomes a typed
Quantamania function through QIR and lowers to a normal C++ wrapper:

```cpp
double c_sqrt(double x) {
    return std::sqrt(x);
}
```

This is safer than raw `cpp expr`, but it is not a full ABI system: templates, overload
resolution, pointers/references, ownership, exception translation, header parsing and
linking are not implemented. `cpp include/code/expr` remains available for explicit unsafe
interop.

## 9. Quantum DSL helpers (v0.32)

```qm
aim to main:
    set z = quantum.amplitude(3.0, 4.0)
    do print z
    do print quantum.conj(z)
    do print quantum.prob(z)
    set psi = vector([0.6, 0.8])
    set gate = matrix([[0.0, 1.0], [1.0, 0.0]])
    do print quantum.apply_u(gate, psi)
```

Native output:

```
3+4i
3-4i
25
[0.8, 0.6]
```

`stdlib/quantum.qm` provides `amplitude`, `conj`, `prob`, `apply_u`, `p0` and `p1`. It is
built entirely from the core `complex`, `vector`, `matrix` and namespace features; it is
not a separate compiler. This is a small single-amplitude/two-component helper layer, not
a general quantum simulator. There is no complex vector type, multi-qubit tensor product,
measurement sampling, noise model, gate decomposition or hardware backend.

## 10. VFX and game helper libraries (v0.33)

`vector * real`, `real * vector` and `vector / real` are part of the numeric core. They
lower through the generated `qm_vector_scale` helper. `vector / vector` remains a semantic
error.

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

Native output:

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

`stdlib/vfx.qm` provides `sin_hash`, `floor_value`, `fade`, `value_noise`, `mix`, `color`,
`add_color`, `overlay_channel`, `overlay`, `screen_channel`, `screen_blend`, `alpha_channel`
and `alpha_blend`. `stdlib/game.qm` provides `clamp01`, `distance`, `move_toward`,
`health_after`, `deterministic_spawn`, `accelerate`, `velocity_after_drag`,
`speed_after_friction`, `point_in_circle`, `circle_overlap` and `rect_contains`. Both are
authored in Quantamania source and lower
through QIR to C++ namespaces. Standard libraries are loaded in dependency order
(`core → math → vfx → quantum → game → collections`) so dependent namespaces are declared
before use.

These are deterministic math helpers, not a renderer, engine, ECS, asset pipeline, GPU
compute layer, broad-phase collision system, physics engine or gameplay framework.
`value_noise` is a simple hash/sine helper, not production-grade noise.

## 10a. ML metrics and optimizer helpers (v0.105)

`stdlib/ml.qm` provides scalar classification and optimization helpers in addition to the
activation and error helpers: `accuracy(correct, total)`, `precision(true_positive,
false_positive)`, `recall(true_positive, false_negative)`, `f1_score(precision, recall)`,
`gradient_step(weight, gradient, learning_rate)` and `huber_loss(error, delta)`. The metric
helpers return `0.0` when their denominator is non-positive, and `huber_loss` uses the
quadratic branch up to `abs(delta)` and the linear branch beyond it.

```qm
aim to main:
    do print ml.accuracy(8, 10)
    do print ml.precision(3, 1)
    do print ml.recall(3, 1)
    do print ml.f1_score(0.75, 0.75)
    do print ml.gradient_step(1.0, 0.5, 0.1)
    do print ml.huber_loss(0.5, 1.0)
    do print ml.huber_loss(2.0, 1.0)
```

Native output:

```
0.8
0.75
0.75
0.75
0.95
0.125
1.5
```

These are bounded scalar helpers, not tensors, automatic differentiation, a training loop,
an optimizer suite, a model runtime or a complete machine-learning stack.

## 10b. Quantum measurement and gate helpers (v0.106)

`stdlib/quantum.qm` extends the existing real-state helpers with bounded measurement and gate
primitives: `prob_from_amplitudes(real_part, imag_part)`, `measurement_probability(count, total)`,
`bloch_vector(state)`, `pauli_y()`, `rotation_y(theta)` and `cnot()`. `measurement_probability`
returns `0.0` when `total <= 0`. `rotation_y` uses C++ `std::cos`/`std::sin` through FFI and
normalizes the `-0` case for a zero angle. `cnot()` returns the standard 4x4 matrix on the
existing matrix substrate.

```qm
aim to main:
    do print quantum.prob_from_amplitudes(3.0, 4.0)
    do print quantum.measurement_probability(3, 4)
    set psi = quantum.hadamard_state0()
    do print psi[0]
    set bloch = quantum.bloch_vector(psi)
    do print bloch[0]
    set r = quantum.rotation_y(0.0)
    do print r[0][0]
    set c = quantum.cnot()
    do print c[2][3]
```

Native output:

```
25
0.75
0.707107
1
1
1
```

These are deterministic matrix/vector helpers, not a complex state-vector simulator,
multi-qubit runtime, measurement/collapse engine, noise model, or quantum hardware stack.


## 10c. GPU dispatch and memory-budget helpers (v0.107)

`stdlib/gpu.qm` adds bounded indexing and resource-budget helpers on top of the existing
index/tiling math: `is_active_thread(global_id, total)`, `required_threads(total_items,
items_per_thread)`, `shared_mem_bytes(elements, bytes_per_element)`, `tile_linear(x, y,
tiles_x)` and `occupancy_percent(active_warps, max_warps)`. The budget helpers return `0`
(or `0.0`) for non-positive capacities.

```qm
aim to main:
    if gpu.is_active_thread(3, 4):
        do print "active"
    do print gpu.required_threads(13, 4)
    do print gpu.shared_mem_bytes(256, 4)
    do print gpu.tile_linear(2, 3, 8)
    do print gpu.occupancy_percent(24, 32)
```

Native output:

```
active
4
1024
26
75
```

These are deterministic scalar helpers, not a GPU runtime, device memory allocator, kernel
launcher, scheduler, shader compiler, or hardware backend.

## 10d. Processor flags and HDL bus helpers (v0.108)

`stdlib/processor.qm` adds `carry_flag(a, b)` and `borrow_flag(a, b)` for byte-level
carry/borrow checks. `stdlib/hdl.qm` adds `bus_mask(bits)`, which builds a mask of the low
`bits` bits (`0` for non-positive widths). The version also re-verifies the existing
NAND/NOR/XNOR, majority, half-adder and logic-gate helpers.

```qm
aim to main:
    do print processor.carry_flag(200, 100)
    do print processor.borrow_flag(3, 9)
    do print hdl.bus_mask(4)
    do print hdl.xnor_bit(1, 0)
    do print hdl.majority3(1, 1, 0)
```

Native output:

```
1
1
15
0
1
```

These are deterministic scalar helpers, not a CPU core, ISA emulator, HDL simulator,
synthesis flow, or hardware design toolchain.

## 10e. ML loss and similarity helpers (v0.109)

`stdlib/ml.qm` adds `hinge_loss(prediction, target, margin)` for margin-based loss, and
vector helpers `cosine_similarity(a, b)`, `euclidean_distance(a, b)`,
`manhattan_distance(a, b)` and `normalize_vector(values)`. Cosine similarity returns `0.0`
for a zero-norm operand, and `normalize_vector` returns the input unchanged when its
magnitude is zero.

```qm
aim to main:
    do print ml.hinge_loss(1.0, 1.0, 1.0)
    do print ml.hinge_loss(-1.0, 1.0, 1.0)
    set a = vector([1.0, 0.0])
    do print ml.cosine_similarity(a, a)
    set n = ml.normalize_vector(vector([3.0, 4.0]))
    do print n[0]
    do print n[1]
```

Native output:

```
0
2
1
0.6
0.8
```

These are deterministic numeric helpers, not automatic differentiation, tensors, a model
runtime, an embedding store, or a complete ML/AI stack.

## 10f. Processor bit helpers (v0.115)

`stdlib/processor.qm` adds byte-oriented bit helpers:
`rotate_left8(value, count)` and `rotate_right8(value, count)` wrap the count modulo 8;
`reverse_bits8(value)` reverses the low eight bits; and `popcount8(value)` counts set bits
in the low eight bits. Counts are expected to be non-negative.

```qm
aim to main:
    do print processor.rotate_left8(178, 3)
    do print processor.rotate_right8(149, 3)
    do print processor.reverse_bits8(11)
    do print processor.popcount8(181)
```

Native output:

```
149
178
208
5
```

These are deterministic scalar helpers, not a fixed-width integer type, ISA simulator,
assembler, linker, emulator or processor toolchain.

## 10g. Processor nibble/bit-position helpers (v0.116)

`stdlib/processor.qm` also provides `swap_nibbles8(value)`, `parity8(value)`,
`leading_zeros8(value)` and `trailing_zeros8(value)`. Leading/trailing zero helpers return
`8` for a zero byte.

```qm
aim to main:
    do print processor.swap_nibbles8(181)
    do print processor.parity8(181)
    do print processor.leading_zeros8(44)
    do print processor.trailing_zeros8(44)
```

Native output:

```
91
1
2
2
```

These are deterministic byte-oriented helpers, not a fixed-width integer type or ISA
simulation.

## 10h. Quantum measurement statistics helpers (v0.117)

`stdlib/quantum.qm` adds deterministic scalar statistics helpers over probability inputs:
`expectation_z(p0, p1)` computes `p0 - p1`, `purity2(p0)` computes `p0^2 + (1 - p0)^2`,
`visibility(max_count, min_count)` returns the normalized count difference, and
`estimated_counts(total, probability)` returns the scaled count estimate. A zero count
total for `visibility` returns `0.0`.

```qm
aim to main:
    do print quantum.expectation_z(0.75, 0.25)
    do print quantum.expectation_z(0.25, 0.75)
    do print quantum.expectation_z(0.5, 0.5)
    do print quantum.purity2(1.0)
```

Native output for these four sample calls is `0.5`, `-0.5`, `0`, `1`; the C++ backend
prints whole doubles without a trailing `.0`, while the bootstrap prints `0.5`, `-0.5`,
`0.0`, `1.0`.

These are deterministic scalar probability statistics, not a full quantum simulator,
sampling/collapse engine, noise model, complex state vector, or quantum hardware stack.

## 10i. GPU tiling/offset/bank/occupancy helpers (v0.118)

`stdlib/gpu.qm` adds bounded dispatch/index helpers:
`tile_end_exclusive(tile_id, tile_size, total)` clamps the exclusive tile end,
`linear_byte_offset(x, y, width, bytes_per_element)` converts a 2D index to a byte offset,
`shared_bank_stride(width, bank_count)` returns an odd shared-memory stride, and
`occupancy_fraction(active_warps, max_warps)` returns the warp occupancy as a `real` value.
Non-positive sizes return safe zero/fallback values.

```qm
aim to main:
    do print gpu.tile_end_exclusive(0, 4, 13)
    do print gpu.linear_byte_offset(4, 3, 10, 4)
    do print gpu.shared_bank_stride(31, 32)
    do print gpu.occupancy_fraction(3, 4)
```

Native output:

```
4
136
33
0.75
```

These are CPU-side math primitives, not a GPU runtime, device allocator, kernel launcher,
shader compiler or hardware backend.

## 10j. Game direction/distance/tolerance helpers (v0.119)

`stdlib/game.qm` adds scalar direction and grid-distance helpers:
`direction1d(current, target)` returns `-1`, `0` or `1`,
`manhattan_distance2d(ax, ay, bx, by)` sums axis deltas,
`chebyshev_distance2d(ax, ay, bx, by)` takes the larger axis delta, and
`within_tolerance(a, b, tolerance)` checks scalar closeness.

```qm
aim to main:
    do print game.direction1d(2.0, 5.0)
    do print game.manhattan_distance2d(1.5, 2.0, 4.0, 2.25)
    do print game.chebyshev_distance2d(1.5, 2.0, 4.0, 2.25)
    do print game.within_tolerance(1.2, 1.3, 0.15)
```

Native output:

```
1
2.75
2.5
1
```

These are deterministic scalar geometry helpers, not a game engine, physics solver,
renderer, audio engine or asset pipeline.

## 11. Textual source imports (v0.34)

```qm
import "tests/import_lib.qm"

aim to main:
    do print imported.triple(14)
```

If `tests/import_lib.qm` contains:

```qm
namespace imported:
    function triple(x: number) -> number:
        return x * 3
```

native output is:

```
42
```

The `.qm` parser records an `IMPORT` node and validates that the path is a one-line string.
The temporary bootstrap resolves the path relative to the source file and project root,
then inlines the imported source before lexing and semantic analysis. Repeated imports of
the same resolved file are loaded once. The native backend lowers the imported namespace
normally through QIR into `namespace imported { ... }` and `imported::triple(...)`.

This is deliberately a first source-composition step, not modules. There is no visibility
control, separate compilation, symbol export table, package manager, versioning, cyclic
module graph or linker. Imported names share one global semantic scope.

## 12. Safe byte buffers and operations (v0.35–v0.36)

```qm
aim to main:
    set b = buffer([1, 2, 255])
    b[1] = 200
    do print b[1]
    do print b[-1]
    do print len(b)
```

Native output:

```
200
255
3
```

`buffer([...])` accepts an array literal of integer byte values from 0 to 255. Semantic
analysis rejects non-array arguments, real elements, out-of-range elements, non-numeric
indexes, out-of-range writes and arithmetic on buffers. Indexed reads return a numeric
value; negative indexes address from the end. `len(b)` returns the number of bytes.

Generated C++ uses `using qm_buffer = std::vector<long long>;` rather than `unsigned char`
so printed elements remain numeric and assignments are not silently truncated. Construction
and writes are checked by `qm_make_buffer(...)` and `qm_buffer_set(...)`; reads use the
existing bounds-checked `qm_index(...)`.

v0.36 adds checked operations. `buffer_append(b, byte)` appends a validated byte and
returns the buffer. `buffer_slice(b, start, end)` returns a copied half-open slice with
bounds checks and normalized negative indexes. `buffer_xor(a, b)` requires equal lengths
and returns an element-wise XOR buffer. `buffer_equal(a, b)` returns a boolean. Native
`for byte in b:` iterates the buffer; use assignment rather than `set` inside the loop body
when updating an accumulator.

Buffers are native-only: the bytecode VM has no buffer representation. Slices are copies,
not views. There is no insertion/removal at arbitrary positions, string/object buffers,
pointer views or `unsafe` layer. Range and size violations throw C++ `std::out_of_range` /
`std::invalid_argument`, not a Quantamania-level exception type.

## 13. Interfaces and virtual dispatch (v0.37)

An interface declares method signatures without bodies. A class may implement one interface,
and typed interface variables hold concrete instances through native C++ pointers.

```qm
interface Shape:
    method area() -> real

class Circle implements Shape:
    init(radius):
        set this.radius = radius
    method area() -> real:
        return 3.0 * this.radius * this.radius

class Square implements Shape:
    init(side):
        set this.side = side
    method area() -> real:
        return this.side * this.side

aim to main:
    set a: Shape = new Circle(2.0)
    set b: Shape = new Square(3.0)
    do print a.area()
    do print b.area()
```

Native output:

```
12
9
```

Generated C++ uses `struct Shape` with `virtual double area() = 0;` and a virtual
destructor, `struct Circle : Shape` / `struct Square : Shape`, `double area() override`,
`Shape* a = new Circle(2.0);`, and member calls such as `a->area()`. The pointer is
required to avoid object slicing; value-style assignment to an interface base is not
supported.

Semantic analysis rejects duplicate interfaces, non-method interface members, unknown
implemented interfaces, missing methods, wrong arity, wrong parameter types, wrong return
types, typed interface values without a `new` initializer and concrete classes that do not
implement the declared interface. Interface names are also valid in function signatures.
QIR records carry `INTERFACE`, body-less `METHOD`, and typed `DECLARE` nodes so the native
backend sees the same declaration the frontend accepted.

Interfaces are native-only. One interface per class is supported; there is no interface
inheritance, multiple-interface implementation, interface fields, access control, overload
resolution, dynamic cast, ownership/deletion model or bytecode VM representation. Raw
interface pointers have no automatic memory management.

## 14. Native exception handling (v0.43)

`throw <text-expression>` raises a text message. `try` must be followed by a `catch` block;
the catch clause may bind the message to a name:

```qm
function risky(value: number) -> number:
    if value < 0:
        throw "negative value"
    return value * 2

aim to main:
    try:
        do print risky(-1)
    catch failure:
        do print failure
```

Semantic analysis requires a text (or unknown) throw expression and a catch block. QIR
preserves `THROW` and `TRY` nodes. The native backend emits `std::runtime_error` and C++
`try`/`catch`; a catch binding is a scoped `std::string` initialized from `what()`.

The bytecode VM executes `TRY`/`THROW` for the verified subset (text-only `throw`,
optional catch binding, propagation/unwind across function calls). There is no typed
exception hierarchy, `finally`, rethrow, exception filter, exception object or ABI-safe
cross-FFI propagation. VM runtime diagnostics are not generally converted into catchable
Quantamania exceptions. Existing native index/buffer errors still surface as C++
`std::out_of_range`.

## 15. Compiler pipeline

The compiler logic lives in `compiler/*.qm`:

```
lexer.qm → parser.qm → semantic.qm → ir.qm (QIR + optimization)
         → ir.qm rebuilder → cpp_codegen.qm → native C++ toolchain
```

`bootstrap/quantamania_bootstrap.py` and `quantc.py` are temporary orchestration only;
they do not implement language parsing or code generation. QIR v0.1 is a verified
structural boundary with source locations and type tags. Native code generation
currently consumes a QIR-rebuilt AST bridge.

## 16. Toolchain note

Generated C++ is C++14-compatible. The CLI probes for C++20, C++17, then C++14 and uses
the newest supported standard available. The local MinGW GCC 6.3.0 uses `-std=c++14`;
do not interpret the CLI name `native C++20` as a claim that the local compiler accepts
C++20.

## 17. Explicitly out of scope for this verified subset

WebAssembly/GPU backends, module packages/visibility/linking beyond textual imports,
concurrency, typed exception hierarchies/`finally`/exception objects and full VM runtime-error
exception parity, closures, buffer views/arbitrary insertion, garbage collection, multiple interfaces,
interface inheritance, dynamic cast, full ABI/overload/template FFI, domain stacks beyond
the `math`, `quantum`, `vfx`, `game`, `security`, `sys`, `ml`, `hdl`, `nano`,
`collections`, `gpu`, `processor` and `embedded` helper namespaces (initial/expanded
helpers, not complete domain stacks), and production-grade security, game, VFX, ML, general
quantum, processor or nanotech libraries. See
`docs/FIELD_STRATEGY.md` for the staged architecture.

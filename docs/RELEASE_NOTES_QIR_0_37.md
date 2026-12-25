# Quantamania QIR v0.37 release notes — interfaces and virtual dispatch

## Summary

v0.37 adds the first native polymorphism path. An `interface` declares body-less method
signatures; a class may implement one interface; and a typed `set name: Interface =
new Concrete(...)` declaration lowers to a C++ pointer to an abstract base struct. Calls
through that pointer use genuine virtual dispatch, so two different implementing classes
produce different results from the same interface call expression.

Compiler logic remains in `.qm`. Python changes are limited to temporary bootstrap syntax
plumbing so the host bridge can still import source files containing `interface`,
`implements`, and typed `set` declarations.

## Syntax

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

## Generated C++ shape

```cpp
struct Shape {
    virtual double area() = 0;
    virtual ~Shape() {}
};

struct Circle : Shape {
    virtual double area() override { /* ... */ }
};

Shape* a = new Circle(2.0);
std::cout << a->area() << std::endl;
```

A pointer is required: by-value interface assignment would slice the concrete object and
call the abstract base, so it is not supported. Generated code remains C++14-compatible
(`virtual`, `= 0`, `override`, virtual destructors); local MinGW GCC 6.3.0 compiled with
`-std=c++14`.

## Changes

- `compiler/lexer.qm` recognizes `interface` and `implements`.
- `compiler/parser.qm` parses interface declarations and body-less method signatures,
  `class ... implements ...`, and typed `set name: Type = ...` declarations.
- `compiler/semantic.qm` collects interface signatures, checks implementation completeness,
  arity, parameter types and return types, validates typed interface assignments, types
  interface member calls, and accepts interface names in function signatures.
- `compiler/ir.qm` supports `INTERFACE` nodes and preserves typed `DECLARE` and `METHOD`
  annotations through the verified QIR/rebuild boundary.
- `compiler/cpp_codegen.qm` emits abstract base structs, derived implementing structs,
  `override` methods, interface pointers, `->` member calls, and return-type inference for
  interface calls.
- `bootstrap/quantamania_bootstrap.py` gained host-only syntax translation for the new
  declarations; it still contains no parser, semantic, QIR or codegen logic.
- Added `tests/semantic_interface.qm` and `tests/native_interface.qm`, wired into
  `tests/run_tests.py`.

## Verification

From the project root:

```
py -3 tests/run_tests.py
```

Result: **32/32 smoke tests passed, 19/19 native integration checks passed, exit code 0**.

The native check asserts output `12` and `9` plus generated C++ markers (`struct Shape`,
`virtual double area() = 0;`, `struct Circle : Shape`, `double area() override`,
`Shape* a = new Circle(`, `a->area()`) and QIR markers (`BEGIN_NODE|INTERFACE|Shape`,
`BEGIN_NODE|METHOD|area`).

## Boundaries

- Native backend only; the bytecode VM has no interface representation.
- One interface per class. No multiple interfaces, interface inheritance, interface fields,
  access control, overloads, dynamic cast or class bytecode.
- Interface values are raw C++ pointers with no ownership, deletion or garbage collection
  model. No smart-pointer lowering is claimed.
- Interface method signatures require explicit return types.
- This is not a production object model, ABI or component system.

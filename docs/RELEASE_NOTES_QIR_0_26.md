# Quantamania QIR v0.26

## Native object-oriented lowering

v0.26 is the OOP substrate increment. Quantamania classes are no longer only a
Python-bootstrap convenience: they lower through QIR into real C++ structs, fields,
constructors, inheritance, base initializers and methods.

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

Generated C++ includes:

```cpp
struct Entity {
    std::string identifier;
    Entity() {}
    Entity(std::string identifier) {
        this->identifier = identifier;
    }
    std::string describe() {
        return ("Entity " + this->identifier);
    }
};
struct Player : Entity {
    std::string name;
    long long health;
    Player() {}
    Player(std::string name) : Entity(name) {
        this->name = name;
        this->health = 100;
    }
    void damage(long long amount) {
        this->health = (this->health - amount);
    }
};
```

### What is new

- `class Name:` and `class Name extends Parent:` lower to C++ `struct` declarations.
- `init(...)` lowers to constructors; `method name(...)` lowers to member functions.
- `this.field`, `object.field`, `new Class(...)` and member calls lower correctly.
- `super(...)` is explicit parent-constructor syntax. It becomes a C++ base initializer
  (`Player(...) : Entity(...)`), avoiding a C++ most-vexing-parse hazard.
- Field and constructor-parameter types are inferred from constructor call sites,
  literal assignments, method return expressions and parent field assignments.
  Explicit parameter/return annotations still work.
- Fixed the bootstrap rewrite that changed `this` to `self` inside compiler string
  literals; source-literal comparisons now remain intact.

### Verification

`py -3 tests/run_tests.py`: **21/21 smoke tests passed, 8/8 native integration checks
passed, exit code 0**.

The native OOP check asserts runtime output, generated C++ structure and that `CLASS`,
`METHOD` and `MEMBER` records survive in the QIR dump.

### Boundaries

This is value-style OOP over C++ structs. It does **not** claim virtual dispatch,
interfaces, access control, destructors, ownership/borrowing, dynamic allocation,
exceptions, class bytecode in the stack VM, or domain-library completeness. The nine
requested fields remain an architecture and roadmap, documented in
`docs/FIELD_STRATEGY.md`; no field capability is claimed until it is tested.

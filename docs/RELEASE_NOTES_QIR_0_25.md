# Quantamania QIR v0.25

## C++ interop — inheriting the C++ ecosystem

This is the gate that makes the "translated to C++, with all its capability" design real.
Quantamania source can now include C/C++ headers, emit raw C++ statements, and use raw
C++ expressions as values. All three forms survive QIR and reach the native backend.

```qm
cpp include "<cmath>"
aim to main:
    set value = cpp expr "std::sqrt(16.0)"
    do print value
    cpp code "std::cout << \"raw-ok\" << std::endl;"
```

Generated C++ contains the user include plus:

```cpp
auto value = std::sqrt(16.0);
std::cout << value << std::endl;
std::cout << "raw-ok" << std::endl;
```

Output:

```
4
raw-ok
```

### Rules

- Embedded text must be a single line and must not contain `|`, because QIR v0.1 uses
  `|` as a field separator. Violations are diagnosed.
- `cpp include "<header>"` emits `#include <header>`; `cpp include "local.h"` emits
  `#include "local.h"`.
- Raw embedding is deliberately unsafe: it can bypass Quantamania's type checks. A safer
  typed FFI (`extern cpp`) is planned, not claimed.

### Verification

`py -3 tests/run_tests.py`: **20/20 smoke tests passed, 7/7 native integration checks
passed, exit code 0**. The interop check asserts runtime output, generated C++, and that
`CPP_INCLUDE`, `CPP_CODE` and `CPP_EXPR` all appear in the QIR dump.

### Boundaries

This is interop, not a full typed FFI. OOP class/field/method lowering to C++ is the next
milestone. Domain DSLs for security, game, VFX, ML, quantum and the rest remain planned;
see `docs/FIELD_STRATEGY.md`.

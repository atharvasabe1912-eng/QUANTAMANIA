# Release notes — QIR v0.113 (compound bitwise assignments)

## Summary

QIR v0.113 adds compound bitwise assignments `&=`, `|=`, `<<=` and `>>=` for the
verified integer targets supported by the language.

## Implemented

- `x &= y`, `x |= y`, `x <<= y` and `x >>= y` work for named variables, object
  fields, array elements and buffer elements.
- `<<=` and `>>=` are scanned as three-character operators without disturbing the
  existing two-character operator set.
- VM lowering reuses the v0.112 `BIT_AND`, `BIT_OR`, `SHIFT_LEFT` and `SHIFT_RIGHT`
  opcodes.
- Native C++ emits guarded `qm_shift_left`/`qm_shift_right` calls for shift-assignment
  forms and direct `&=`/`|=` for the other two.

## Verification

Run `py -3 tests/run_tests.py`. Expected: **101/101 smoke tests passed, 71/71 native
integration checks passed, exit code 0**.

## Boundaries

Integer targets only. No bitwise compound assignment on real/complex values and no
fixed-width overflow contract are claimed.

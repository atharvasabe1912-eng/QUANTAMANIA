#!/usr/bin/env python3
"""Temporary command-line bridge for the .qm compiler modules.
All language parsing, semantic analysis and C++ generation live in compiler/*.qm.
"""
import pathlib
import sys
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "bootstrap"))
from quantamania_bootstrap import run_native, BootstrapError


def main(argv):
    import argparse
    parser = argparse.ArgumentParser(prog="quantc", description="Quantamania native C++20 compiler")
    parser.add_argument("source", help="input .qm file")
    parser.add_argument("-o", "--output", help="output executable")
    parser.add_argument("--emit-cpp", help="save generated C++ source")
    parser.add_argument("--emit-qir", help="save verified Quantamania IR dump")
    parser.add_argument("--compiler", default="g++", help="C++ compiler (default: g++)")
    parser.add_argument("--opt", default="-O3", choices=["-O0", "-O1", "-O2", "-O3"])
    parser.add_argument("--build-only", action="store_true", help="compile the native executable without running it")
    args = parser.parse_args(argv)
    try:
        result = run_native(args.source, args.output, args.compiler, args.opt, args.emit_cpp, args.emit_qir)
        print("Built native executable:", result, file=sys.stderr)
        if args.build_only:
            return 0
        completed = subprocess.run([str(pathlib.Path(result).resolve())])
        return completed.returncode
    except Exception as error:
        print("Quantamania compile error:", error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

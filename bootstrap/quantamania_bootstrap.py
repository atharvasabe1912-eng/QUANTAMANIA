#!/usr/bin/env python3
"""Temporary Quantamania syntax bootstrap.
This translates the supported .qm surface syntax to Python for initial execution.
It is NOT the Quantamania compiler; compiler algorithms live in compiler/*.qm.
"""
import re, sys, pathlib, subprocess, shutil, argparse

class BootstrapError(Exception): pass

def library_source(project_root):
    """Load standard libraries in dependency order as Quantamania source text."""
    stdlib_dir = project_root / "stdlib"
    if not stdlib_dir.exists():
        return ""
    preferred = ["core", "math", "vfx", "quantum", "game", "collections", "security", "sys", "ml", "hdl", "nano"]
    ordered = []
    for stem in preferred:
        path = stdlib_dir / (stem + ".qm")
        if path.exists():
            ordered.append(path)
    for path in sorted(stdlib_dir.glob("*.qm")):
        if path not in ordered:
            ordered.append(path)
    return "\n".join(x.read_text(encoding="utf-8") for x in ordered)

def expand_imports(source, search_dirs, seen=None, active=None):
    """Inline local import files during temporary orchestration.

    Imports are textual source inclusion, not a module/linker system. The .qm
    parser records IMPORT nodes for diagnostics; this bootstrap resolves files,
    suppresses duplicate inclusions and rejects import cycles.
    """
    if seen is None:
        seen = set()
    if active is None:
        active = []
    out = []
    for line in source.splitlines():
        match = re.match(r'^(\s*)import\s+"([^"]+)"\s*$', line)
        if not match:
            out.append(line)
            continue
        indent, rel = match.group(1), match.group(2)
        path = pathlib.Path(rel)
        if not path.is_absolute():
            candidates = [directory / path for directory in search_dirs]
            path = next((candidate for candidate in candidates if candidate.exists()), candidates[0])
        key = str(path.resolve())
        if any(entry[0] == key for entry in active):
            chain = " -> ".join([entry[1] for entry in active] + [rel])
            raise BootstrapError(f"Import cycle detected: {chain}")
        if key in seen:
            continue
        seen.add(key)
        if not path.exists():
            raise BootstrapError(f"Import not found: {rel}")
        text = path.read_text(encoding="utf-8")
        active.append((key, rel))
        try:
            text = expand_imports(text, [path.parent] + list(search_dirs), seen, active)
        finally:
            active.pop()
        if indent:
            text = "\n".join(indent + item if item.strip() else item for item in text.splitlines())
        out.append(text)
    return "\n".join(out)

def support_source(project_root):
    """Load compiler modules and standard libraries as .qm source text."""
    compiler_dir = project_root / "compiler"
    modules = [x for x in sorted(compiler_dir.glob("*.qm")) if x.name != "main.qm"] if compiler_dir.exists() else []
    return "\n".join(x.read_text(encoding="utf-8") for x in modules) + "\n" + library_source(project_root)

def qm_inclusive_range(start, end, step=1):
    """Temporary bootstrap helper for inclusive numeric range loops.

    The real compiler lowers this syntax in compiler/*.qm; this helper only
    lets the Python orchestration layer execute .qm test programs faithfully.
    """
    step = int(step)
    if step == 0:
        raise RuntimeError("range step cannot be zero")
    start = int(start)
    end = int(end)
    if step > 0:
        return range(start, end + 1, step)
    return range(start, end - 1, step)

def select_cpp_standard(compiler_path):
    """Pick the newest standard the installed compiler actually accepts.

    Generated Quantamania C++ is C++14-compatible; a C++20 toolchain is
    preferred but not required. This keeps native integration testable on
    older MinGW installations without misreporting the emitted dialect.
    """
    for flag in ("-std=c++20", "-std=c++17", "-std=c++14"):
        probe = subprocess.run(
            [compiler_path, flag, "-x", "c++", "-fsyntax-only", "-"],
            input="int main(){return 0;}", text=True, capture_output=True,
        )
        if probe.returncode == 0:
            return flag
    return None

def rewrite_type_words(line):
    """Rewrite type keywords in code only, never inside string literals.

    The compiler modules contain string literals such as "number" and "text".
    Mutating those broke real .qm source files whose type annotations reached
    the parser untranslated, while embedded test strings still passed.
    """
    parts = []
    i = 0
    while i < len(line):
        if line[i] in ('"', "'"):
            quote = line[i]
            j = i + 1
            while j < len(line):
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == quote:
                    j += 1
                    break
                j += 1
            parts.append((False, line[i:j]))
            i = j
        else:
            j = i
            while j < len(line) and line[j] not in ('"', "'"):
                j += 1
            parts.append((True, line[i:j]))
            i = j
    result = []
    for is_code, chunk in parts:
        if is_code:
            chunk = chunk.replace('true', 'True').replace('false', 'False')
            chunk = re.sub(r'\bnull\b', 'None', chunk)
            chunk = re.sub(r'\btext\b', 'str', chunk)
            chunk = re.sub(r'\bnumber\b', 'float', chunk)
            chunk = re.sub(r'\breal\b', 'float', chunk)
            chunk = re.sub(r'\bboolean\b', 'bool', chunk)
        result.append(chunk)
    return ''.join(result)

def rewrite_this(line):
    """Rewrite `this` to `self` in code only, never inside string literals.

    The compiler modules compare against source tokens such as "this". A
    blanket regex corrupted those literals and made native OOP source fail
    semantic analysis even though the AST was correct.
    """
    parts = []
    i = 0
    while i < len(line):
        if line[i] in ('"', "'"):
            quote = line[i]
            j = i + 1
            while j < len(line):
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == quote:
                    j += 1
                    break
                j += 1
            parts.append((False, line[i:j]))
            i = j
        else:
            j = i
            while j < len(line) and line[j] not in ('"', "'"):
                j += 1
            parts.append((True, line[i:j]))
            i = j
    return ''.join(part if not is_code else re.sub(r'\bthis\b', 'self', part)
                   for is_code, part in parts)

def rewrite_power(line):
    """Rewrite Quantamania '^' to Python '**' only outside string literals."""
    parts = []
    i = 0
    while i < len(line):
        if line[i] in ('"', "'"):
            quote = line[i]
            j = i + 1
            while j < len(line):
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == quote:
                    j += 1
                    break
                j += 1
            parts.append((False, line[i:j]))
            i = j
        else:
            j = i
            while j < len(line) and line[j] not in ('"', "'"):
                j += 1
            parts.append((True, line[i:j]))
            i = j
    return ''.join(part if not is_code else part.replace('^', '**')
                   for is_code, part in parts)

def rewrite_word_operator(line, word, replacement):
    """Rewrite a Quantamania word operator in code only, never in string literals.

    Compiler modules compare against token values such as "xor". A blanket
    regex would corrupt those literals, so this walks code/string chunks in
    the same way as rewrite_this() and rewrite_type_words().
    """
    parts = []
    i = 0
    while i < len(line):
        if line[i] in ('"', "'"):
            quote = line[i]
            j = i + 1
            while j < len(line):
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == quote:
                    j += 1
                    break
                j += 1
            parts.append((False, line[i:j]))
            i = j
        else:
            j = i
            while j < len(line) and line[j] not in ('"', "'"):
                j += 1
            parts.append((True, line[i:j]))
            i = j
    return ''.join(part if not is_code else re.sub(r'\b' + re.escape(word) + r'\b', replacement, part)
                   for is_code, part in parts)

def translate(source):
    out=[]; indents=[0]; lines=source.splitlines()
    for no, raw in enumerate(lines,1):
        if not raw.strip() or raw.lstrip().startswith('#') or raw.lstrip().startswith('//'):
            continue
        expanded=raw.replace('\t','    '); indent=len(expanded)-len(expanded.lstrip(' ')); s=expanded.strip()
        while indent < indents[-1]:
            indents.pop()
        if indent > indents[-1]:
            # Indentation is only valid after a block header emitted on previous line.
            if not out or not out[-1].rstrip().endswith(':'):
                raise BootstrapError(f"line {no}: unexpected indentation")
            indents.append(indent)
        elif indent != indents[-1]:
            raise BootstrapError(f"line {no}: inconsistent indentation")
        # syntax translation
        s=re.sub(r'^cpp\s+(?:include|code|expr)\s+.*$',r'pass',s)
        s=re.sub(r'\bcpp\s+expr\s+"[^"]*"',r'0.0',s)
        s=re.sub(r'^ffi\s+.*$',r'pass',s)
        s=re.sub(r'^import\s+".*"\s*$',r'pass',s)
        s=re.sub(r'^throw\s+(.*)$',r'raise RuntimeError(\1)',s)
        s=re.sub(r'^assert\s+(.*)$',r'if not (\1): raise RuntimeError("Assertion failed")',s)
        s=re.sub(r'^catch(?:\s+([A-Za-z_]\w*))?\s*:',lambda m: 'except Exception as '+m.group(1)+':' if m.group(1) else 'except Exception:',s)
        s=re.sub(r'^aim\s+to\s+([A-Za-z_]\w*)\s*:',r'def \1():',s)
        s=re.sub(r'^namespace\s+([A-Za-z_]\w*)\s*:',r'class \1:',s)
        s=re.sub(r'^repeat\s+(.+?)(?:\s+times)?\s*:',r'for __qm_repeat_index in range(int(\1)):',s)
        s=re.sub(r'^for\s+([A-Za-z_]\w*)\s+in\s+(.+?)\s+to\s+(.+?)(?:\s+step\s+(.+?))?\s*:',lambda m: 'for ' + m.group(1) + ' in __qm_inclusive_range(' + m.group(2) + ', ' + m.group(3) + (', ' + m.group(4) if m.group(4) else '') + '):',s)
        s=re.sub(r'\b(?!this\.)([A-Za-z_]\w*)\.add\(',r'\1.append(',s)
        s=re.sub(r'([A-Za-z_]\w*)\.length\b',r'len(\1)',s)
        s=re.sub(r'([A-Za-z_]\w*)\.first\b',r'\1[0]',s)
        s=re.sub(r'([A-Za-z_]\w*)\.last\b',r'\1[-1]',s)
        s=re.sub(r'([A-Za-z_]\w*)\s*=>\s*',r'lambda \1: ',s)
        s=re.sub(r'^class\s+([A-Za-z_]\w*)\s+extends\s+([A-Za-z_]\w*)\s*:',r'class \1(\2):',s)
        s=re.sub(r'^class\s+([A-Za-z_]\w*)\s+implements\s+([A-Za-z_]\w*)\s*:',r'class \1(\2):',s)
        s=re.sub(r'^interface\s+([A-Za-z_]\w*)\s*:',r'class \1:',s)
        s=re.sub(r'^method\s+([A-Za-z_]\w*)\s*\(.*?\)\s*->\s*[A-Za-z_]\w*\s*$',r'pass',s)
        s=re.sub(r'^function\s+([A-Za-z_]\w*)\s*\((.*?)\)(?:\s*->\s*[A-Za-z_]\w*)?\s*:',r'def \1(\2):',s)
        s=re.sub(r'^method\s+([A-Za-z_]\w*)\s*\((.*?)\)(?:\s*->\s*[A-Za-z_]\w*)?\s*:',lambda m: 'def '+m.group(1)+'(self'+(', '+m.group(2) if m.group(2).strip() else '')+'):',s)
        s=re.sub(r'^init\s*\((.*)\)\s*:',lambda m: 'def __init__(self'+(', '+m.group(1) if m.group(1).strip() else '')+'):',s)
        if s.startswith('class ') and s.endswith(':'): pass
        elif s.startswith('set '):
            s=s[4:]
            s=re.sub(r'^([A-Za-z_]\w*)\s*:\s*[A-Za-z_]\w*\s*=',r'\1 =',s)
        elif s.startswith('do print '): s='print('+s[9:]+')'
        elif s.startswith('do '): s=s[3:]
        s=rewrite_this(s)
        s=re.sub(r'\bsuper\s*\(',r'super().__init__(',s)
        s=re.sub(r'\bnew\s+([A-Za-z_]\w*)\s*\(',r'\1(',s)
        s=rewrite_type_words(s)
        # Quantamania exponent operator
        s=rewrite_power(s)
        # Quantamania boolean word operators not shared with Python
        s=rewrite_word_operator(s, 'xor', '!=')
        s=rewrite_word_operator(s, 'bxor', '^')
        # support property declaration blocks as annotations/defaults
        if s == 'properties:': s='# properties block'
        elif re.match(r'^[A-Za-z_]\w*\s*:\s*(str|float|bool|int)(\s*=.*)?$',s):
            name, typ, *rest = re.match(r'^([A-Za-z_]\w*)\s*:\s*(str|float|bool|int)(\s*=.*)?$',s).groups()
            s=f'{name} = '+(rest[0][2:] if rest and rest[0] else 'None')
        out.append('    '*(len(indents)-1)+s)
    # close all blocks by Python indentation semantics (no explicit closure needed)
    code='\n'.join(out)+'\n'
    try: compile(code,'<quantamania>','exec')
    except SyntaxError as e: raise BootstrapError(f"translated syntax error at .qm line {e.lineno}: {e.msg}\n{code}")
    return code

def run_native(path, output_path=None, compiler="g++", optimization="-O3", emit_cpp=None, emit_qir=None):
    """Run the .qm frontend and .qm C++ backend, then invoke a native toolchain."""
    p = pathlib.Path(path)
    if not p.exists():
        raise BootstrapError(f"Quantamania error: file not found: {p}")
    src = p.read_text(encoding="utf-8")
    project_root = p.parent.parent if p.parent.name in ('compiler', 'examples', 'tests') else p.parent
    root_key = str(p.resolve())
    src = expand_imports(src, [p.parent, project_root], seen={root_key}, active=[(root_key, p.name)])
    module_source = support_source(project_root)
    libs = library_source(project_root)
    compiler_input = (libs + "\n" + src) if libs else src
    namespace = {"__name__": "__main__", "read_text": lambda name: pathlib.Path(name).read_text(encoding="utf-8"), "__qm_inclusive_range": qm_inclusive_range}
    bootstrap_code = translate(module_source + "\n" + src)
    exec(compile(bootstrap_code, str(p), "exec"), namespace, namespace)
    lexer = namespace["QuantamaniaLexer"](compiler_input)
    tokens = lexer.scan()
    parser = namespace["QuantamaniaParser"](tokens)
    tree = parser.parse()
    semantic = namespace["QuantamaniaSemantic"](tree)
    valid = semantic.verify()
    errors = list(parser.errors) + list(semantic.errors)
    if not valid or errors:
        raise BootstrapError("\n".join(errors) or "Quantamania semantic analysis failed")
    # QIR lowering is implemented in compiler/ir.qm.  This Python bootstrap
    # only orchestrates the compiler modules and never implements QIR itself.
    qir_lowerer = namespace["QuantamaniaQIRLowerer"]()
    qir_program = qir_lowerer.lower(tree)
    if qir_lowerer.errors or not qir_program.verify():
        raise BootstrapError("\n".join(qir_lowerer.errors) or "Quantamania QIR verification failed")
    qir_optimizer = namespace["QuantamaniaQIROptimizer"]()
    qir_program = qir_optimizer.optimize(qir_program)
    if qir_optimizer.errors or not qir_program.verify():
        raise BootstrapError("\n".join(qir_optimizer.errors) or "Quantamania optimized QIR verification failed")
    if emit_qir:
        pathlib.Path(emit_qir).write_text(qir_program.dump(), encoding="utf-8", newline="\n")
    # Native code generation still uses the compatibility AST bridge for now.
    # The v0.5 QIR-to-bytecode path is exercised by the .qm VM frontend.
    rebuilder = namespace["QuantamaniaQIRRebuilder"]()
    qir_tree = rebuilder.rebuild(qir_program)
    if rebuilder.errors or qir_tree is None:
        raise BootstrapError("\n".join(rebuilder.errors) or "Quantamania QIR reconstruction failed")
    generator = namespace["QuantamaniaCppGenerator"]()
    cpp_source = generator.generate(qir_tree)
    if generator.errors:
        raise BootstrapError("\n".join(generator.errors))
    if not cpp_source:
        raise BootstrapError("C++ backend produced no source")
    if emit_cpp:
        pathlib.Path(emit_cpp).write_text(cpp_source, encoding="utf-8")
    if output_path is None:
        output_path = str(p.with_suffix(".exe" if sys.platform == "win32" else ""))
    compiler_path = shutil.which(compiler)
    if not compiler_path:
        raise BootstrapError(f"Native compiler not found: {compiler}. Install a C++20 toolchain.")
    cpp_path = pathlib.Path(emit_cpp) if emit_cpp else pathlib.Path(output_path).with_suffix(".cpp")
    if not emit_cpp:
        cpp_path.write_text(cpp_source, encoding="utf-8")
    standard = select_cpp_standard(compiler_path)
    if standard is None:
        raise BootstrapError("Native compiler supports neither C++20, C++17 nor C++14: " + compiler_path)
    command = [compiler_path, standard, optimization, "-DNDEBUG", str(cpp_path), "-o", str(output_path)]
    built = subprocess.run(command, text=True, capture_output=True)
    if built.returncode != 0:
        raise BootstrapError("Native C++ compilation failed:\n" + built.stderr)
    return str(output_path)

def run(path):
    p=pathlib.Path(path)
    if not p.exists(): raise SystemExit(f"Quantamania error: file not found: {p}")
    src=p.read_text(encoding='utf-8')
    # Load compiler modules and standard libraries before the selected entry point.
    project_root = p.parent.parent if p.parent.name in ('compiler','examples','tests','stdlib') else p.parent
    root_key = str(p.resolve())
    src = expand_imports(src, [p.parent, project_root], seen={root_key}, active=[(root_key, p.name)])
    src = support_source(project_root) + '\n' + src
    code=translate(src)
    ns={'__name__':'__main__', 'read_text': lambda name: pathlib.Path(name).read_text(encoding='utf-8'), '__qm_inclusive_range': qm_inclusive_range}
    exec(compile(code,str(p),'exec'),ns,ns)
    if 'main' in ns and callable(ns['main']): ns['main']()

if __name__=='__main__':
    parser = argparse.ArgumentParser(description="Temporary Quantamania bootstrap")
    parser.add_argument("source", help="Quantamania .qm source file")
    parser.add_argument("--native", action="store_true", help="generate C++20 and compile a native executable")
    parser.add_argument("-o", "--output", help="output executable path")
    parser.add_argument("--emit-cpp", help="also write generated C++ source to this path")
    parser.add_argument("--compiler", default="g++", help="C++ compiler executable")
    parser.add_argument("--opt", default="-O3", choices=["-O0", "-O1", "-O2", "-O3"], help="native optimization level")
    args = parser.parse_args()
    try:
        if args.native:
            result = run_native(args.source, args.output, args.compiler, args.opt, args.emit_cpp)
            print("Native executable created:", result)
        else:
            run(args.source)
    except Exception as e:
        print(f"Quantamania error: {e}", file=sys.stderr)
        raise SystemExit(1)

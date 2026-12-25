"""External smoke-test harness. Tests the .qm sources through the temporary bootstrap."""
from pathlib import Path
import subprocess, sys, tempfile, shutil
ROOT = Path(__file__).resolve().parents[1]
BOOT = ROOT / 'bootstrap' / 'quantamania_bootstrap.py'
CASES = [
    ('examples/sum_numbers.qm', '60'),
    ('examples/oop.qm', '80'),
    ('examples/phase1_core.qm', '4\n10\n40\n42\n6\n2'),
    ('tests/compiler_tests.qm', '7'),
    ('tests/semantic_forward_functions.qm', 'PASS inconsistent function return types rejected'),
    ('tests/semantic_parameter_types.qm', 'PASS unknown parameter type rejected'),
    ('tests/semantic_type_safety.qm', 'PASS rejects incompatible equality operands'),
    ('tests/qir_tests.qm', 'PASS flat QIR selector rejects malformed streams'),
    ('tests/bytecode_verifier_tests.qm', 'PASS bytecode verifier rejects invalid function target'),
    ('tests/cfg_tests.qm', 'PASS CFG rejects invalid branch targets'),
    ('tests/ssa_placement_tests.qm', 'PASS SSA placement finds loop-carried phi'),
    ('tests/explicit_value_ir_tests.qm', 'PASS EVIR creates a stack parameter at a diamond join'),
    ('examples/loops_arrays.qm', '10'),
    ('tests/statement_compiler_tests.qm', 'PASS recursive function frames and return'),
    ('compiler/main.qm', '42\n41'),
    ('tests/array_loop_bytecode_tests.qm', 'PASS semantic rejection of non-iterable for-loop value'),
    ('tests/array_mutation_bytecode_tests.qm', 'PASS runtime integer-index diagnostic for array assignment'),
    ('tests/vm_vector_matrix_parity.qm', 'PASS vm vector size mismatch diagnostic'),
    ('examples/array_mutation.qm', '99\n77'),
    ('tests/semantic_return_types.qm', 'PASS forward reference with typed return'),
    ('tests/semantic_real_numbers.qm', 'PASS real argument rejected by integer parameter'),
    ('tests/semantic_complex.qm', 'PASS real literal widens to complex return'),
    ('tests/semantic_vector_matrix.qm', 'PASS vector constructor argument rejected'),
    ('tests/semantic_namespace.qm', 'PASS namespace argument type rejected'),
    ('tests/semantic_math.qm', 'PASS math argument type rejected'),
    ('tests/semantic_ffi.qm', 'PASS FFI missing parameter type rejected'),
    ('tests/semantic_quantum.qm', 'PASS unknown quantum function rejected'),
    ('tests/semantic_vfx_game.qm', 'PASS vector division rejected'),
    ('tests/semantic_import.qm', 'PASS invalid import path rejected'),
    ('tests/semantic_buffer.qm', 'PASS buffer operator rejection'),
    ('tests/semantic_buffer_ops.qm', 'PASS non-buffer xor argument rejected'),
    ('tests/semantic_interface.qm', 'PASS non-implementing class assignment rejected'),
    ('tests/semantic_vector_iteration.qm', 'PASS scalar iteration rejected'),
    ('tests/semantic_numeric_indexing.qm', 'PASS non-numeric index rejected'),
    ('tests/field_libraries_scalar.qm', 'byte ok\n4\npower of two\n0.0\n1\n7\n5.0\n6.0'),
    ('tests/field_libraries_expanded_scalar.qm', '-0.2\n0.0\n1.0\n1\n1\n0\n1\n7\n0\n1\n16\n7\n2.0\nbit0\n5.0\n6.0\n5.0\n255\nin range\n0.5\n1.0\n0.5'),
    ('tests/domain_v047_scalar.qm', '131\n34\n69\n384\n4.90234375\n3\n1.09375\n1044\n1\n4100\n5\n1\n0\n1\n11\n22\n10\n8\n0\n1064\nring empty\nring full\n13'),
    ('tests/domain_v048_scalar.qm', '4.90234375\n1024\n124\nfirst\nlater\naligned\nunaligned\n-3\n5\n96\n1\n0\n0\n5\n50.0\n100.0\n10.0\n2.0\n1.0\n5.0'),
    ('tests/domain_v049_scalar.qm', '3.0\n7.0\n-1.0\n0.0\n1.0\n1.0\n1.0\n0.0\n1.0\n0.0\n4.0\n1\n1\n1\n0\n1\n3.0\n0.0\noverlap\nno overlap\neven\nodd\n13'),
    ('tests/domain_v050_scalar.qm', '8\naligned\nnot aligned\n0.5\n0.0\n1.0\n1.0\n2.0\n0\n1\n1\n0'),
    ('tests/domain_v051_scalar.qm', '10.0\n2.5\n3.0\n3.0\n5.0\nalive\ndead\n5.0\n0.0\n6.0\n50.0\nhigh\nlow\n32\nall ones\nnot all ones'),
    ('tests/domain_v052_scalar.qm', '180.0\napprox\nnot approx\n2.0\n1.0\n2.5\n3.0\ndead\nalive\nlow\n25.0'),
    ('tests/domain_v053_scalar.qm', '1\n0\n0\n1\n20.0\n0.5\n2.0\n256\n2304\nlast\nnot last\n5.0\n-5.0\n0\n8\nzero byte\n200\n0'),
    ('tests/domain_v054_scalar.qm', '27.0\n0.5\n0.0\n5.0\n50.0\n255\n20\n70\n0\n5.0\n3.0\n1.0\n1\n0\n1\n0\nin range\nout of range'),
    ('tests/domain_v055_scalar.qm', '7.0\nnear\nnot near\n1.0\neven\nnot even\nodd\n150.0\n0.75\n0.0\n6.0\n0.5\n0.0\nprintable\nnot printable'),
    ('tests/domain_v056_scalar.qm', '10.0\n0.0\n2.5\n3.0\n-3.0\n2.0\n2048.0\n1048576.0\n8.0\n10.0\n-1.0\n0.0\n1.0\n6.0\n9.0\ndigit\nnot digit\nupper\nnot upper\n1\n0\n1\n0'),
    ('tests/domain_v057_scalar.qm', '9.0\n0.25\n0.75\n1073741824.0\n10.0\n0.0\n6.0\n60.0\nlower\nnot lower\nspace\nnot space\n1\n0\n1\n0'),
    ('tests/domain_v058_scalar.qm', '10.0\n0.5\n1.0\n0.0\n5\n0\n10\n0.0\n5.0\n5.0\nhex\nhex2\nnot hex\n1\n0\n1\n0\n0.75'),
    ('tests/domain_v059_scalar.qm', '0.0\n1.0\n15.0\n3\n5\n6.0\n6.0\ncontrol\nnot control\n65\n65\n1\n0\n1.65\ncrit\nno crit'),
    ('tests/domain_v060_scalar.qm', '0.5\n0.0\n1.0\n2\n0\n5.0\n5.0\n5.0\nalnum\nnot alnum\n2\n0\n10.0\n10.0'),
    ('tests/domain_v061_scalar.qm', '25.0\n-5.0\n5.0\n3\n0\n20.0\n97\n97\n2\n1\n10.0\n0.25'),
    ('tests/domain_v062_scalar.qm', '3.0\n1.0\n0.0\nin range\nout of range\n20.0\npunct\nnot punct\n1\n0\n1000.0\nlevel up\nnot yet'),
    ('tests/domain_v063_scalar.qm', '3.0\n2.0\npositive\nnot positive\nnegative\n9.0\nws\nnot ws\n-5\n512.0\n75'),
    ('tests/domain_v064_scalar.qm', '3.0\n0.25\neven\nnot odd\n9.0\ncontrol\nnot control\n1\n0\n1.65\n7.0\n0.0'),
    ('tests/domain_v065_scalar.qm', '6.0\n-1\n0\n6.0\ngraphic\nnot graphic\n0\n25.0\n10\n9'),
    ('tests/domain_v066_scalar.qm', '24.0\nnonzero\nzero\n6.0\nblank\nnot blank\nhigh\nlow\n25.0\n7\n0'),
    ('tests/domain_v067_scalar.qm', '0.75\n0\n5\n1.0\nvisible\nnot visible\nlow\nnot low\n50.0\n7\n0'),
    ('tests/domain_v068_scalar.qm', '1.0\n0.0\n7\n24.0\nsep\nnot sep\n1\n0\n3600.0\nready\nnot ready'),
    ('tests/domain_v069_scalar.qm', '-1.75\n5\n2.0\nhex\nnot hex\n1\n0.6\nhas mana\nno mana'),
    ('tests/domain_v070_scalar.qm', '0.0\n0.5\nbetween\nnot between\n20.0\noct\nnot oct\n3\n0.25\ncan afford\ncannot afford'),
    ('tests/semantic_collections.qm', 'PASS collection argument type rejected'),
    ('tests/semantic_exceptions.qm', 'PASS try without catch rejected'),
    ('tests/vm_buffer.qm', 'PASS VM buffer_xor size mismatch diagnostic'),
    ('tests/vm_exceptions.qm', 'PASS VM unhandled exception diagnostic'),
    ('tests/assert_statement.qm', 'ok\nAssertion failed'),
    ('tests/loop_control.qm', '1\n2\n4\n5\ndone\n8\n1\n3\n4\nend'),
    ('tests/vm_loop_control.qm', 'PASS VM break/continue parity'),
    ('tests/semantic_loop_control.qm', 'PASS continue outside loop rejected'),
    ('tests/elif_statement.qm', 'B\nC\nF'),
    ('tests/vm_elif.qm', 'PASS VM elif parity'),
    ('tests/range_loop.qm', '8\n8\n2\n3\n4'),
    ('tests/vm_range_loop.qm', 'PASS VM range loop parity'),
    ('tests/semantic_range_loop.qm', 'PASS non-numeric range end rejected'),
    ('tests/range_step.qm', '16\n9\n4'),
    ('tests/vm_range_step.qm', 'PASS VM range step parity'),
    ('tests/semantic_range_step.qm', 'PASS non-numeric range step rejected'),
    ('tests/compound_assignment.qm', '3\n2.5\n12'),
    ('tests/vm_compound_assignment.qm', 'PASS VM compound assignment parity'),
    ('tests/semantic_compound_assignment.qm', 'PASS incompatible compound assignment rejected'),
    ('tests/native_oop.qm', 'Entity Warrior\n80'),
    ('tests/logical_operators.qm', 'and-ok\nor-ok\nprecedence-ok\ncompare-ok'),
    ('tests/semantic_logical_operators.qm', 'PASS non-boolean or rejected'),
    ('tests/vm_logical_operators.qm', 'PASS VM logical operator parity'),
    ('tests/membership_operators.qm', 'array-ok\narray-negative-ok\ntext-ok'),
    ('tests/semantic_membership.qm', 'PASS non-container membership rejected'),
    ('tests/vm_membership.qm', 'PASS VM membership parity'),
    ('tests/not_in_operator.qm', 'array-ok\narray-negative-ok\ntext-ok\ntext-negative-ok'),
    ('tests/semantic_not_in.qm', 'PASS non-container not in rejected'),
    ('tests/vm_not_in.qm', 'PASS VM not in parity'),
    ('tests/vfx_color_channels.qm', '0.25\n0.25\n0.625\n0.375\n0.5'),
    ('tests/game_motion_helpers.qm', '5.0\n0.0\npoint-inside\npoint-outside\ncircles-overlap\ncircles-separate\nrect-inside\nrect-outside'),
    ('tests/game_grid_helpers.qm', '1\n-1\n0\n2.75\n3.75\n2.5\n2.25\nTrue\nFalse'),
    ('tests/ml_metrics_optimizer.qm', '0.8\n0.75\n0.75\n0.75\n0.95\n0.125\n1.5'),
    ('tests/quantum_measurement_helpers.qm', '25.0\n0.0\n0.75\n0.0'),
    ('tests/quantum_statistics_helpers.qm', '0.5\n-0.5\n0.0\n1.0\n0.5\n1.0\n0.6\n0.0\n0.5\n25.0\n0.0'),
    ('tests/gpu_dispatch_helpers.qm', 'active\ninactive\n4.0\n0\n1024\n26\n75.0\n4\n13\n0\n136\n92\n0\n33\n65\n7\n0.75\n0.125\n0.625'),
    ('tests/processor_hdl_logic.qm', '0\n1\n1\n0\n1\n0\n1\n0\n0\n1\n15\n0\n1\n0\n1\n0'),
    ('tests/ml_loss_scalar.qm', '0.0\n2.0\n0.0'),
    ('tests/break_continue.qm', '1\n2\n4\n5\n23'),
    ('tests/control_flow_elif_loops.qm', 'two\n40\n1\n3\n4'),
    ('tests/bitwise_ops.qm', '8\n14\n48\n3\n-13\n12\nTrue\n1'),
    ('tests/compound_bitwise_assign.qm', '192\n207\n48\n12\n0\n7\n56'),
    ('tests/bitwise_xor_ops.qm', '6\n3\n0\nTrue\n6\n6'),
    ('tests/processor_bit_helpers.qm', '149\n178\n208\n5\n178\n178\n0\n255\n0\n8'),
    ('tests/processor_bit_helpers2.qm', '91\n1\n0\n2\n8\n0\n2\n8\n7'),
    ('tests/xor_operator.qm', 'PASS VM xor parity'),
]
failed = 0
smoke_failed = 0
for rel, expected in CASES:
    p = subprocess.run([sys.executable, str(BOOT), rel], cwd=ROOT, text=True, capture_output=True)
    ok = p.returncode == 0 and expected in p.stdout and 'FAIL' not in p.stdout
    print(('PASS' if ok else 'FAIL') + ' ' + rel)
    if not ok:
        failed += 1
        smoke_failed += 1
        print('stdout:', p.stdout)
        print('stderr:', p.stderr)
cycle = subprocess.run([sys.executable, str(BOOT), 'tests/import_cycle_a.qm'], cwd=ROOT, text=True, capture_output=True)
cycle_ok = cycle.returncode != 0 and 'Import cycle detected' in cycle.stderr
print(('PASS' if cycle_ok else 'FAIL') + ' import cycle rejected')
if not cycle_ok:
    failed += 1
    print('cycle stdout:', cycle.stdout)
    print('cycle stderr:', cycle.stderr)
# Native backend integration: .qm AST -> C++20 -> optimized executable.
compiler = shutil.which('g++') or shutil.which('clang++')
if compiler:
    try:
        check = subprocess.run([compiler, "--version"], capture_output=True, text=True)
        if check.returncode != 0:
            compiler = None
    except Exception:
        compiler = None
if compiler:
    with tempfile.TemporaryDirectory(prefix='quantamania-native-') as temp:
        exe = Path(temp) / ('native_test.exe' if sys.platform == 'win32' else 'native_test')
        cpp = Path(temp) / 'native_test.cpp'
        qir = Path(temp) / 'native_test.qir'
        build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_backend_input.qm', '-o', str(exe), '--emit-cpp', str(cpp), '--emit-qir', str(qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if build.returncode == 0:
            run = subprocess.run([str(exe)], cwd=ROOT, text=True, capture_output=True)
            ok = run.returncode == 0 and run.stdout.strip() == 'native-ok\n302' and cpp.exists() and qir.exists() and qir.read_text(encoding='utf-8').startswith('QIR|0.1\nBEGIN_NODE|PROGRAM')
            auto_name = 'auto_run.exe' if sys.platform == 'win32' else 'auto_run'
            build_only_name = 'build_only.exe' if sys.platform == 'win32' else 'build_only'
            auto_run = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_backend_input.qm', '-o', str(Path(temp) / auto_name), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
            auto_ok = auto_run.returncode == 0 and auto_run.stdout.strip() == 'native-ok\n302'
            build_only = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_backend_input.qm', '-o', str(Path(temp) / build_only_name), '--compiler', Path(compiler).name, '--build-only'], cwd=ROOT, text=True, capture_output=True)
            build_only_ok = build_only.returncode == 0 and Path(temp, build_only_name).exists() and build_only.stdout.strip() == ''
            ok = ok and auto_ok and build_only_ok
        else:
            ok = False
        print(('PASS' if ok else 'FAIL') + ' native C++20 compile-and-run')
        if not ok:
            print('build stdout:', build.stdout)
            print('build stderr:', build.stderr)
            if build.returncode == 0:
                print('run stdout:', run.stdout)
                print('run stderr:', run.stderr)
        failed += 0 if ok else 1
        array_exe = Path(temp) / ('native_arrays.exe' if sys.platform == 'win32' else 'native_arrays')
        array_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_arrays_loops.qm', '-o', str(array_exe), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if array_build.returncode == 0:
            array_run = subprocess.run([str(array_exe)], cwd=ROOT, text=True, capture_output=True)
            array_ok = array_run.returncode == 0 and array_run.stdout.strip() == '7\n5\n16'
        else:
            array_ok = False
        print(('PASS' if array_ok else 'FAIL') + ' native arrays/indexing/mutation/for/repeat')
        if not array_ok:
            print('array build stdout:', array_build.stdout)
            print('array build stderr:', array_build.stderr)
            if array_build.returncode == 0:
                print('array run stdout:', array_run.stdout)
                print('array run stderr:', array_run.stderr)
        failed += 0 if array_ok else 1
        optimized_exe = Path(temp) / ('qir_optimized.exe' if sys.platform == 'win32' else 'qir_optimized')
        optimized_dump = Path(temp) / 'optimized.qir'
        optimized_cpp = Path(temp) / 'optimized.cpp'
        optimized_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/qir_optimization_input.qm', '-o', str(optimized_exe), '--emit-qir', str(optimized_dump), '--emit-cpp', str(optimized_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if optimized_build.returncode == 0:
            optimized_run = subprocess.run([str(optimized_exe)], cwd=ROOT, text=True, capture_output=True)
            optimized_text = optimized_dump.read_text(encoding='utf-8') if optimized_dump.exists() else ''
            optimized_cpp_text = optimized_cpp.read_text(encoding='utf-8') if optimized_cpp.exists() else ''
            entry_marker = 'BEGIN_NODE|ENTRY|main'
            optimized_entry_text = optimized_text.split(entry_marker, 1)[-1] if entry_marker in optimized_text else ''
            optimized_ok = optimized_run.returncode == 0 and optimized_run.stdout.strip() == '42' and 'BEGIN_NODE|NUMBER|42|' in optimized_entry_text and 'BEGIN_NODE|BINARY|*|' not in optimized_entry_text and 'auto answer = 42;' in optimized_cpp_text and '6 * 7' not in optimized_cpp_text
        else:
            optimized_ok = False
        print(('PASS' if optimized_ok else 'FAIL') + ' optimized QIR native pipeline')
        if not optimized_ok:
            print('optimized build stdout:', optimized_build.stdout)
            print('optimized build stderr:', optimized_build.stderr)
            if optimized_build.returncode == 0:
                print('optimized run stdout:', optimized_run.stdout)
                print('optimized QIR:', optimized_text)
        failed += 0 if optimized_ok else 1
        ret_exe = Path(temp) / ('native_return_types.exe' if sys.platform == 'win32' else 'native_return_types')
        ret_cpp = Path(temp) / 'native_return_types.cpp'
        ret_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_return_types_input.qm', '-o', str(ret_exe), '--emit-cpp', str(ret_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if ret_build.returncode == 0:
            ret_run = subprocess.run([str(ret_exe)], cwd=ROOT, text=True, capture_output=True)
            ret_cpp_text = ret_cpp.read_text(encoding='utf-8') if ret_cpp.exists() else ''
            ret_ok = (ret_run.returncode == 0 and ret_run.stdout.strip() == 'void-ok\n40\n41'
                      and 'void announce(std::string message)' in ret_cpp_text
                      and 'std::vector<long long> make_pair(long long start)' in ret_cpp_text
                      and 'return {};' in ret_cpp_text)
        else:
            ret_run = None
            ret_cpp_text = ''
            ret_ok = False
        print(('PASS' if ret_ok else 'FAIL') + ' native typed returns/parameters and void bare return')
        if not ret_ok:
            print('return-types build stdout:', ret_build.stdout)
            print('return-types build stderr:', ret_build.stderr)
            if ret_run is not None:
                print('return-types run stdout:', ret_run.stdout)
                print('return-types cpp:', ret_cpp_text)
        failed += 0 if ret_ok else 1
        bad_name = 'native_unsupported.exe' if sys.platform == 'win32' else 'native_unsupported'
        bad_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_return_types_unsupported.qm', '-o', str(Path(temp) / bad_name), '--compiler', Path(compiler).name, '--build-only'], cwd=ROOT, text=True, capture_output=True)
        bad_ok = bad_build.returncode != 0 and "C++ backend does not support type 'object'" in bad_build.stderr
        print(('PASS' if bad_ok else 'FAIL') + ' native backend rejects unsupported return type')
        if not bad_ok:
            print('unsupported build stdout:', bad_build.stdout)
            print('unsupported build stderr:', bad_build.stderr)
        failed += 0 if bad_ok else 1
        real_exe = Path(temp) / ('native_real.exe' if sys.platform == 'win32' else 'native_real')
        real_cpp = Path(temp) / 'native_real.cpp'
        real_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_real_numbers.qm', '-o', str(real_exe), '--emit-cpp', str(real_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if real_build.returncode == 0:
            real_run = subprocess.run([str(real_exe)], cwd=ROOT, text=True, capture_output=True)
            real_cpp_text = real_cpp.read_text(encoding='utf-8') if real_cpp.exists() else ''
            real_ok = (real_run.returncode == 0 and real_run.stdout.strip() == '3.5\n12'
                       and 'double half(double x)' in real_cpp_text
                       and 'double area(double radius)' in real_cpp_text
                       and 'return 0.0;' in real_cpp_text)
        else:
            real_run = None
            real_cpp_text = ''
            real_ok = False
        print(('PASS' if real_ok else 'FAIL') + ' native real (floating-point) scalars')
        if not real_ok:
            print('real build stdout:', real_build.stdout)
            print('real build stderr:', real_build.stderr)
            if real_run is not None:
                print('real run stdout:', real_run.stdout)
                print('real cpp:', real_cpp_text)
        failed += 0 if real_ok else 1
        interop_exe = Path(temp) / ('native_interop.exe' if sys.platform == 'win32' else 'native_interop')
        interop_cpp = Path(temp) / 'native_interop.cpp'
        interop_qir = Path(temp) / 'native_interop.qir'
        interop_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_cpp_interop.qm', '-o', str(interop_exe), '--emit-cpp', str(interop_cpp), '--emit-qir', str(interop_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if interop_build.returncode == 0:
            interop_run = subprocess.run([str(interop_exe)], cwd=ROOT, text=True, capture_output=True)
            interop_cpp_text = interop_cpp.read_text(encoding='utf-8') if interop_cpp.exists() else ''
            interop_qir_text = interop_qir.read_text(encoding='utf-8') if interop_qir.exists() else ''
            interop_ok = (interop_run.returncode == 0 and interop_run.stdout.strip() == '4\nraw-ok'
                          and 'std::sqrt(16.0)' in interop_cpp_text
                          and 'CPP_EXPR' in interop_qir_text and 'CPP_CODE' in interop_qir_text and 'CPP_INCLUDE' in interop_qir_text)
        else:
            interop_run = None
            interop_cpp_text = ''
            interop_qir_text = ''
            interop_ok = False
        print(('PASS' if interop_ok else 'FAIL') + ' native C++ interop (include/code/expr via QIR)')
        if not interop_ok:
            print('interop build stdout:', interop_build.stdout)
            print('interop build stderr:', interop_build.stderr)
            if interop_run is not None:
                print('interop run stdout:', interop_run.stdout)
                print('interop cpp:', interop_cpp_text)
                print('interop qir:', interop_qir_text)
        failed += 0 if interop_ok else 1
        oop_exe = Path(temp) / ('native_oop.exe' if sys.platform == 'win32' else 'native_oop')
        oop_cpp = Path(temp) / 'native_oop.cpp'
        oop_qir = Path(temp) / 'native_oop.qir'
        oop_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_oop.qm', '-o', str(oop_exe), '--emit-cpp', str(oop_cpp), '--emit-qir', str(oop_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if oop_build.returncode == 0:
            oop_run = subprocess.run([str(oop_exe)], cwd=ROOT, text=True, capture_output=True)
            oop_cpp_text = oop_cpp.read_text(encoding='utf-8') if oop_cpp.exists() else ''
            oop_qir_text = oop_qir.read_text(encoding='utf-8') if oop_qir.exists() else ''
            oop_ok = (oop_run.returncode == 0 and oop_run.stdout.strip() == 'Entity Warrior\n80'
                      and 'struct Entity' in oop_cpp_text
                      and 'struct Player : Entity' in oop_cpp_text
                      and 'Player(std::string name) : Entity(name)' in oop_cpp_text
                      and 'std::string describe()' in oop_cpp_text
                      and 'void damage(long long amount)' in oop_cpp_text
                      and 'BEGIN_NODE|CLASS' in oop_qir_text
                      and 'BEGIN_NODE|METHOD' in oop_qir_text
                      and 'BEGIN_NODE|MEMBER' in oop_qir_text)
        else:
            oop_run = None
            oop_cpp_text = ''
            oop_qir_text = ''
            oop_ok = False
        print(('PASS' if oop_ok else 'FAIL') + ' native OOP (classes/inheritance/constructors/methods via QIR)')
        if not oop_ok:
            print('oop build stdout:', oop_build.stdout)
            print('oop build stderr:', oop_build.stderr)
            if oop_run is not None:
                print('oop run stdout:', oop_run.stdout)
                print('oop cpp:', oop_cpp_text)
                print('oop qir:', oop_qir_text)
        failed += 0 if oop_ok else 1
        complex_exe = Path(temp) / ('native_complex.exe' if sys.platform == 'win32' else 'native_complex')
        complex_cpp = Path(temp) / 'native_complex.cpp'
        complex_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_complex.qm', '-o', str(complex_exe), '--emit-cpp', str(complex_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if complex_build.returncode == 0:
            complex_run = subprocess.run([str(complex_exe)], cwd=ROOT, text=True, capture_output=True)
            complex_cpp_text = complex_cpp.read_text(encoding='utf-8') if complex_cpp.exists() else ''
            complex_ok = (complex_run.returncode == 0
                          and complex_run.stdout.strip() == '1.5-2i\n3.5+1i\n9+0.5i\n3.5+1i'
                          and '#include <complex>' in complex_cpp_text
                          and 'std::complex<double> add(std::complex<double> a, std::complex<double> b)' in complex_cpp_text
                          and 'std::complex<double>(1.5, (-2.0))' in complex_cpp_text)
        else:
            complex_run = None
            complex_cpp_text = ''
            complex_ok = False
        print(('PASS' if complex_ok else 'FAIL') + ' native complex scalars and arithmetic')
        if not complex_ok:
            print('complex build stdout:', complex_build.stdout)
            print('complex build stderr:', complex_build.stderr)
            if complex_run is not None:
                print('complex run stdout:', complex_run.stdout)
                print('complex cpp:', complex_cpp_text)
        failed += 0 if complex_ok else 1
        vm_exe = Path(temp) / ('native_vector_matrix.exe' if sys.platform == 'win32' else 'native_vector_matrix')
        vm_cpp = Path(temp) / 'native_vector_matrix.cpp'
        vm_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_vector_matrix.qm', '-o', str(vm_exe), '--emit-cpp', str(vm_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if vm_build.returncode == 0:
            vm_run = subprocess.run([str(vm_exe)], cwd=ROOT, text=True, capture_output=True)
            vm_cpp_text = vm_cpp.read_text(encoding='utf-8') if vm_cpp.exists() else ''
            vm_ok = (vm_run.returncode == 0
                     and vm_run.stdout.strip() == '[1, 2, 3]\n[5, 7, 9]\n32\n[[1, 2], [3, 4]]\n[[19, 22], [43, 50]]\n[50, 110]'
                     and 'qm_vector_add(' in vm_cpp_text
                     and 'qm_vector_dot(' in vm_cpp_text
                     and 'qm_matrix_mul(' in vm_cpp_text
                     and 'qm_matrix_vector_mul(' in vm_cpp_text
                     and 'std::vector<std::vector<double>>' in vm_cpp_text)
        else:
            vm_run = None
            vm_cpp_text = ''
            vm_ok = False
        print(('PASS' if vm_ok else 'FAIL') + ' native vector/matrix construction and arithmetic')
        if not vm_ok:
            print('vector/matrix build stdout:', vm_build.stdout)
            print('vector/matrix build stderr:', vm_build.stderr)
            if vm_run is not None:
                print('vector/matrix run stdout:', vm_run.stdout)
                print('vector/matrix cpp:', vm_cpp_text)
        failed += 0 if vm_ok else 1
        ns_exe = Path(temp) / ('native_namespace.exe' if sys.platform == 'win32' else 'native_namespace')
        ns_cpp = Path(temp) / 'native_namespace.cpp'
        ns_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_namespace.qm', '-o', str(ns_exe), '--emit-cpp', str(ns_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if ns_build.returncode == 0:
            ns_run = subprocess.run([str(ns_exe)], cwd=ROOT, text=True, capture_output=True)
            ns_cpp_text = ns_cpp.read_text(encoding='utf-8') if ns_cpp.exists() else ''
            ns_ok = (ns_run.returncode == 0
                     and ns_run.stdout.strip() == '9\n10'
                     and 'namespace vmath {' in ns_cpp_text
                     and 'double square(double x)' in ns_cpp_text
                     and 'double blend(double a, double b)' in ns_cpp_text
                     and 'vmath::square(3.0)' in ns_cpp_text
                     and 'vmath::blend(2.0, 4.0)' in ns_cpp_text)
        else:
            ns_run = None
            ns_cpp_text = ''
            ns_ok = False
        print(('PASS' if ns_ok else 'FAIL') + ' native namespace DSL calls')
        if not ns_ok:
            print('namespace build stdout:', ns_build.stdout)
            print('namespace build stderr:', ns_build.stderr)
            if ns_run is not None:
                print('namespace run stdout:', ns_run.stdout)
                print('namespace cpp:', ns_cpp_text)
        failed += 0 if ns_ok else 1
        math_exe = Path(temp) / ('native_math.exe' if sys.platform == 'win32' else 'native_math')
        math_cpp = Path(temp) / 'native_math.cpp'
        math_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_math.qm', '-o', str(math_exe), '--emit-cpp', str(math_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if math_build.returncode == 0:
            math_run = subprocess.run([str(math_exe)], cwd=ROOT, text=True, capture_output=True)
            math_cpp_text = math_cpp.read_text(encoding='utf-8') if math_cpp.exists() else ''
            math_ok = (math_run.returncode == 0
                       and math_run.stdout.strip() == '9\n7\n19\n[6, 9]\n5'
                       and 'namespace math {' in math_cpp_text
                       and 'long long qm_len(const T& value) {' in math_cpp_text
                       and 'long long collection_count(std::vector<double> items)' in math_cpp_text
                       and 'math::square(3.0)' in math_cpp_text
                       and 'math::dot(a, b)' in math_cpp_text
                       and 'math::vec_add(a, b)' in math_cpp_text
                       and 'math::norm(' in math_cpp_text)
        else:
            math_run = None
            math_cpp_text = ''
            math_ok = False
        print(('PASS' if math_ok else 'FAIL') + ' native math standard namespace library')
        if not math_ok:
            print('math build stdout:', math_build.stdout)
            print('math build stderr:', math_build.stderr)
            if math_run is not None:
                print('math run stdout:', math_run.stdout)
                print('math cpp:', math_cpp_text)
        failed += 0 if math_ok else 1
        ffi_exe = Path(temp) / ('native_ffi.exe' if sys.platform == 'win32' else 'native_ffi')
        ffi_cpp = Path(temp) / 'native_ffi.cpp'
        ffi_qir = Path(temp) / 'native_ffi.qir'
        ffi_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_ffi.qm', '-o', str(ffi_exe), '--emit-cpp', str(ffi_cpp), '--emit-qir', str(ffi_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if ffi_build.returncode == 0:
            ffi_run = subprocess.run([str(ffi_exe)], cwd=ROOT, text=True, capture_output=True)
            ffi_cpp_text = ffi_cpp.read_text(encoding='utf-8') if ffi_cpp.exists() else ''
            ffi_qir_text = ffi_qir.read_text(encoding='utf-8') if ffi_qir.exists() else ''
            ffi_ok = (ffi_run.returncode == 0
                      and ffi_run.stdout.strip() == '4\n9'
                      and '#include <cmath>' in ffi_cpp_text
                      and 'double c_sqrt(double x)' in ffi_cpp_text
                      and 'return std::sqrt(x);' in ffi_cpp_text
                      and 'long long c_abs(long long x)' in ffi_cpp_text
                      and 'return std::abs(x);' in ffi_cpp_text
                      and 'CPP_EXPR' in ffi_qir_text)
        else:
            ffi_run = None
            ffi_cpp_text = ''
            ffi_qir_text = ''
            ffi_ok = False
        print(('PASS' if ffi_ok else 'FAIL') + ' native typed C++ FFI symbol bindings')
        if not ffi_ok:
            print('ffi build stdout:', ffi_build.stdout)
            print('ffi build stderr:', ffi_build.stderr)
            if ffi_run is not None:
                print('ffi run stdout:', ffi_run.stdout)
                print('ffi cpp:', ffi_cpp_text)
                print('ffi qir:', ffi_qir_text)
        failed += 0 if ffi_ok else 1
        quantum_exe = Path(temp) / ('native_quantum.exe' if sys.platform == 'win32' else 'native_quantum')
        quantum_cpp = Path(temp) / 'native_quantum.cpp'
        quantum_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_quantum.qm', '-o', str(quantum_exe), '--emit-cpp', str(quantum_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if quantum_build.returncode == 0:
            quantum_run = subprocess.run([str(quantum_exe)], cwd=ROOT, text=True, capture_output=True)
            quantum_cpp_text = quantum_cpp.read_text(encoding='utf-8') if quantum_cpp.exists() else ''
            quantum_ok = (quantum_run.returncode == 0
                          and quantum_run.stdout.strip() == '3+4i\n3-4i\n25\n0.36\n0.64\n[0.8, 0.6]'
                          and 'namespace quantum {' in quantum_cpp_text
                          and 'std::complex<double> conj(std::complex<double> z)' in quantum_cpp_text
                          and 'double prob(std::complex<double> z)' in quantum_cpp_text
                          and 'std::vector<double> apply_u(std::vector<std::vector<double>> gate, std::vector<double> state)' in quantum_cpp_text
                          and 'quantum::prob(z)' in quantum_cpp_text
                          and 'quantum::apply_u(gate, psi)' in quantum_cpp_text)
        else:
            quantum_run = None
            quantum_cpp_text = ''
            quantum_ok = False
        print(('PASS' if quantum_ok else 'FAIL') + ' native quantum DSL helpers')
        if not quantum_ok:
            print('quantum build stdout:', quantum_build.stdout)
            print('quantum build stderr:', quantum_build.stderr)
            if quantum_run is not None:
                print('quantum run stdout:', quantum_run.stdout)
                print('quantum cpp:', quantum_cpp_text)
        failed += 0 if quantum_ok else 1
        vfx_game_exe = Path(temp) / ('native_vfx_game.exe' if sys.platform == 'win32' else 'native_vfx_game')
        vfx_game_cpp = Path(temp) / 'native_vfx_game.cpp'
        vfx_game_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_vfx_game.qm', '-o', str(vfx_game_exe), '--emit-cpp', str(vfx_game_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if vfx_game_build.returncode == 0:
            vfx_game_run = subprocess.run([str(vfx_game_exe)], cwd=ROOT, text=True, capture_output=True)
            vfx_game_cpp_text = vfx_game_cpp.read_text(encoding='utf-8') if vfx_game_cpp.exists() else ''
            vfx_game_ok = (vfx_game_run.returncode == 0
                           and vfx_game_run.stdout.strip() == '[0.5, 0.25, 0.5]\n[1, 0.5, 1]\n0.5\n0\n5\n[1.5, 2]\n70\n1'
                           and 'namespace vfx {' in vfx_game_cpp_text
                           and 'namespace game {' in vfx_game_cpp_text
                           and 'qm_vector_scale(' in vfx_game_cpp_text
                           and 'vfx::mix(a, b, 0.5)' in vfx_game_cpp_text
                           and 'game::distance(p, target)' in vfx_game_cpp_text
                           and 'std::sin(x)' in vfx_game_cpp_text
                           and 'std::floor(x)' in vfx_game_cpp_text)
        else:
            vfx_game_run = None
            vfx_game_cpp_text = ''
            vfx_game_ok = False
        print(('PASS' if vfx_game_ok else 'FAIL') + ' native VFX/game helper libraries and vector scaling')
        if not vfx_game_ok:
            print('vfx/game build stdout:', vfx_game_build.stdout)
            print('vfx/game build stderr:', vfx_game_build.stderr)
            if vfx_game_run is not None:
                print('vfx/game run stdout:', vfx_game_run.stdout)
                print('vfx/game cpp:', vfx_game_cpp_text)
        failed += 0 if vfx_game_ok else 1
        import_exe = Path(temp) / ('native_import.exe' if sys.platform == 'win32' else 'native_import')
        import_cpp = Path(temp) / 'native_import.cpp'
        import_qir = Path(temp) / 'native_import.qir'
        import_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_import.qm', '-o', str(import_exe), '--emit-cpp', str(import_cpp), '--emit-qir', str(import_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if import_build.returncode == 0:
            import_run = subprocess.run([str(import_exe)], cwd=ROOT, text=True, capture_output=True)
            import_cpp_text = import_cpp.read_text(encoding='utf-8') if import_cpp.exists() else ''
            import_qir_text = import_qir.read_text(encoding='utf-8') if import_qir.exists() else ''
            import_ok = (import_run.returncode == 0
                         and import_run.stdout.strip() == '42'
                         and 'namespace imported {' in import_cpp_text
                         and 'long long triple(long long x)' in import_cpp_text
                         and 'imported::triple(14)' in import_cpp_text
                         and 'BEGIN_NODE|IMPORT|' not in import_qir_text)
        else:
            import_run = None
            import_cpp_text = ''
            import_qir_text = ''
            import_ok = False
        print(('PASS' if import_ok else 'FAIL') + ' native textual source import')
        if not import_ok:
            print('import build stdout:', import_build.stdout)
            print('import build stderr:', import_build.stderr)
            if import_run is not None:
                print('import run stdout:', import_run.stdout)
                print('import cpp:', import_cpp_text)
                print('import qir:', import_qir_text)
        failed += 0 if import_ok else 1
        buffer_exe = Path(temp) / ('native_buffer.exe' if sys.platform == 'win32' else 'native_buffer')
        buffer_cpp = Path(temp) / 'native_buffer.cpp'
        buffer_qir = Path(temp) / 'native_buffer.qir'
        buffer_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_buffer.qm', '-o', str(buffer_exe), '--emit-cpp', str(buffer_cpp), '--emit-qir', str(buffer_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if buffer_build.returncode == 0:
            buffer_run = subprocess.run([str(buffer_exe)], cwd=ROOT, text=True, capture_output=True)
            buffer_cpp_text = buffer_cpp.read_text(encoding='utf-8') if buffer_cpp.exists() else ''
            buffer_qir_text = buffer_qir.read_text(encoding='utf-8') if buffer_qir.exists() else ''
            buffer_ok = (buffer_run.returncode == 0
                         and buffer_run.stdout.strip() == '200\n255\n3'
                         and 'using qm_buffer = std::vector<long long>;' in buffer_cpp_text
                         and 'qm_make_buffer(' in buffer_cpp_text
                         and 'qm_buffer_set(' in buffer_cpp_text
                         and 'BEGIN_NODE|CALL||' in buffer_qir_text
                         and 'BEGIN_NODE|NAME|buffer|' in buffer_qir_text)
        else:
            buffer_run = None
            buffer_cpp_text = ''
            buffer_qir_text = ''
            buffer_ok = False
        print(('PASS' if buffer_ok else 'FAIL') + ' native safe byte buffers')
        if not buffer_ok:
            print('buffer build stdout:', buffer_build.stdout)
            print('buffer build stderr:', buffer_build.stderr)
            if buffer_run is not None:
                print('buffer run stdout:', buffer_run.stdout)
                print('buffer cpp:', buffer_cpp_text)
                print('buffer qir:', buffer_qir_text)
        failed += 0 if buffer_ok else 1
        buffer_ops_exe = Path(temp) / ('native_buffer_ops.exe' if sys.platform == 'win32' else 'native_buffer_ops')
        buffer_ops_cpp = Path(temp) / 'native_buffer_ops.cpp'
        buffer_ops_qir = Path(temp) / 'native_buffer_ops.qir'
        buffer_ops_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_buffer_ops.qm', '-o', str(buffer_ops_exe), '--emit-cpp', str(buffer_ops_cpp), '--emit-qir', str(buffer_ops_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if buffer_ops_build.returncode == 0:
            buffer_ops_run = subprocess.run([str(buffer_ops_exe)], cwd=ROOT, text=True, capture_output=True)
            buffer_ops_cpp_text = buffer_ops_cpp.read_text(encoding='utf-8') if buffer_ops_cpp.exists() else ''
            buffer_ops_qir_text = buffer_ops_qir.read_text(encoding='utf-8') if buffer_ops_qir.exists() else ''
            buffer_ops_ok = (buffer_ops_run.returncode == 0
                             and buffer_ops_run.stdout.strip() == '2\n6\n0\n4\n7\n2\n2\n255\n0\n258'
                             and 'qm_buffer_append(' in buffer_ops_cpp_text
                             and 'qm_buffer_slice(' in buffer_ops_cpp_text
                             and 'qm_buffer_xor(' in buffer_ops_cpp_text
                             and 'qm_buffer_equal(' in buffer_ops_cpp_text
                             and 'BEGIN_NODE|NAME|buffer_xor|' in buffer_ops_qir_text
                             and 'BEGIN_NODE|NAME|buffer_slice|' in buffer_ops_qir_text)
        else:
            buffer_ops_run = None
            buffer_ops_cpp_text = ''
            buffer_ops_qir_text = ''
            buffer_ops_ok = False
        print(('PASS' if buffer_ops_ok else 'FAIL') + ' native buffer operations and iteration')
        if not buffer_ops_ok:
            print('buffer ops build stdout:', buffer_ops_build.stdout)
            print('buffer ops build stderr:', buffer_ops_build.stderr)
            if buffer_ops_run is not None:
                print('buffer ops run stdout:', buffer_ops_run.stdout)
                print('buffer ops cpp:', buffer_ops_cpp_text)
                print('buffer ops qir:', buffer_ops_qir_text)
        failed += 0 if buffer_ops_ok else 1
        interface_exe = Path(temp) / ('native_interface.exe' if sys.platform == 'win32' else 'native_interface')
        interface_cpp = Path(temp) / 'native_interface.cpp'
        interface_qir = Path(temp) / 'native_interface.qir'
        interface_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_interface.qm', '-o', str(interface_exe), '--emit-cpp', str(interface_cpp), '--emit-qir', str(interface_qir), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if interface_build.returncode == 0:
            interface_run = subprocess.run([str(interface_exe)], cwd=ROOT, text=True, capture_output=True)
            interface_cpp_text = interface_cpp.read_text(encoding='utf-8') if interface_cpp.exists() else ''
            interface_qir_text = interface_qir.read_text(encoding='utf-8') if interface_qir.exists() else ''
            interface_ok = (interface_run.returncode == 0
                            and interface_run.stdout.strip() == '12\n9'
                            and 'struct Shape' in interface_cpp_text
                            and 'virtual double area() = 0;' in interface_cpp_text
                            and 'struct Circle : Shape' in interface_cpp_text
                            and 'double area() override' in interface_cpp_text
                            and 'Shape* a = new Circle(' in interface_cpp_text
                            and 'a->area()' in interface_cpp_text
                            and 'BEGIN_NODE|INTERFACE|Shape' in interface_qir_text
                            and 'BEGIN_NODE|METHOD|area' in interface_qir_text)
        else:
            interface_run = None
            interface_cpp_text = ''
            interface_qir_text = ''
            interface_ok = False
        print(('PASS' if interface_ok else 'FAIL') + ' native interface virtual dispatch')
        if not interface_ok:
            print('interface build stdout:', interface_build.stdout)
            print('interface build stderr:', interface_build.stderr)
            if interface_run is not None:
                print('interface run stdout:', interface_run.stdout)
                print('interface cpp:', interface_cpp_text)
                print('interface qir:', interface_qir_text)
        failed += 0 if interface_ok else 1
        vector_iter_exe = Path(temp) / ('native_vector_iteration.exe' if sys.platform == 'win32' else 'native_vector_iteration')
        vector_iter_cpp = Path(temp) / 'native_vector_iteration.cpp'
        vector_iter_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_vector_iteration.qm', '-o', str(vector_iter_exe), '--emit-cpp', str(vector_iter_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if vector_iter_build.returncode == 0:
            vector_iter_run = subprocess.run([str(vector_iter_exe)], cwd=ROOT, text=True, capture_output=True)
            vector_iter_cpp_text = vector_iter_cpp.read_text(encoding='utf-8') if vector_iter_cpp.exists() else ''
            vector_iter_ok = (vector_iter_run.returncode == 0
                              and vector_iter_run.stdout.strip() == '3\n7\n6'
                              and 'for (const auto& value : values)' in vector_iter_cpp_text
                              and 'for (const auto& row : grid)' in vector_iter_cpp_text
                              and 'for (const auto& cell : row)' in vector_iter_cpp_text)
        else:
            vector_iter_run = None
            vector_iter_cpp_text = ''
            vector_iter_ok = False
        print(('PASS' if vector_iter_ok else 'FAIL') + ' native vector and matrix iteration')
        if not vector_iter_ok:
            print('vector iteration build stdout:', vector_iter_build.stdout)
            print('vector iteration build stderr:', vector_iter_build.stderr)
            if vector_iter_run is not None:
                print('vector iteration run stdout:', vector_iter_run.stdout)
                print('vector iteration cpp:', vector_iter_cpp_text)
        failed += 0 if vector_iter_ok else 1
        indexing_exe = Path(temp) / ('native_numeric_indexing.exe' if sys.platform == 'win32' else 'native_numeric_indexing')
        indexing_cpp = Path(temp) / 'native_numeric_indexing.cpp'
        indexing_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_numeric_indexing.qm', '-o', str(indexing_exe), '--emit-cpp', str(indexing_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if indexing_build.returncode == 0:
            indexing_run = subprocess.run([str(indexing_exe)], cwd=ROOT, text=True, capture_output=True)
            indexing_cpp_text = indexing_cpp.read_text(encoding='utf-8') if indexing_cpp.exists() else ''
            indexing_ok = (indexing_run.returncode == 0
                           and indexing_run.stdout.strip() == '1\n[1, 9, 3]\n3\n[1, 8]\n[3, 4]'
                           and 'qm_index(values, 0)' in indexing_cpp_text
                           and 'qm_index(grid, 1)' in indexing_cpp_text
                           and 'qm_index(qm_index(grid, 0), 1) = ' in indexing_cpp_text)
        else:
            indexing_run = None
            indexing_cpp_text = ''
            indexing_ok = False
        print(('PASS' if indexing_ok else 'FAIL') + ' native dense numeric indexing')
        if not indexing_ok:
            print('numeric indexing build stdout:', indexing_build.stdout)
            print('numeric indexing build stderr:', indexing_build.stderr)
            if indexing_run is not None:
                print('numeric indexing run stdout:', indexing_run.stdout)
                print('numeric indexing cpp:', indexing_cpp_text)
        failed += 0 if indexing_ok else 1
        field_exe = Path(temp) / ('native_field_libraries.exe' if sys.platform == 'win32' else 'native_field_libraries')
        field_cpp = Path(temp) / 'native_field_libraries.cpp'
        field_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/field_libraries.qm', '-o', str(field_exe), '--emit-cpp', str(field_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if field_build.returncode == 0:
            field_run = subprocess.run([str(field_exe)], cwd=ROOT, text=True, capture_output=True)
            field_cpp_text = field_cpp.read_text(encoding='utf-8') if field_cpp.exists() else ''
            field_ok = (field_run.returncode == 0
                        and field_run.stdout.strip() == '6\n2\n2\nbyte ok\n4\npower of two\n0\n2\n1\n7\n5\n6'
                        and 'namespace security {' in field_cpp_text
                        and 'namespace sys {' in field_cpp_text
                        and 'namespace ml {' in field_cpp_text
                        and 'namespace hdl {' in field_cpp_text
                        and 'namespace nano {' in field_cpp_text
                        and 'security::xor_mask' in field_cpp_text
                        and 'ml::mean' in field_cpp_text)
        else:
            field_run = None
            field_cpp_text = ''
            field_ok = False
        print(('PASS' if field_ok else 'FAIL') + ' native field libraries')
        if not field_ok:
            print('field libraries build stdout:', field_build.stdout)
            print('field libraries build stderr:', field_build.stderr)
            if field_run is not None:
                print('field libraries run stdout:', field_run.stdout)
                print('field libraries cpp:', field_cpp_text)
        failed += 0 if field_ok else 1
        collections_exe = Path(temp) / ('native_collections.exe' if sys.platform == 'win32' else 'native_collections')
        collections_cpp = Path(temp) / 'native_collections.cpp'
        collections_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_collections.qm', '-o', str(collections_exe), '--emit-cpp', str(collections_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if collections_build.returncode == 0:
            collections_run = subprocess.run([str(collections_exe)], cwd=ROOT, text=True, capture_output=True)
            collections_cpp_text = collections_cpp.read_text(encoding='utf-8') if collections_cpp.exists() else ''
            collections_ok = (collections_run.returncode == 0
                              and collections_run.stdout.strip() == '3\n8\n4\n1\n8\n5'
                              and 'namespace collections {' in collections_cpp_text
                              and 'collections::count(values)' in collections_cpp_text
                              and 'collections::trace(grid)' in collections_cpp_text
                              and 'qm_index(qm_index(values, index), index)' in collections_cpp_text)
        else:
            collections_run = None
            collections_cpp_text = ''
            collections_ok = False
        print(('PASS' if collections_ok else 'FAIL') + ' native collection helpers')
        if not collections_ok:
            print('collection helpers build stdout:', collections_build.stdout)
            print('collection helpers build stderr:', collections_build.stderr)
            if collections_run is not None:
                print('collection helpers run stdout:', collections_run.stdout)
                print('collection helpers cpp:', collections_cpp_text)
        failed += 0 if collections_ok else 1
        exceptions_exe = Path(temp) / ('native_exceptions.exe' if sys.platform == 'win32' else 'native_exceptions')
        exceptions_cpp = Path(temp) / 'native_exceptions.cpp'
        exceptions_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_exceptions.qm', '-o', str(exceptions_exe), '--emit-cpp', str(exceptions_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if exceptions_build.returncode == 0:
            exceptions_run = subprocess.run([str(exceptions_exe)], cwd=ROOT, text=True, capture_output=True)
            exceptions_cpp_text = exceptions_cpp.read_text(encoding='utf-8') if exceptions_cpp.exists() else ''
            exceptions_ok = (exceptions_run.returncode == 0
                             and exceptions_run.stdout.strip() == '8\nnegative value\ngeneric catch'
                             and 'throw std::runtime_error("negative value");' in exceptions_cpp_text
                             and '} catch (const std::exception& qm_active_exception) {' in exceptions_cpp_text
                             and 'std::string failure = qm_active_exception.what();' in exceptions_cpp_text)
        else:
            exceptions_run = None
            exceptions_cpp_text = ''
            exceptions_ok = False
        print(('PASS' if exceptions_ok else 'FAIL') + ' native exception handling')
        if not exceptions_ok:
            print('exceptions build stdout:', exceptions_build.stdout)
            print('exceptions build stderr:', exceptions_build.stderr)
            if exceptions_run is not None:
                print('exceptions run stdout:', exceptions_run.stdout)
                print('exceptions cpp:', exceptions_cpp_text)
        failed += 0 if exceptions_ok else 1

        assert_exe = Path(temp) / ('native_assert.exe' if sys.platform == 'win32' else 'native_assert')
        assert_cpp = Path(temp) / 'native_assert.cpp'
        assert_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/assert_statement.qm', '-o', str(assert_exe), '--emit-cpp', str(assert_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if assert_build.returncode == 0:
            assert_run = subprocess.run([str(assert_exe)], cwd=ROOT, text=True, capture_output=True)
            assert_cpp_text = assert_cpp.read_text(encoding='utf-8') if assert_cpp.exists() else ''
            assert_ok = (assert_run.returncode == 0
                         and assert_run.stdout.strip() == 'ok\nAssertion failed'
                         and 'Assertion failed' in assert_cpp_text)
        else:
            assert_run = None
            assert_cpp_text = ''
            assert_ok = False
        print(('PASS' if assert_ok else 'FAIL') + ' native assert statement')
        if not assert_ok:
            print('assert build stdout:', assert_build.stdout)
            print('assert build stderr:', assert_build.stderr)
            if assert_run is not None:
                print('assert run stdout:', assert_run.stdout)
                print('assert cpp:', assert_cpp_text)
        failed += 0 if assert_ok else 1

        loop_exe = Path(temp) / ('native_loop_control.exe' if sys.platform == 'win32' else 'native_loop_control')
        loop_cpp = Path(temp) / 'native_loop_control.cpp'
        loop_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/loop_control.qm', '-o', str(loop_exe), '--emit-cpp', str(loop_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if loop_build.returncode == 0:
            loop_run = subprocess.run([str(loop_exe)], cwd=ROOT, text=True, capture_output=True)
            loop_cpp_text = loop_cpp.read_text(encoding='utf-8') if loop_cpp.exists() else ''
            loop_ok = (loop_run.returncode == 0
                       and loop_run.stdout.strip() == '1\n2\n4\n5\ndone\n8\n1\n3\n4\nend'
                       and 'continue;' in loop_cpp_text
                       and 'break;' in loop_cpp_text)
        else:
            loop_run = None
            loop_cpp_text = ''
            loop_ok = False
        print(('PASS' if loop_ok else 'FAIL') + ' native break/continue with re-assignment')
        if not loop_ok:
            print('loop control build stdout:', loop_build.stdout)
            print('loop control build stderr:', loop_build.stderr)
            if loop_run is not None:
                print('loop control run stdout:', loop_run.stdout)
                print('loop control cpp:', loop_cpp_text)
        failed += 0 if loop_ok else 1

        elif_exe = Path(temp) / ('native_elif.exe' if sys.platform == 'win32' else 'native_elif')
        elif_cpp = Path(temp) / 'native_elif.cpp'
        elif_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/elif_statement.qm', '-o', str(elif_exe), '--emit-cpp', str(elif_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if elif_build.returncode == 0:
            elif_run = subprocess.run([str(elif_exe)], cwd=ROOT, text=True, capture_output=True)
            elif_ok = elif_run.returncode == 0 and elif_run.stdout.strip() == 'B\nC\nF'
        else:
            elif_run = None
            elif_ok = False
        print(('PASS' if elif_ok else 'FAIL') + ' native elif chains')
        if not elif_ok:
            print('elif build stdout:', elif_build.stdout)
            print('elif build stderr:', elif_build.stderr)
            if elif_run is not None:
                print('elif run stdout:', elif_run.stdout)
        failed += 0 if elif_ok else 1

        range_exe = Path(temp) / ('native_range_loop.exe' if sys.platform == 'win32' else 'native_range_loop')
        range_cpp = Path(temp) / 'native_range_loop.cpp'
        range_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/range_loop.qm', '-o', str(range_exe), '--emit-cpp', str(range_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if range_build.returncode == 0:
            range_run = subprocess.run([str(range_exe)], cwd=ROOT, text=True, capture_output=True)
            range_cpp_text = range_cpp.read_text(encoding='utf-8') if range_cpp.exists() else ''
            range_ok = (range_run.returncode == 0
                        and range_run.stdout.strip() == '8\n8\n2\n3\n4'
                        and 'const long long __qm_internal_range_end_0 = (5);' in range_cpp_text
                        and 'for (long long i = 1; i <= __qm_internal_range_end_0; ++i)' in range_cpp_text
                        and 'continue;' in range_cpp_text
                        and 'break;' in range_cpp_text)
        else:
            range_run = None
            range_cpp_text = ''
            range_ok = False
        print(('PASS' if range_ok else 'FAIL') + ' native numeric range loops')
        if not range_ok:
            print('range loop build stdout:', range_build.stdout)
            print('range loop build stderr:', range_build.stderr)
            if range_run is not None:
                print('range loop run stdout:', range_run.stdout)
                print('range loop cpp:', range_cpp_text)
        failed += 0 if range_ok else 1

        range_step_exe = Path(temp) / ('native_range_step.exe' if sys.platform == 'win32' else 'native_range_step')
        range_step_cpp = Path(temp) / 'native_range_step.cpp'
        range_step_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/range_step.qm', '-o', str(range_step_exe), '--emit-cpp', str(range_step_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if range_step_build.returncode == 0:
            range_step_run = subprocess.run([str(range_step_exe)], cwd=ROOT, text=True, capture_output=True)
            range_step_cpp_text = range_step_cpp.read_text(encoding='utf-8') if range_step_cpp.exists() else ''
            range_step_ok = (range_step_run.returncode == 0
                             and range_step_run.stdout.strip() == '16\n9\n4'
                             and 'const long long __qm_internal_range_step_0 = (2);' in range_step_cpp_text
                             and 'if (__qm_internal_range_step_0 == 0) throw std::runtime_error("range step cannot be zero");' in range_step_cpp_text
                             and '__qm_internal_range_step_0 * (__qm_internal_range_end_0 - i) >= 0' in range_step_cpp_text
                             and 'i += __qm_internal_range_step_0' in range_step_cpp_text)
        else:
            range_step_run = None
            range_step_cpp_text = ''
            range_step_ok = False
        print(('PASS' if range_step_ok else 'FAIL') + ' native range step loops')
        if not range_step_ok:
            print('range step build stdout:', range_step_build.stdout)
            print('range step build stderr:', range_step_build.stderr)
            if range_step_run is not None:
                print('range step run stdout:', range_step_run.stdout)
                print('range step cpp:', range_step_cpp_text)
        failed += 0 if range_step_ok else 1

        compound_exe = Path(temp) / ('native_compound_assignment.exe' if sys.platform == 'win32' else 'native_compound_assignment')
        compound_cpp = Path(temp) / 'native_compound_assignment.cpp'
        compound_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/compound_assignment.qm', '-o', str(compound_exe), '--emit-cpp', str(compound_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if compound_build.returncode == 0:
            compound_run = subprocess.run([str(compound_exe)], cwd=ROOT, text=True, capture_output=True)
            compound_cpp_text = compound_cpp.read_text(encoding='utf-8') if compound_cpp.exists() else ''
            compound_ok = (compound_run.returncode == 0
                           and compound_run.stdout.strip() == '3\n2.5\n12'
                           and 'x += 5;' in compound_cpp_text
                           and 'x -= 3;' in compound_cpp_text
                           and 'x *= 2;' in compound_cpp_text
                           and 'x %= 7;' in compound_cpp_text
                           and 'r /= 4.0;' in compound_cpp_text)
        else:
            compound_run = None
            compound_cpp_text = ''
            compound_ok = False
        print(('PASS' if compound_ok else 'FAIL') + ' native compound assignment')
        if not compound_ok:
            print('compound assignment build stdout:', compound_build.stdout)
            print('compound assignment build stderr:', compound_build.stderr)
            if compound_run is not None:
                print('compound assignment run stdout:', compound_run.stdout)
                print('compound assignment cpp:', compound_cpp_text)
        failed += 0 if compound_ok else 1

        field_exp_exe = Path(temp) / ('native_field_libraries_expanded.exe' if sys.platform == 'win32' else 'native_field_libraries_expanded')
        field_exp_cpp = Path(temp) / 'native_field_libraries_expanded.cpp'
        field_exp_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/field_libraries_expanded.qm', '-o', str(field_exp_exe), '--emit-cpp', str(field_exp_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if field_exp_build.returncode == 0:
            field_exp_run = subprocess.run([str(field_exp_exe)], cwd=ROOT, text=True, capture_output=True)
            field_exp_cpp_text = field_exp_cpp.read_text(encoding='utf-8') if field_exp_cpp.exists() else ''
            field_exp_ok = (field_exp_run.returncode == 0
                            and field_exp_run.stdout.strip() == '0\n1\n-1\n1\n0.5\n0.6\n0.8\n1\n-1\n1\n0\n-0.2\n0\n1\n0\n2.5\n16\n11\n1\n1\n0\n1\n7\n9\n0\n1\n5\n[2, 1, 0.5]\n1\n1\n0.5\n25\n5\nin range\n0.5\n16\n7\n2\nbit0\nno bit1\nbytes equal\n6\nall zero\nnot all zero\n255\n5\n1000\n6\n5\n2\ncontains\n11\n3'
                            and 'namespace quantum {' in field_exp_cpp_text
                            and 'namespace ml {' in field_exp_cpp_text
                            and 'namespace hdl {' in field_exp_cpp_text
                            and 'namespace sys {' in field_exp_cpp_text
                            and 'namespace nano {' in field_exp_cpp_text)
        else:
            field_exp_run = None
            field_exp_cpp_text = ''
            field_exp_ok = False
        print(('PASS' if field_exp_ok else 'FAIL') + ' native expanded field libraries')
        if not field_exp_ok:
            print('expanded field libraries build stdout:', field_exp_build.stdout)
            print('expanded field libraries build stderr:', field_exp_build.stderr)
            if field_exp_run is not None:
                print('expanded field libraries run stdout:', field_exp_run.stdout)
                print('expanded field libraries cpp:', field_exp_cpp_text)
        failed += 0 if field_exp_ok else 1

        dom47_exe = Path(temp) / ('native_domain_v047.exe' if sys.platform == 'win32' else 'native_domain_v047')
        dom47_cpp = Path(temp) / 'native_domain_v047.cpp'
        dom47_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v047.qm', '-o', str(dom47_exe), '--emit-cpp', str(dom47_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom47_build.returncode == 0:
            dom47_run = subprocess.run([str(dom47_exe)], cwd=ROOT, text=True, capture_output=True)
            dom47_cpp_text = dom47_cpp.read_text(encoding='utf-8') if dom47_cpp.exists() else ''
            dom47_ok = (dom47_run.returncode == 0
                        and dom47_run.stdout.strip() == '131\n34\n69\n384\n4\n3\n1\n1044\n1\n4100\n5\n1\n0\n1\n44\n1\n11\n22\n10\n8\n0\n1064\nring empty\nring full\n13'
                        and 'namespace gpu {' in dom47_cpp_text
                        and 'namespace processor {' in dom47_cpp_text
                        and 'namespace embedded {' in dom47_cpp_text)
        else:
            dom47_run = None
            dom47_cpp_text = ''
            dom47_ok = False
        print(('PASS' if dom47_ok else 'FAIL') + ' native domain v047 libraries')
        if not dom47_ok:
            print('domain v047 build stdout:', dom47_build.stdout)
            print('domain v047 build stderr:', dom47_build.stderr)
            if dom47_run is not None:
                print('domain v047 run stdout:', dom47_run.stdout)
                print('domain v047 cpp:', dom47_cpp_text)
        failed += 0 if dom47_ok else 1

        dom48_exe = Path(temp) / ('native_domain_v048.exe' if sys.platform == 'win32' else 'native_domain_v048')
        dom48_cpp = Path(temp) / 'native_domain_v048.cpp'
        dom48_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v048.qm', '-o', str(dom48_exe), '--emit-cpp', str(dom48_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom48_build.returncode == 0:
            dom48_run = subprocess.run([str(dom48_exe)], cwd=ROOT, text=True, capture_output=True)
            dom48_cpp_text = dom48_cpp.read_text(encoding='utf-8') if dom48_cpp.exists() else ''
            dom48_ok = (dom48_run.returncode == 0
                        and dom48_run.stdout.strip() == '4\n1024\n124\nfirst\nlater\naligned\nunaligned\n-3\n5\n96\n1\n0\n0\n5\n50\n100\n10\n2\n1\n5'
                        and 'namespace gpu {' in dom48_cpp_text
                        and 'namespace processor {' in dom48_cpp_text
                        and 'namespace embedded {' in dom48_cpp_text
                        and 'namespace nano {' in dom48_cpp_text)
        else:
            dom48_run = None
            dom48_cpp_text = ''
            dom48_ok = False
        print(('PASS' if dom48_ok else 'FAIL') + ' native domain v048 libraries')
        if not dom48_ok:
            print('domain v048 build stdout:', dom48_build.stdout)
            print('domain v048 build stderr:', dom48_build.stderr)
            if dom48_run is not None:
                print('domain v048 run stdout:', dom48_run.stdout)
                print('domain v048 cpp:', dom48_cpp_text)
        failed += 0 if dom48_ok else 1

        dom49_exe = Path(temp) / ('native_domain_v049.exe' if sys.platform == 'win32' else 'native_domain_v049')
        dom49_cpp = Path(temp) / 'native_domain_v049.cpp'
        dom49_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v049.qm', '-o', str(dom49_exe), '--emit-cpp', str(dom49_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom49_build.returncode == 0:
            dom49_run = subprocess.run([str(dom49_exe)], cwd=ROOT, text=True, capture_output=True)
            dom49_cpp_text = dom49_cpp.read_text(encoding='utf-8') if dom49_cpp.exists() else ''
            dom49_ok = (dom49_run.returncode == 0
                        and dom49_run.stdout.strip() == '3\n7\n-1\n0\n1\n1\n1.5\n1\n0\n1\n0\n4\n1\n1\n1\n0\n1\n0\n3\n0\noverlap\nno overlap\neven\nodd\n13\n[0, 1, 0.75]\n1\n14\nall nonneg\nhas negative\n0\n1\n0\n-1\n0.5\nnormalized'
                        and 'namespace math {' in dom49_cpp_text
                        and 'namespace quantum {' in dom49_cpp_text
                        and 'namespace vfx {' in dom49_cpp_text
                        and 'namespace collections {' in dom49_cpp_text)
        else:
            dom49_run = None
            dom49_cpp_text = ''
            dom49_ok = False
        print(('PASS' if dom49_ok else 'FAIL') + ' native domain v049 libraries')
        if not dom49_ok:
            print('domain v049 build stdout:', dom49_build.stdout)
            print('domain v049 build stderr:', dom49_build.stderr)
            if dom49_run is not None:
                print('domain v049 run stdout:', dom49_run.stdout)
                print('domain v049 cpp:', dom49_cpp_text)
        failed += 0 if dom49_ok else 1

        dom50_exe = Path(temp) / ('native_domain_v050.exe' if sys.platform == 'win32' else 'native_domain_v050')
        dom50_cpp = Path(temp) / 'native_domain_v050.cpp'
        dom50_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v050.qm', '-o', str(dom50_exe), '--emit-cpp', str(dom50_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom50_build.returncode == 0:
            dom50_run = subprocess.run([str(dom50_exe)], cwd=ROOT, text=True, capture_output=True)
            dom50_cpp_text = dom50_cpp.read_text(encoding='utf-8') if dom50_cpp.exists() else ''
            dom50_ok = (dom50_run.returncode == 0
                        and dom50_run.stdout.strip() == '8\naligned\nnot aligned\n0.5\n0\n1\n1\n2\n0\n1\n1\n0\n24\n1\n-1'
                        and 'namespace sys {' in dom50_cpp_text
                        and 'namespace math {' in dom50_cpp_text
                        and 'namespace collections {' in dom50_cpp_text
                        and 'namespace hdl {' in dom50_cpp_text)
        else:
            dom50_run = None
            dom50_cpp_text = ''
            dom50_ok = False
        print(('PASS' if dom50_ok else 'FAIL') + ' native domain v050 libraries')
        if not dom50_ok:
            print('domain v050 build stdout:', dom50_build.stdout)
            print('domain v050 build stderr:', dom50_build.stderr)
            if dom50_run is not None:
                print('domain v050 run stdout:', dom50_run.stdout)
                print('domain v050 cpp:', dom50_cpp_text)
        failed += 0 if dom50_ok else 1

        dom51_exe = Path(temp) / ('native_domain_v051.exe' if sys.platform == 'win32' else 'native_domain_v051')
        dom51_cpp = Path(temp) / 'native_domain_v051.cpp'
        dom51_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v051.qm', '-o', str(dom51_exe), '--emit-cpp', str(dom51_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom51_build.returncode == 0:
            dom51_run = subprocess.run([str(dom51_exe)], cwd=ROOT, text=True, capture_output=True)
            dom51_cpp_text = dom51_cpp.read_text(encoding='utf-8') if dom51_cpp.exists() else ''
            dom51_ok = (dom51_run.returncode == 0
                        and dom51_run.stdout.strip() == '10\n2.5\n[1, 0, 0.5]\n3\n3\n5\nalive\ndead\n5\n0\n6\n50\nhigh\nlow\n32\nall ones\nnot all ones'
                        and 'namespace vfx {' in dom51_cpp_text
                        and 'namespace game {' in dom51_cpp_text
                        and 'namespace embedded {' in dom51_cpp_text
                        and 'namespace nano {' in dom51_cpp_text)
        else:
            dom51_run = None
            dom51_cpp_text = ''
            dom51_ok = False
        print(('PASS' if dom51_ok else 'FAIL') + ' native domain v051 libraries')
        if not dom51_ok:
            print('domain v051 build stdout:', dom51_build.stdout)
            print('domain v051 build stderr:', dom51_build.stderr)
            if dom51_run is not None:
                print('domain v051 run stdout:', dom51_run.stdout)
                print('domain v051 cpp:', dom51_cpp_text)
        failed += 0 if dom51_ok else 1

        dom52_exe = Path(temp) / ('native_domain_v052.exe' if sys.platform == 'win32' else 'native_domain_v052')
        dom52_cpp = Path(temp) / 'native_domain_v052.cpp'
        dom52_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v052.qm', '-o', str(dom52_exe), '--emit-cpp', str(dom52_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom52_build.returncode == 0:
            dom52_run = subprocess.run([str(dom52_exe)], cwd=ROOT, text=True, capture_output=True)
            dom52_cpp_text = dom52_cpp.read_text(encoding='utf-8') if dom52_cpp.exists() else ''
            dom52_ok = (dom52_run.returncode == 0
                        and dom52_run.stdout.strip() == '180\napprox\nnot approx\n2\n1\n2.5\n3\n3\ndead\nalive\nlow\n25\n2\nhas negative\nall ok'
                        and 'namespace math {' in dom52_cpp_text
                        and 'namespace collections {' in dom52_cpp_text
                        and 'namespace vfx {' in dom52_cpp_text
                        and 'namespace game {' in dom52_cpp_text)
        else:
            dom52_run = None
            dom52_cpp_text = ''
            dom52_ok = False
        print(('PASS' if dom52_ok else 'FAIL') + ' native domain v052 libraries')
        if not dom52_ok:
            print('domain v052 build stdout:', dom52_build.stdout)
            print('domain v052 build stderr:', dom52_build.stderr)
            if dom52_run is not None:
                print('domain v052 run stdout:', dom52_run.stdout)
                print('domain v052 cpp:', dom52_cpp_text)
        failed += 0 if dom52_ok else 1

        dom53_exe = Path(temp) / ('native_domain_v053.exe' if sys.platform == 'win32' else 'native_domain_v053')
        dom53_cpp = Path(temp) / 'native_domain_v053.cpp'
        dom53_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v053.qm', '-o', str(dom53_exe), '--emit-cpp', str(dom53_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom53_build.returncode == 0:
            dom53_run = subprocess.run([str(dom53_exe)], cwd=ROOT, text=True, capture_output=True)
            dom53_cpp_text = dom53_cpp.read_text(encoding='utf-8') if dom53_cpp.exists() else ''
            dom53_ok = (dom53_run.returncode == 0
                        and dom53_run.stdout.strip() == '6\n3\n1\n0\n0\n1\n20\n0.5\n2\n256\n2304\nlast\nnot last\n5\n-5\n0\n8\nzero byte\n200\n0'
                        and 'namespace ml {' in dom53_cpp_text
                        and 'namespace hdl {' in dom53_cpp_text
                        and 'namespace nano {' in dom53_cpp_text
                        and 'namespace gpu {' in dom53_cpp_text)
        else:
            dom53_run = None
            dom53_cpp_text = ''
            dom53_ok = False
        print(('PASS' if dom53_ok else 'FAIL') + ' native domain v053 libraries')
        if not dom53_ok:
            print('domain v053 build stdout:', dom53_build.stdout)
            print('domain v053 build stderr:', dom53_build.stderr)
            if dom53_run is not None:
                print('domain v053 run stdout:', dom53_run.stdout)
                print('domain v053 cpp:', dom53_cpp_text)
        failed += 0 if dom53_ok else 1

        dom54_exe = Path(temp) / ('native_domain_v054.exe' if sys.platform == 'win32' else 'native_domain_v054')
        dom54_cpp = Path(temp) / 'native_domain_v054.cpp'
        dom54_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v054.qm', '-o', str(dom54_exe), '--emit-cpp', str(dom54_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom54_build.returncode == 0:
            dom54_run = subprocess.run([str(dom54_exe)], cwd=ROOT, text=True, capture_output=True)
            dom54_cpp_text = dom54_cpp.read_text(encoding='utf-8') if dom54_cpp.exists() else ''
            dom54_ok = (dom54_run.returncode == 0
                        and dom54_run.stdout.strip() == '27\n0.5\n0\n5\n50\n255\n20\n70\n0\n5\n3\n1\n1\n0\n1\n0\nin range\nout of range\n6'
                        and 'namespace math {' in dom54_cpp_text
                        and 'namespace embedded {' in dom54_cpp_text
                        and 'namespace nano {' in dom54_cpp_text
                        and 'namespace security {' in dom54_cpp_text)
        else:
            dom54_run = None
            dom54_cpp_text = ''
            dom54_ok = False
        print(('PASS' if dom54_ok else 'FAIL') + ' native domain v054 libraries')
        if not dom54_ok:
            print('domain v054 build stdout:', dom54_build.stdout)
            print('domain v054 build stderr:', dom54_build.stderr)
            if dom54_run is not None:
                print('domain v054 run stdout:', dom54_run.stdout)
                print('domain v054 cpp:', dom54_cpp_text)
        failed += 0 if dom54_ok else 1

        dom55_exe = Path(temp) / ('native_domain_v055.exe' if sys.platform == 'win32' else 'native_domain_v055')
        dom55_cpp = Path(temp) / 'native_domain_v055.cpp'
        dom55_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v055.qm', '-o', str(dom55_exe), '--emit-cpp', str(dom55_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom55_build.returncode == 0:
            dom55_run = subprocess.run([str(dom55_exe)], cwd=ROOT, text=True, capture_output=True)
            dom55_cpp_text = dom55_cpp.read_text(encoding='utf-8') if dom55_cpp.exists() else ''
            dom55_ok = (dom55_run.returncode == 0
                        and dom55_run.stdout.strip() == '7\nnear\nnot near\n1\neven\nnot even\nodd\nnot empty\n5\n6\n150\n0.75\n0\n6\n0.5\n0\nprintable\nnot printable'
                        and 'namespace math {' in dom55_cpp_text
                        and 'namespace sys {' in dom55_cpp_text
                        and 'namespace collections {' in dom55_cpp_text
                        and 'namespace nano {' in dom55_cpp_text)
        else:
            dom55_run = None
            dom55_cpp_text = ''
            dom55_ok = False
        print(('PASS' if dom55_ok else 'FAIL') + ' native domain v055 libraries')
        if not dom55_ok:
            print('domain v055 build stdout:', dom55_build.stdout)
            print('domain v055 build stderr:', dom55_build.stderr)
            if dom55_run is not None:
                print('domain v055 run stdout:', dom55_run.stdout)
                print('domain v055 cpp:', dom55_cpp_text)
        failed += 0 if dom55_ok else 1

        dom56_exe = Path(temp) / ('native_domain_v056.exe' if sys.platform == 'win32' else 'native_domain_v056')
        dom56_cpp = Path(temp) / 'native_domain_v056.cpp'
        dom56_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v056.qm', '-o', str(dom56_exe), '--emit-cpp', str(dom56_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom56_build.returncode == 0:
            dom56_run = subprocess.run([str(dom56_exe)], cwd=ROOT, text=True, capture_output=True)
            dom56_cpp_text = dom56_cpp.read_text(encoding='utf-8') if dom56_cpp.exists() else ''
            dom56_ok = (dom56_run.returncode == 0
                        and dom56_run.stdout.strip() == '10\n0\n2.5\n3\n-3\n2\n2048\n1.04858e+006\n1\n0\n8\n10\n-1\n0\n1\n6\n9\ndigit\nnot digit\nupper\nnot upper\n1\n0\n1\n0'
                        and 'namespace math {' in dom56_cpp_text
                        and 'namespace sys {' in dom56_cpp_text
                        and 'namespace collections {' in dom56_cpp_text
                        and 'namespace hdl {' in dom56_cpp_text)
        else:
            dom56_run = None
            dom56_cpp_text = ''
            dom56_ok = False
        print(('PASS' if dom56_ok else 'FAIL') + ' native domain v056 libraries')
        if not dom56_ok:
            print('domain v056 build stdout:', dom56_build.stdout)
            print('domain v056 build stderr:', dom56_build.stderr)
            if dom56_run is not None:
                print('domain v056 run stdout:', dom56_run.stdout)
                print('domain v056 cpp:', dom56_cpp_text)
        failed += 0 if dom56_ok else 1

        dom57_exe = Path(temp) / ('native_domain_v057.exe' if sys.platform == 'win32' else 'native_domain_v057')
        dom57_cpp = Path(temp) / 'native_domain_v057.cpp'
        dom57_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v057.qm', '-o', str(dom57_exe), '--emit-cpp', str(dom57_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom57_build.returncode == 0:
            dom57_run = subprocess.run([str(dom57_exe)], cwd=ROOT, text=True, capture_output=True)
            dom57_cpp_text = dom57_cpp.read_text(encoding='utf-8') if dom57_cpp.exists() else ''
            dom57_ok = (dom57_run.returncode == 0
                        and dom57_run.stdout.strip() == '9\n0.25\n0.75\n1.07374e+009\nall equal\nnot equal\nhas zero\nno zero\n10\n0\n6\n60\nlower\nnot lower\nspace\nnot space\n1\n0\n1\n0'
                        and 'namespace math {' in dom57_cpp_text
                        and 'namespace collections {' in dom57_cpp_text
                        and 'namespace nano {' in dom57_cpp_text
                        and 'namespace hdl {' in dom57_cpp_text)
        else:
            dom57_run = None
            dom57_cpp_text = ''
            dom57_ok = False
        print(('PASS' if dom57_ok else 'FAIL') + ' native domain v057 libraries')
        if not dom57_ok:
            print('domain v057 build stdout:', dom57_build.stdout)
            print('domain v057 build stderr:', dom57_build.stderr)
            if dom57_run is not None:
                print('domain v057 run stdout:', dom57_run.stdout)
                print('domain v057 cpp:', dom57_cpp_text)
        failed += 0 if dom57_ok else 1

        dom58_exe = Path(temp) / ('native_domain_v058.exe' if sys.platform == 'win32' else 'native_domain_v058')
        dom58_cpp = Path(temp) / 'native_domain_v058.cpp'
        dom58_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v058.qm', '-o', str(dom58_exe), '--emit-cpp', str(dom58_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom58_build.returncode == 0:
            dom58_run = subprocess.run([str(dom58_exe)], cwd=ROOT, text=True, capture_output=True)
            dom58_cpp_text = dom58_cpp.read_text(encoding='utf-8') if dom58_cpp.exists() else ''
            dom58_ok = (dom58_run.returncode == 0
                        and dom58_run.stdout.strip() == '10\n0.5\n1\n0\n5\n0\n10\n6\n2\n0\n5\n5\nhex\nhex2\nnot hex\n1\n0\n1\n0\n0.75'
                        and 'namespace math {' in dom58_cpp_text
                        and 'namespace collections {' in dom58_cpp_text
                        and 'namespace nano {' in dom58_cpp_text
                        and 'namespace security {' in dom58_cpp_text)
        else:
            dom58_run = None
            dom58_cpp_text = ''
            dom58_ok = False
        print(('PASS' if dom58_ok else 'FAIL') + ' native domain v058 libraries')
        if not dom58_ok:
            print('domain v058 build stdout:', dom58_build.stdout)
            print('domain v058 build stderr:', dom58_build.stderr)
            if dom58_run is not None:
                print('domain v058 run stdout:', dom58_run.stdout)
                print('domain v058 cpp:', dom58_cpp_text)
        failed += 0 if dom58_ok else 1

        dom59_exe = Path(temp) / ('native_domain_v059.exe' if sys.platform == 'win32' else 'native_domain_v059')
        dom59_cpp = Path(temp) / 'native_domain_v059.cpp'
        dom59_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v059.qm', '-o', str(dom59_exe), '--emit-cpp', str(dom59_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom59_build.returncode == 0:
            dom59_run = subprocess.run([str(dom59_exe)], cwd=ROOT, text=True, capture_output=True)
            dom59_cpp_text = dom59_cpp.read_text(encoding='utf-8') if dom59_cpp.exists() else ''
            dom59_ok = (dom59_run.returncode == 0
                        and dom59_run.stdout.strip() == '0\n1\n15\n3\n5\n2\n2\n6\n6\ncontrol\nnot control\n65\n65\n1\n0\n1.65\ncrit\nno crit'
                        and 'namespace math {' in dom59_cpp_text
                        and 'namespace collections {' in dom59_cpp_text
                        and 'namespace security {' in dom59_cpp_text
                        and 'namespace embedded {' in dom59_cpp_text)
        else:
            dom59_run = None
            dom59_cpp_text = ''
            dom59_ok = False
        print(('PASS' if dom59_ok else 'FAIL') + ' native domain v059 libraries')
        if not dom59_ok:
            print('domain v059 build stdout:', dom59_build.stdout)
            print('domain v059 build stderr:', dom59_build.stderr)
            if dom59_run is not None:
                print('domain v059 run stdout:', dom59_run.stdout)
                print('domain v059 cpp:', dom59_cpp_text)
        failed += 0 if dom59_ok else 1

        dom60_exe = Path(temp) / ('native_domain_v060.exe' if sys.platform == 'win32' else 'native_domain_v060')
        dom60_cpp = Path(temp) / 'native_domain_v060.cpp'
        dom60_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v060.qm', '-o', str(dom60_exe), '--emit-cpp', str(dom60_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom60_build.returncode == 0:
            dom60_run = subprocess.run([str(dom60_exe)], cwd=ROOT, text=True, capture_output=True)
            dom60_cpp_text = dom60_cpp.read_text(encoding='utf-8') if dom60_cpp.exists() else ''
            dom60_ok = (dom60_run.returncode == 0
                        and dom60_run.stdout.strip() == '0.5\n0\n1\n2\n0\n5\n5\n5\nalnum\nnot alnum\n2\n0\n10\n10'
                        and 'namespace math {' in dom60_cpp_text
                        and 'namespace sys {' in dom60_cpp_text
                        and 'namespace nano {' in dom60_cpp_text
                        and 'namespace security {' in dom60_cpp_text)
        else:
            dom60_run = None
            dom60_cpp_text = ''
            dom60_ok = False
        print(('PASS' if dom60_ok else 'FAIL') + ' native domain v060 libraries')
        if not dom60_ok:
            print('domain v060 build stdout:', dom60_build.stdout)
            print('domain v060 build stderr:', dom60_build.stderr)
            if dom60_run is not None:
                print('domain v060 run stdout:', dom60_run.stdout)
                print('domain v060 cpp:', dom60_cpp_text)
        failed += 0 if dom60_ok else 1

        dom61_exe = Path(temp) / ('native_domain_v061.exe' if sys.platform == 'win32' else 'native_domain_v061')
        dom61_cpp = Path(temp) / 'native_domain_v061.cpp'
        dom61_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v061.qm', '-o', str(dom61_exe), '--emit-cpp', str(dom61_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom61_build.returncode == 0:
            dom61_run = subprocess.run([str(dom61_exe)], cwd=ROOT, text=True, capture_output=True)
            dom61_cpp_text = dom61_cpp.read_text(encoding='utf-8') if dom61_cpp.exists() else ''
            dom61_ok = (dom61_run.returncode == 0
                        and dom61_run.stdout.strip() == '25\n-5\n5\n3\n0\nall positive\nnot all positive\nnone zero\nhas zero\n20\n97\n97\n2\n1\n10\n0.25'
                        and 'namespace math {' in dom61_cpp_text
                        and 'namespace sys {' in dom61_cpp_text
                        and 'namespace collections {' in dom61_cpp_text
                        and 'namespace game {' in dom61_cpp_text)
        else:
            dom61_run = None
            dom61_cpp_text = ''
            dom61_ok = False
        print(('PASS' if dom61_ok else 'FAIL') + ' native domain v061 libraries')
        if not dom61_ok:
            print('domain v061 build stdout:', dom61_build.stdout)
            print('domain v061 build stderr:', dom61_build.stderr)
            if dom61_run is not None:
                print('domain v061 run stdout:', dom61_run.stdout)
                print('domain v061 cpp:', dom61_cpp_text)
        failed += 0 if dom61_ok else 1

        dom62_exe = Path(temp) / ('native_domain_v062.exe' if sys.platform == 'win32' else 'native_domain_v062')
        dom62_cpp = Path(temp) / 'native_domain_v062.cpp'
        dom62_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v062.qm', '-o', str(dom62_exe), '--emit-cpp', str(dom62_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom62_build.returncode == 0:
            dom62_run = subprocess.run([str(dom62_exe)], cwd=ROOT, text=True, capture_output=True)
            dom62_cpp_text = dom62_cpp.read_text(encoding='utf-8') if dom62_cpp.exists() else ''
            dom62_ok = (dom62_run.returncode == 0
                        and dom62_run.stdout.strip() == '3\n1\n0\nin range\nout of range\n20\npunct\nnot punct\n1\n0\n1000\nlevel up\nnot yet'
                        and 'namespace math {' in dom62_cpp_text
                        and 'namespace sys {' in dom62_cpp_text
                        and 'namespace nano {' in dom62_cpp_text
                        and 'namespace game {' in dom62_cpp_text)
        else:
            dom62_run = None
            dom62_cpp_text = ''
            dom62_ok = False
        print(('PASS' if dom62_ok else 'FAIL') + ' native domain v062 libraries')
        if not dom62_ok:
            print('domain v062 build stdout:', dom62_build.stdout)
            print('domain v062 build stderr:', dom62_build.stderr)
            if dom62_run is not None:
                print('domain v062 run stdout:', dom62_run.stdout)
                print('domain v062 cpp:', dom62_cpp_text)
        failed += 0 if dom62_ok else 1

        dom63_exe = Path(temp) / ('native_domain_v063.exe' if sys.platform == 'win32' else 'native_domain_v063')
        dom63_cpp = Path(temp) / 'native_domain_v063.cpp'
        dom63_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v063.qm', '-o', str(dom63_exe), '--emit-cpp', str(dom63_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom63_build.returncode == 0:
            dom63_run = subprocess.run([str(dom63_exe)], cwd=ROOT, text=True, capture_output=True)
            dom63_cpp_text = dom63_cpp.read_text(encoding='utf-8') if dom63_cpp.exists() else ''
            dom63_ok = (dom63_run.returncode == 0
                        and dom63_run.stdout.strip() == '3\n2\npositive\nnot positive\nnegative\n2\n9\nws\nnot ws\n-5\n512\n75'
                        and 'namespace math {' in dom63_cpp_text
                        and 'namespace sys {' in dom63_cpp_text
                        and 'namespace collections {' in dom63_cpp_text
                        and 'namespace game {' in dom63_cpp_text)
        else:
            dom63_run = None
            dom63_cpp_text = ''
            dom63_ok = False
        print(('PASS' if dom63_ok else 'FAIL') + ' native domain v063 libraries')
        if not dom63_ok:
            print('domain v063 build stdout:', dom63_build.stdout)
            print('domain v063 build stderr:', dom63_build.stderr)
            if dom63_run is not None:
                print('domain v063 run stdout:', dom63_run.stdout)
                print('domain v063 cpp:', dom63_cpp_text)
        failed += 0 if dom63_ok else 1

        dom64_exe = Path(temp) / ('native_domain_v064.exe' if sys.platform == 'win32' else 'native_domain_v064')
        dom64_cpp = Path(temp) / 'native_domain_v064.cpp'
        dom64_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v064.qm', '-o', str(dom64_exe), '--emit-cpp', str(dom64_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom64_build.returncode == 0:
            dom64_run = subprocess.run([str(dom64_exe)], cwd=ROOT, text=True, capture_output=True)
            dom64_cpp_text = dom64_cpp.read_text(encoding='utf-8') if dom64_cpp.exists() else ''
            dom64_ok = (dom64_run.returncode == 0
                        and dom64_run.stdout.strip() == '3\n0.25\neven\nnot odd\n2\n9\ncontrol\nnot control\n1\n0\n1.65\n7\n0'
                        and 'namespace math {' in dom64_cpp_text
                        and 'namespace collections {' in dom64_cpp_text
                        and 'namespace nano {' in dom64_cpp_text
                        and 'namespace game {' in dom64_cpp_text)
        else:
            dom64_run = None
            dom64_cpp_text = ''
            dom64_ok = False
        print(('PASS' if dom64_ok else 'FAIL') + ' native domain v064 libraries')
        if not dom64_ok:
            print('domain v064 build stdout:', dom64_build.stdout)
            print('domain v064 build stderr:', dom64_build.stderr)
            if dom64_run is not None:
                print('domain v064 run stdout:', dom64_run.stdout)
                print('domain v064 cpp:', dom64_cpp_text)
        failed += 0 if dom64_ok else 1

        dom65_exe = Path(temp) / ('native_domain_v065.exe' if sys.platform == 'win32' else 'native_domain_v065')
        dom65_cpp = Path(temp) / 'native_domain_v065.cpp'
        dom65_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v065.qm', '-o', str(dom65_exe), '--emit-cpp', str(dom65_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom65_build.returncode == 0:
            dom65_run = subprocess.run([str(dom65_exe)], cwd=ROOT, text=True, capture_output=True)
            dom65_cpp_text = dom65_cpp.read_text(encoding='utf-8') if dom65_cpp.exists() else ''
            dom65_ok = (dom65_run.returncode == 0
                        and dom65_run.stdout.strip() == '6\n-1\n0\nhas negative\nall non-negative\n6\ngraphic\nnot graphic\n0\n25\n10\n9'
                        and 'namespace math {' in dom65_cpp_text
                        and 'namespace sys {' in dom65_cpp_text
                        and 'namespace game {' in dom65_cpp_text)
        else:
            dom65_run = None
            dom65_cpp_text = ''
            dom65_ok = False
        print(('PASS' if dom65_ok else 'FAIL') + ' native domain v065 libraries')
        if not dom65_ok:
            print('domain v065 build stdout:', dom65_build.stdout)
            print('domain v065 build stderr:', dom65_build.stderr)
            if dom65_run is not None:
                print('domain v065 run stdout:', dom65_run.stdout)
                print('domain v065 cpp:', dom65_cpp_text)
        failed += 0 if dom65_ok else 1

        dom66_exe = Path(temp) / ('native_domain_v066.exe' if sys.platform == 'win32' else 'native_domain_v066')
        dom66_cpp = Path(temp) / 'native_domain_v066.cpp'
        dom66_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v066.qm', '-o', str(dom66_exe), '--emit-cpp', str(dom66_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom66_build.returncode == 0:
            dom66_run = subprocess.run([str(dom66_exe)], cwd=ROOT, text=True, capture_output=True)
            dom66_cpp_text = dom66_cpp.read_text(encoding='utf-8') if dom66_cpp.exists() else ''
            dom66_ok = (dom66_run.returncode == 0
                        and dom66_run.stdout.strip() == '24\nnonzero\nzero\nall negative\nnot all negative\n6\nblank\nnot blank\nhigh\nlow\n25\n7\n0'
                        and 'namespace math {' in dom66_cpp_text
                        and 'namespace sys {' in dom66_cpp_text
                        and 'namespace game {' in dom66_cpp_text)
        else:
            dom66_run = None
            dom66_cpp_text = ''
            dom66_ok = False
        print(('PASS' if dom66_ok else 'FAIL') + ' native domain v066 libraries')
        if not dom66_ok:
            print('domain v066 build stdout:', dom66_build.stdout)
            print('domain v066 build stderr:', dom66_build.stderr)
            if dom66_run is not None:
                print('domain v066 run stdout:', dom66_run.stdout)
                print('domain v066 cpp:', dom66_cpp_text)
        failed += 0 if dom66_ok else 1

        dom67_exe = Path(temp) / ('native_domain_v067.exe' if sys.platform == 'win32' else 'native_domain_v067')
        dom67_cpp = Path(temp) / 'native_domain_v067.cpp'
        dom67_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v067.qm', '-o', str(dom67_exe), '--emit-cpp', str(dom67_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom67_build.returncode == 0:
            dom67_run = subprocess.run([str(dom67_exe)], cwd=ROOT, text=True, capture_output=True)
            dom67_cpp_text = dom67_cpp.read_text(encoding='utf-8') if dom67_cpp.exists() else ''
            dom67_ok = (dom67_run.returncode == 0
                        and dom67_run.stdout.strip() == '0.75\n0\n5\nhas positive\nno positive\n1\nvisible\nnot visible\nlow\nnot low\n50\n7\n0'
                        and 'namespace math {' in dom67_cpp_text
                        and 'namespace sys {' in dom67_cpp_text
                        and 'namespace game {' in dom67_cpp_text)
        else:
            dom67_run = None
            dom67_cpp_text = ''
            dom67_ok = False
        print(('PASS' if dom67_ok else 'FAIL') + ' native domain v067 libraries')
        if not dom67_ok:
            print('domain v067 build stdout:', dom67_build.stdout)
            print('domain v067 build stderr:', dom67_build.stderr)
            if dom67_run is not None:
                print('domain v067 run stdout:', dom67_run.stdout)
                print('domain v067 cpp:', dom67_cpp_text)
        failed += 0 if dom67_ok else 1

        dom68_exe = Path(temp) / ('native_domain_v068.exe' if sys.platform == 'win32' else 'native_domain_v068')
        dom68_cpp = Path(temp) / 'native_domain_v068.cpp'
        dom68_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v068.qm', '-o', str(dom68_exe), '--emit-cpp', str(dom68_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom68_build.returncode == 0:
            dom68_run = subprocess.run([str(dom68_exe)], cwd=ROOT, text=True, capture_output=True)
            dom68_cpp_text = dom68_cpp.read_text(encoding='utf-8') if dom68_cpp.exists() else ''
            dom68_ok = (dom68_run.returncode == 0
                        and dom68_run.stdout.strip() == '1\n0\n7\nhas zero\nno zero\n24\nsep\nnot sep\n1\n0\n3600\nready\nnot ready'
                        and 'namespace math {' in dom68_cpp_text
                        and 'namespace sys {' in dom68_cpp_text
                        and 'namespace game {' in dom68_cpp_text)
        else:
            dom68_run = None
            dom68_cpp_text = ''
            dom68_ok = False
        print(('PASS' if dom68_ok else 'FAIL') + ' native domain v068 libraries')
        if not dom68_ok:
            print('domain v068 build stdout:', dom68_build.stdout)
            print('domain v068 build stderr:', dom68_build.stderr)
            if dom68_run is not None:
                print('domain v068 run stdout:', dom68_run.stdout)
                print('domain v068 cpp:', dom68_cpp_text)
        failed += 0 if dom68_ok else 1

        dom69_exe = Path(temp) / ('native_domain_v069.exe' if sys.platform == 'win32' else 'native_domain_v069')
        dom69_cpp = Path(temp) / 'native_domain_v069.cpp'
        dom69_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v069.qm', '-o', str(dom69_exe), '--emit-cpp', str(dom69_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom69_build.returncode == 0:
            dom69_run = subprocess.run([str(dom69_exe)], cwd=ROOT, text=True, capture_output=True)
            dom69_cpp_text = dom69_cpp.read_text(encoding='utf-8') if dom69_cpp.exists() else ''
            dom69_ok = (dom69_run.returncode == 0
                        and dom69_run.stdout.strip() == '-1.75\n5\n2\n2\nhex\nnot hex\n1\n0.6\nhas mana\nno mana'
                        and 'namespace math {' in dom69_cpp_text
                        and 'namespace sys {' in dom69_cpp_text
                        and 'namespace game {' in dom69_cpp_text)
        else:
            dom69_run = None
            dom69_cpp_text = ''
            dom69_ok = False
        print(('PASS' if dom69_ok else 'FAIL') + ' native domain v069 libraries')
        if not dom69_ok:
            print('domain v069 build stdout:', dom69_build.stdout)
            print('domain v069 build stderr:', dom69_build.stderr)
            if dom69_run is not None:
                print('domain v069 run stdout:', dom69_run.stdout)
                print('domain v069 cpp:', dom69_cpp_text)
        failed += 0 if dom69_ok else 1

        dom70_exe = Path(temp) / ('native_domain_v070.exe' if sys.platform == 'win32' else 'native_domain_v070')
        dom70_cpp = Path(temp) / 'native_domain_v070.cpp'
        dom70_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/domain_v070.qm', '-o', str(dom70_exe), '--emit-cpp', str(dom70_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if dom70_build.returncode == 0:
            dom70_run = subprocess.run([str(dom70_exe)], cwd=ROOT, text=True, capture_output=True)
            dom70_cpp_text = dom70_cpp.read_text(encoding='utf-8') if dom70_cpp.exists() else ''
            dom70_ok = (dom70_run.returncode == 0
                        and dom70_run.stdout.strip() == '0\n0.5\nbetween\nnot between\n2\n20\noct\nnot oct\n3\n0.25\ncan afford\ncannot afford'
                        and 'namespace math {' in dom70_cpp_text
                        and 'namespace sys {' in dom70_cpp_text
                        and 'namespace game {' in dom70_cpp_text)
        else:
            dom70_run = None
            dom70_cpp_text = ''
            dom70_ok = False
        print(('PASS' if dom70_ok else 'FAIL') + ' native domain v070 libraries')
        if not dom70_ok:
            print('domain v070 build stdout:', dom70_build.stdout)
            print('domain v070 build stderr:', dom70_build.stderr)
            if dom70_run is not None:
                print('domain v070 run stdout:', dom70_run.stdout)
                print('domain v070 cpp:', dom70_cpp_text)
        failed += 0 if dom70_ok else 1

        nvec_exe = Path(temp) / ('native_vec_from_array.exe' if sys.platform == 'win32' else 'native_vec_from_array')
        nvec_cpp = Path(temp) / 'native_vec_from_array.cpp'
        nvec_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_vector_matrix_from_array.qm', '-o', str(nvec_exe), '--emit-cpp', str(nvec_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if nvec_build.returncode == 0:
            nvec_run = subprocess.run([str(nvec_exe)], cwd=ROOT, text=True, capture_output=True)
            nvec_cpp_text = nvec_cpp.read_text(encoding='utf-8') if nvec_cpp.exists() else ''
            nvec_ok = (nvec_run.returncode == 0
                       and nvec_run.stdout.strip() == '3\n2\n2\n4'
                       and 'qm_to_vector' in nvec_cpp_text
                       and 'qm_to_matrix' in nvec_cpp_text)
        else:
            nvec_run = None
            nvec_cpp_text = ''
            nvec_ok = False
        print(('PASS' if nvec_ok else 'FAIL') + ' native vector/matrix from array variable')
        if not nvec_ok:
            print('nvec build stdout:', nvec_build.stdout)
            print('nvec build stderr:', nvec_build.stderr)
            if nvec_run is not None:
                print('nvec run stdout:', nvec_run.stdout)
                print('nvec cpp:', nvec_cpp_text)
        failed += 0 if nvec_ok else 1
        logical_exe = Path(temp) / ('native_logical.exe' if sys.platform == 'win32' else 'native_logical')
        logical_cpp = Path(temp) / 'native_logical.cpp'
        logical_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/logical_operators.qm', '-o', str(logical_exe), '--emit-cpp', str(logical_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if logical_build.returncode == 0:
            logical_run = subprocess.run([str(logical_exe)], cwd=ROOT, text=True, capture_output=True)
            logical_cpp_text = logical_cpp.read_text(encoding='utf-8') if logical_cpp.exists() else ''
            logical_ok = (logical_run.returncode == 0
                          and logical_run.stdout.strip() == 'and-ok\nor-ok\nprecedence-ok\ncompare-ok'
                          and ' && ' in logical_cpp_text and ' || ' in logical_cpp_text)
        else:
            logical_run = None
            logical_cpp_text = ''
            logical_ok = False
        print(('PASS' if logical_ok else 'FAIL') + ' native logical and/or operators')
        if not logical_ok:
            print('logical build stdout:', logical_build.stdout)
            print('logical build stderr:', logical_build.stderr)
            if logical_run is not None:
                print('logical run stdout:', logical_run.stdout)
                print('logical cpp:', logical_cpp_text)
        failed += 0 if logical_ok else 1
        membership_exe = Path(temp) / ('native_membership.exe' if sys.platform == 'win32' else 'native_membership')
        membership_cpp = Path(temp) / 'native_membership.cpp'
        membership_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/membership_operators.qm', '-o', str(membership_exe), '--emit-cpp', str(membership_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if membership_build.returncode == 0:
            membership_run = subprocess.run([str(membership_exe)], cwd=ROOT, text=True, capture_output=True)
            membership_cpp_text = membership_cpp.read_text(encoding='utf-8') if membership_cpp.exists() else ''
            membership_ok = (membership_run.returncode == 0
                             and membership_run.stdout.strip() == 'array-ok\narray-negative-ok\ntext-ok'
                             and 'qm_collection_contains' in membership_cpp_text and 'qm_text_contains' in membership_cpp_text)
        else:
            membership_run = None
            membership_cpp_text = ''
            membership_ok = False
        print(('PASS' if membership_ok else 'FAIL') + ' native membership operator')
        if not membership_ok:
            print('membership build stdout:', membership_build.stdout)
            print('membership build stderr:', membership_build.stderr)
            if membership_run is not None:
                print('membership run stdout:', membership_run.stdout)
                print('membership cpp:', membership_cpp_text)
        failed += 0 if membership_ok else 1
        not_in_exe = Path(temp) / ('native_not_in.exe' if sys.platform == 'win32' else 'native_not_in')
        not_in_cpp = Path(temp) / 'native_not_in.cpp'
        not_in_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/not_in_operator.qm', '-o', str(not_in_exe), '--emit-cpp', str(not_in_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if not_in_build.returncode == 0:
            not_in_run = subprocess.run([str(not_in_exe)], cwd=ROOT, text=True, capture_output=True)
            not_in_cpp_text = not_in_cpp.read_text(encoding='utf-8') if not_in_cpp.exists() else ''
            not_in_ok = (not_in_run.returncode == 0
                         and not_in_run.stdout.strip() == 'array-ok\narray-negative-ok\ntext-ok\ntext-negative-ok'
                         and '!(' in not_in_cpp_text and ('qm_collection_contains' in not_in_cpp_text or 'qm_text_contains' in not_in_cpp_text))
        else:
            not_in_run = None
            not_in_cpp_text = ''
            not_in_ok = False
        print(('PASS' if not_in_ok else 'FAIL') + ' native not in operator')
        if not not_in_ok:
            print('not in build stdout:', not_in_build.stdout)
            print('not in build stderr:', not_in_build.stderr)
            if not_in_run is not None:
                print('not in run stdout:', not_in_run.stdout)
                print('not in cpp:', not_in_cpp_text)
        failed += 0 if not_in_ok else 1
        vfx_exe = Path(temp) / ('native_vfx_color.exe' if sys.platform == 'win32' else 'native_vfx_color')
        vfx_cpp = Path(temp) / 'native_vfx_color.cpp'
        vfx_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_vfx_color_compositing.qm', '-o', str(vfx_exe), '--emit-cpp', str(vfx_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if vfx_build.returncode == 0:
            vfx_run = subprocess.run([str(vfx_exe)], cwd=ROOT, text=True, capture_output=True)
            vfx_cpp_text = vfx_cpp.read_text(encoding='utf-8') if vfx_cpp.exists() else ''
            vfx_ok = (vfx_run.returncode == 0
                      and vfx_run.stdout.strip() == '0.25\n0.25\n0.5\n0.625\n0.625\n0.75\n0.375\n0.375\n0.375\n0.5\n0.25\n0'
                      and 'overlay_channel' in vfx_cpp_text
                      and 'screen_channel' in vfx_cpp_text
                      and 'alpha_channel' in vfx_cpp_text)
        else:
            vfx_run = None
            vfx_cpp_text = ''
            vfx_ok = False
        print(('PASS' if vfx_ok else 'FAIL') + ' native VFX color compositing')
        if not vfx_ok:
            print('vfx build stdout:', vfx_build.stdout)
            print('vfx build stderr:', vfx_build.stderr)
            if vfx_run is not None:
                print('vfx run stdout:', vfx_run.stdout)
                print('vfx cpp:', vfx_cpp_text)
        failed += 0 if vfx_ok else 1
        motion_exe = Path(temp) / ('native_game_motion.exe' if sys.platform == 'win32' else 'native_game_motion')
        motion_cpp = Path(temp) / 'native_game_motion.cpp'
        motion_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_game_motion.qm', '-o', str(motion_exe), '--emit-cpp', str(motion_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if motion_build.returncode == 0:
            motion_run = subprocess.run([str(motion_exe)], cwd=ROOT, text=True, capture_output=True)
            motion_cpp_text = motion_cpp.read_text(encoding='utf-8') if motion_cpp.exists() else ''
            motion_ok = (motion_run.returncode == 0
                         and motion_run.stdout.strip() == '1\n1\n0.5\n0.5\n0\n0'
                         and 'accelerate' in motion_cpp_text
                         and 'velocity_after_drag' in motion_cpp_text)
        else:
            motion_run = None
            motion_cpp_text = ''
            motion_ok = False
        print(('PASS' if motion_ok else 'FAIL') + ' native game motion helpers')
        if not motion_ok:
            print('motion build stdout:', motion_build.stdout)
            print('motion build stderr:', motion_build.stderr)
            if motion_run is not None:
                print('motion run stdout:', motion_run.stdout)
                print('motion cpp:', motion_cpp_text)
        failed += 0 if motion_ok else 1
        ggg_exe = Path(temp) / ('native_game_grid_helpers.exe' if sys.platform == 'win32' else 'native_game_grid_helpers')
        ggg_cpp = Path(temp) / 'native_game_grid_helpers.cpp'
        ggg_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_game_grid_helpers.qm', '-o', str(ggg_exe), '--emit-cpp', str(ggg_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if ggg_build.returncode == 0:
            ggg_run = subprocess.run([str(ggg_exe)], cwd=ROOT, text=True, capture_output=True)
            ggg_cpp_text = ggg_cpp.read_text(encoding='utf-8') if ggg_cpp.exists() else ''
            ggg_ok = (ggg_run.returncode == 0
                      and ggg_run.stdout.strip() == '1\n-1\n0\n2.75\n3.75\n2.5\n2.25\n1\n0'
                      and 'direction1d' in ggg_cpp_text
                      and 'manhattan_distance2d' in ggg_cpp_text
                      and 'chebyshev_distance2d' in ggg_cpp_text
                      and 'within_tolerance' in ggg_cpp_text)
        else:
            ggg_run = None
            ggg_cpp_text = ''
            ggg_ok = False
        print(('PASS' if ggg_ok else 'FAIL') + ' native game grid helpers')
        if not ggg_ok:
            print('ggg build stdout:', ggg_build.stdout)
            print('ggg build stderr:', ggg_build.stderr)
            if ggg_run is not None:
                print('ggg run stdout:', ggg_run.stdout)
                print('ggg cpp:', ggg_cpp_text)
        failed += 0 if ggg_ok else 1
        ml_exe = Path(temp) / ('native_ml_metrics.exe' if sys.platform == 'win32' else 'native_ml_metrics')
        ml_cpp = Path(temp) / 'native_ml_metrics.cpp'
        ml_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/ml_metrics_optimizer.qm', '-o', str(ml_exe), '--emit-cpp', str(ml_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if ml_build.returncode == 0:
            ml_run = subprocess.run([str(ml_exe)], cwd=ROOT, text=True, capture_output=True)
            ml_cpp_text = ml_cpp.read_text(encoding='utf-8') if ml_cpp.exists() else ''
            ml_ok = (ml_run.returncode == 0
                     and ml_run.stdout.strip() == '0.8\n0.75\n0.75\n0.75\n0.95\n0.125\n1.5'
                     and 'f1_score' in ml_cpp_text
                     and 'gradient_step' in ml_cpp_text
                     and 'huber_loss' in ml_cpp_text)
        else:
            ml_run = None
            ml_cpp_text = ''
            ml_ok = False
        print(('PASS' if ml_ok else 'FAIL') + ' native ML metrics and optimizer')
        if not ml_ok:
            print('ml build stdout:', ml_build.stdout)
            print('ml build stderr:', ml_build.stderr)
            if ml_run is not None:
                print('ml run stdout:', ml_run.stdout)
                print('ml cpp:', ml_cpp_text)
        failed += 0 if ml_ok else 1
        quantum_exe = Path(temp) / ('native_quantum_gates.exe' if sys.platform == 'win32' else 'native_quantum_gates')
        quantum_cpp = Path(temp) / 'native_quantum_gates.cpp'
        quantum_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_quantum_gates.qm', '-o', str(quantum_exe), '--emit-cpp', str(quantum_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if quantum_build.returncode == 0:
            quantum_run = subprocess.run([str(quantum_exe)], cwd=ROOT, text=True, capture_output=True)
            quantum_cpp_text = quantum_cpp.read_text(encoding='utf-8') if quantum_cpp.exists() else ''
            quantum_ok = (quantum_run.returncode == 0
                          and quantum_run.stdout.strip() == '0.707107\n0.707107\n0\n1\n0\n1\n0\n0\n1\n0\n0\n0\n1'
                          and 'bloch_vector' in quantum_cpp_text
                          and 'rotation_y' in quantum_cpp_text
                          and 'cnot' in quantum_cpp_text)
        else:
            quantum_run = None
            quantum_cpp_text = ''
            quantum_ok = False
        print(('PASS' if quantum_ok else 'FAIL') + ' native quantum gates and measurement')
        if not quantum_ok:
            print('quantum build stdout:', quantum_build.stdout)
            print('quantum build stderr:', quantum_build.stderr)
            if quantum_run is not None:
                print('quantum run stdout:', quantum_run.stdout)
                print('quantum cpp:', quantum_cpp_text)
        failed += 0 if quantum_ok else 1
        qsh_exe = Path(temp) / ('native_quantum_statistics_helpers.exe' if sys.platform == 'win32' else 'native_quantum_statistics_helpers')
        qsh_cpp = Path(temp) / 'native_quantum_statistics_helpers.cpp'
        qsh_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_quantum_statistics_helpers.qm', '-o', str(qsh_exe), '--emit-cpp', str(qsh_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if qsh_build.returncode == 0:
            qsh_run = subprocess.run([str(qsh_exe)], cwd=ROOT, text=True, capture_output=True)
            qsh_cpp_text = qsh_cpp.read_text(encoding='utf-8') if qsh_cpp.exists() else ''
            qsh_ok = (qsh_run.returncode == 0
                      and qsh_run.stdout.strip() == '0.5\n-0.5\n0\n1\n0.5\n1\n0.6\n0\n0.5\n25\n0'
                      and 'expectation_z' in qsh_cpp_text
                      and 'purity2' in qsh_cpp_text
                      and 'visibility' in qsh_cpp_text
                      and 'estimated_counts' in qsh_cpp_text)
        else:
            qsh_run = None
            qsh_cpp_text = ''
            qsh_ok = False
        print(('PASS' if qsh_ok else 'FAIL') + ' native quantum statistics helpers')
        if not qsh_ok:
            print('qsh build stdout:', qsh_build.stdout)
            print('qsh build stderr:', qsh_build.stderr)
            if qsh_run is not None:
                print('qsh run stdout:', qsh_run.stdout)
                print('qsh cpp:', qsh_cpp_text)
        failed += 0 if qsh_ok else 1
        gpu_exe = Path(temp) / ('native_gpu_helpers.exe' if sys.platform == 'win32' else 'native_gpu_helpers')
        gpu_cpp = Path(temp) / 'native_gpu_helpers.cpp'
        gpu_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/gpu_dispatch_helpers.qm', '-o', str(gpu_exe), '--emit-cpp', str(gpu_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if gpu_build.returncode == 0:
            gpu_run = subprocess.run([str(gpu_exe)], cwd=ROOT, text=True, capture_output=True)
            gpu_cpp_text = gpu_cpp.read_text(encoding='utf-8') if gpu_cpp.exists() else ''
            gpu_ok = (gpu_run.returncode == 0
                      and gpu_run.stdout.strip() == 'active\ninactive\n4\n0\n1024\n26\n75\n4\n13\n0\n136\n92\n0\n33\n65\n7\n0.75\n0.125\n0.625'
                      and 'required_threads' in gpu_cpp_text
                      and 'shared_mem_bytes' in gpu_cpp_text
                      and 'occupancy_percent' in gpu_cpp_text
                      and 'tile_end_exclusive' in gpu_cpp_text
                      and 'linear_byte_offset' in gpu_cpp_text
                      and 'shared_bank_stride' in gpu_cpp_text
                      and 'occupancy_fraction' in gpu_cpp_text)
        else:
            gpu_run = None
            gpu_cpp_text = ''
            gpu_ok = False
        print(('PASS' if gpu_ok else 'FAIL') + ' native GPU dispatch helpers')
        if not gpu_ok:
            print('gpu build stdout:', gpu_build.stdout)
            print('gpu build stderr:', gpu_build.stderr)
            if gpu_run is not None:
                print('gpu run stdout:', gpu_run.stdout)
                print('gpu cpp:', gpu_cpp_text)
        failed += 0 if gpu_ok else 1
        hdl_exe = Path(temp) / ('native_hdl_helpers.exe' if sys.platform == 'win32' else 'native_hdl_helpers')
        hdl_cpp = Path(temp) / 'native_hdl_helpers.cpp'
        hdl_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/processor_hdl_logic.qm', '-o', str(hdl_exe), '--emit-cpp', str(hdl_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if hdl_build.returncode == 0:
            hdl_run = subprocess.run([str(hdl_exe)], cwd=ROOT, text=True, capture_output=True)
            hdl_cpp_text = hdl_cpp.read_text(encoding='utf-8') if hdl_cpp.exists() else ''
            hdl_ok = (hdl_run.returncode == 0
                      and hdl_run.stdout.strip() == '0\n1\n1\n0\n1\n0\n1\n0\n0\n1\n15\n0\n1\n0\n1\n0'
                      and 'bus_mask' in hdl_cpp_text
                      and 'carry_flag' in hdl_cpp_text
                      and 'borrow_flag' in hdl_cpp_text)
        else:
            hdl_run = None
            hdl_cpp_text = ''
            hdl_ok = False
        print(('PASS' if hdl_ok else 'FAIL') + ' native processor/HDL logic helpers')
        if not hdl_ok:
            print('hdl build stdout:', hdl_build.stdout)
            print('hdl build stderr:', hdl_build.stderr)
            if hdl_run is not None:
                print('hdl run stdout:', hdl_run.stdout)
                print('hdl cpp:', hdl_cpp_text)
        failed += 0 if hdl_ok else 1
        sim_exe = Path(temp) / ('native_ml_similarity.exe' if sys.platform == 'win32' else 'native_ml_similarity')
        sim_cpp = Path(temp) / 'native_ml_similarity.cpp'
        sim_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_ml_similarity.qm', '-o', str(sim_exe), '--emit-cpp', str(sim_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if sim_build.returncode == 0:
            sim_run = subprocess.run([str(sim_exe)], cwd=ROOT, text=True, capture_output=True)
            sim_cpp_text = sim_cpp.read_text(encoding='utf-8') if sim_cpp.exists() else ''
            sim_ok = (sim_run.returncode == 0
                      and sim_run.stdout.strip() == '1\n0\n1\n0.6\n0.8'
                      and 'cosine_similarity' in sim_cpp_text
                      and 'euclidean_distance' in sim_cpp_text
                      and 'manhattan_distance' in sim_cpp_text
                      and 'normalize_vector' in sim_cpp_text)
        else:
            sim_run = None
            sim_cpp_text = ''
            sim_ok = False
        print(('PASS' if sim_ok else 'FAIL') + ' native ML loss and similarity helpers')
        if not sim_ok:
            print('sim build stdout:', sim_build.stdout)
            print('sim build stderr:', sim_build.stderr)
            if sim_run is not None:
                print('sim run stdout:', sim_run.stdout)
                print('sim cpp:', sim_cpp_text)
        failed += 0 if sim_ok else 1
        bc_exe = Path(temp) / ('native_break_continue.exe' if sys.platform == 'win32' else 'native_break_continue')
        bc_cpp = Path(temp) / 'native_break_continue.cpp'
        bc_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_break_continue.qm', '-o', str(bc_exe), '--emit-cpp', str(bc_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if bc_build.returncode == 0:
            bc_run = subprocess.run([str(bc_exe)], cwd=ROOT, text=True, capture_output=True)
            bc_cpp_text = bc_cpp.read_text(encoding='utf-8') if bc_cpp.exists() else ''
            bc_ok = (bc_run.returncode == 0
                     and bc_run.stdout.strip() == '1\n2\n4\n5\n23'
                     and 'break;' in bc_cpp_text
                     and 'continue;' in bc_cpp_text)
        else:
            bc_run = None
            bc_cpp_text = ''
            bc_ok = False
        print(('PASS' if bc_ok else 'FAIL') + ' native break/continue loops')
        if not bc_ok:
            print('bc build stdout:', bc_build.stdout)
            print('bc build stderr:', bc_build.stderr)
            if bc_run is not None:
                print('bc run stdout:', bc_run.stdout)
                print('bc cpp:', bc_cpp_text)
        failed += 0 if bc_ok else 1
        cf_exe = Path(temp) / ('native_control_flow_elif.exe' if sys.platform == 'win32' else 'native_control_flow_elif')
        cf_cpp = Path(temp) / 'native_control_flow_elif.cpp'
        cf_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_control_flow_elif_loops.qm', '-o', str(cf_exe), '--emit-cpp', str(cf_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if cf_build.returncode == 0:
            cf_run = subprocess.run([str(cf_exe)], cwd=ROOT, text=True, capture_output=True)
            cf_cpp_text = cf_cpp.read_text(encoding='utf-8') if cf_cpp.exists() else ''
            cf_ok = (cf_run.returncode == 0
                     and cf_run.stdout.strip() == 'three\n40\n1\n3\n4'
                     and ('else if' in cf_cpp_text or '} else {' in cf_cpp_text)
                     and 'break;' in cf_cpp_text
                     and 'continue;' in cf_cpp_text)
        else:
            cf_run = None
            cf_cpp_text = ''
            cf_ok = False
        print(('PASS' if cf_ok else 'FAIL') + ' native elif and loop-form control flow')
        if not cf_ok:
            print('cf build stdout:', cf_build.stdout)
            print('cf build stderr:', cf_build.stderr)
            if cf_run is not None:
                print('cf run stdout:', cf_run.stdout)
                print('cf cpp:', cf_cpp_text)
        failed += 0 if cf_ok else 1
        bw_exe = Path(temp) / ('native_bitwise_ops.exe' if sys.platform == 'win32' else 'native_bitwise_ops')
        bw_cpp = Path(temp) / 'native_bitwise_ops.cpp'
        bw_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_bitwise_ops.qm', '-o', str(bw_exe), '--emit-cpp', str(bw_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if bw_build.returncode == 0:
            bw_run = subprocess.run([str(bw_exe)], cwd=ROOT, text=True, capture_output=True)
            bw_cpp_text = bw_cpp.read_text(encoding='utf-8') if bw_cpp.exists() else ''
            bw_ok = (bw_run.returncode == 0
                     and bw_run.stdout.strip() == '8\n14\n48\n3\n-13\n12\n1\n1\n15\n511'
                     and 'qm_shift_left(' in bw_cpp_text
                     and 'qm_shift_right(' in bw_cpp_text
                     and 'BIT_AND' not in bw_cpp_text
                     and 'SHIFT_LEFT' not in bw_cpp_text)
        else:
            bw_run = None
            bw_cpp_text = ''
            bw_ok = False
        print(('PASS' if bw_ok else 'FAIL') + ' native bitwise and shift operators')
        if not bw_ok:
            print('bw build stdout:', bw_build.stdout)
            print('bw build stderr:', bw_build.stderr)
            if bw_run is not None:
                print('bw run stdout:', bw_run.stdout)
                print('bw cpp:', bw_cpp_text)
        failed += 0 if bw_ok else 1
        cba_exe = Path(temp) / ('native_compound_bitwise_assign.exe' if sys.platform == 'win32' else 'native_compound_bitwise_assign')
        cba_cpp = Path(temp) / 'native_compound_bitwise_assign.cpp'
        cba_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_compound_bitwise_assign.qm', '-o', str(cba_exe), '--emit-cpp', str(cba_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if cba_build.returncode == 0:
            cba_run = subprocess.run([str(cba_exe)], cwd=ROOT, text=True, capture_output=True)
            cba_cpp_text = cba_cpp.read_text(encoding='utf-8') if cba_cpp.exists() else ''
            cba_ok = (cba_run.returncode == 0
                      and cba_run.stdout.strip() == '192\n207\n48\n12\n0\n7\n56\n10\n12\n0'
                      and 'qm_shift_left(' in cba_cpp_text
                      and 'qm_shift_right(' in cba_cpp_text
                      and 'BIT_AND' not in cba_cpp_text
                      and 'SHIFT_LEFT' not in cba_cpp_text)
        else:
            cba_run = None
            cba_cpp_text = ''
            cba_ok = False
        print(('PASS' if cba_ok else 'FAIL') + ' native compound bitwise assignments')
        if not cba_ok:
            print('cba build stdout:', cba_build.stdout)
            print('cba build stderr:', cba_build.stderr)
            if cba_run is not None:
                print('cba run stdout:', cba_run.stdout)
                print('cba cpp:', cba_cpp_text)
        failed += 0 if cba_ok else 1
        bxr_exe = Path(temp) / ('native_bitwise_xor_ops.exe' if sys.platform == 'win32' else 'native_bitwise_xor_ops')
        bxr_cpp = Path(temp) / 'native_bitwise_xor_ops.cpp'
        bxr_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_bitwise_xor_ops.qm', '-o', str(bxr_exe), '--emit-cpp', str(bxr_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if bxr_build.returncode == 0:
            bxr_run = subprocess.run([str(bxr_exe)], cwd=ROOT, text=True, capture_output=True)
            bxr_cpp_text = bxr_cpp.read_text(encoding='utf-8') if bxr_cpp.exists() else ''
            bxr_ok = (bxr_run.returncode == 0
                      and bxr_run.stdout.strip() == '6\n3\n0\n1\n6\n6\n6'
                      and '^=' in bxr_cpp_text
                      and 'bxor' not in bxr_cpp_text
                      and 'BIT_XOR' not in bxr_cpp_text)
        else:
            bxr_run = None
            bxr_cpp_text = ''
            bxr_ok = False
        print(('PASS' if bxr_ok else 'FAIL') + ' native bitwise xor operator and compound assignment')
        if not bxr_ok:
            print('bxr build stdout:', bxr_build.stdout)
            print('bxr build stderr:', bxr_build.stderr)
            if bxr_run is not None:
                print('bxr run stdout:', bxr_run.stdout)
                print('bxr cpp:', bxr_cpp_text)
        failed += 0 if bxr_ok else 1
        pbh_exe = Path(temp) / ('native_processor_bit_helpers.exe' if sys.platform == 'win32' else 'native_processor_bit_helpers')
        pbh_cpp = Path(temp) / 'native_processor_bit_helpers.cpp'
        pbh_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_processor_bit_helpers.qm', '-o', str(pbh_exe), '--emit-cpp', str(pbh_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if pbh_build.returncode == 0:
            pbh_run = subprocess.run([str(pbh_exe)], cwd=ROOT, text=True, capture_output=True)
            pbh_cpp_text = pbh_cpp.read_text(encoding='utf-8') if pbh_cpp.exists() else ''
            pbh_ok = (pbh_run.returncode == 0
                      and pbh_run.stdout.strip() == '149\n178\n208\n5\n178\n178\n0\n255\n0\n8'
                      and 'rotate_left8' in pbh_cpp_text
                      and 'rotate_right8' in pbh_cpp_text
                      and 'reverse_bits8' in pbh_cpp_text
                      and 'popcount8' in pbh_cpp_text
                      and 'qm_shift_left(' in pbh_cpp_text
                      and 'qm_shift_right(' in pbh_cpp_text)
        else:
            pbh_run = None
            pbh_cpp_text = ''
            pbh_ok = False
        print(('PASS' if pbh_ok else 'FAIL') + ' native processor bit helpers')
        if not pbh_ok:
            print('pbh build stdout:', pbh_build.stdout)
            print('pbh build stderr:', pbh_build.stderr)
            if pbh_run is not None:
                print('pbh run stdout:', pbh_run.stdout)
                print('pbh cpp:', pbh_cpp_text)
        failed += 0 if pbh_ok else 1
        pbh2_exe = Path(temp) / ('native_processor_bit_helpers2.exe' if sys.platform == 'win32' else 'native_processor_bit_helpers2')
        pbh2_cpp = Path(temp) / 'native_processor_bit_helpers2.cpp'
        pbh2_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_processor_bit_helpers2.qm', '-o', str(pbh2_exe), '--emit-cpp', str(pbh2_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if pbh2_build.returncode == 0:
            pbh2_run = subprocess.run([str(pbh2_exe)], cwd=ROOT, text=True, capture_output=True)
            pbh2_cpp_text = pbh2_cpp.read_text(encoding='utf-8') if pbh2_cpp.exists() else ''
            pbh2_ok = (pbh2_run.returncode == 0
                       and pbh2_run.stdout.strip() == '91\n1\n0\n2\n8\n0\n2\n8\n7'
                       and 'swap_nibbles8' in pbh2_cpp_text
                       and 'parity8' in pbh2_cpp_text
                       and 'leading_zeros8' in pbh2_cpp_text
                       and 'trailing_zeros8' in pbh2_cpp_text)
        else:
            pbh2_run = None
            pbh2_cpp_text = ''
            pbh2_ok = False
        print(('PASS' if pbh2_ok else 'FAIL') + ' native processor bit helpers 2')
        if not pbh2_ok:
            print('pbh2 build stdout:', pbh2_build.stdout)
            print('pbh2 build stderr:', pbh2_build.stderr)
            if pbh2_run is not None:
                print('pbh2 run stdout:', pbh2_run.stdout)
                print('pbh2 cpp:', pbh2_cpp_text)
        failed += 0 if pbh2_ok else 1
        xor_exe = Path(temp) / ('native_xor.exe' if sys.platform == 'win32' else 'native_xor')
        xor_cpp = Path(temp) / 'native_xor.cpp'
        xor_build = subprocess.run([sys.executable, str(ROOT / 'quantc.py'), 'tests/native_xor_input.qm', '-o', str(xor_exe), '--emit-cpp', str(xor_cpp), '--compiler', Path(compiler).name], cwd=ROOT, text=True, capture_output=True)
        if xor_build.returncode == 0:
            xor_run = subprocess.run([str(xor_exe)], cwd=ROOT, text=True, capture_output=True)
            xor_cpp_text = xor_cpp.read_text(encoding='utf-8') if xor_cpp.exists() else ''
            xor_ok = (xor_run.returncode == 0
                      and xor_run.stdout.strip() == 'xor-true-ok\nxor-false-ok'
                      and ' != ' in xor_cpp_text and 'XOR_BOOL' not in xor_cpp_text)
        else:
            xor_run = None
            xor_cpp_text = ''
            xor_ok = False
        print(('PASS' if xor_ok else 'FAIL') + ' native boolean xor operator')
        if not xor_ok:
            print('xor build stdout:', xor_build.stdout)
            print('xor build stderr:', xor_build.stderr)
            if xor_run is not None:
                print('xor run stdout:', xor_run.stdout)
                print('xor cpp:', xor_cpp_text)
        failed += 0 if xor_ok else 1
else:
    print('SKIP native C++20 compile-and-run (g++/clang++ unavailable)')

print(f'{len(CASES)-smoke_failed}/{len(CASES)} smoke tests passed; native integration checks included when toolchain available')
sys.exit(1 if failed else 0)

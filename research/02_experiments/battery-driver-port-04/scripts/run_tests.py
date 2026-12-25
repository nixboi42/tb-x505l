import json,pathlib,subprocess,sys
R=pathlib.Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(R/'scripts/extract_tests.py')],check=True)
compiler='/usr/lib/llvm-22/bin/clang'
cmd=[compiler,'-std=c11','-O1','-g','-Wall','-Wextra','-Werror','-Wshadow',
     '-Wformat=2','-Wstrict-prototypes','-fsanitize=address,undefined','-fno-omit-frame-pointer',
     str(R/'tests/tests.c'),'-o','/tmp/tbx505x-phase04-tests']
out=subprocess.run(cmd,capture_output=True,text=True)
(R/'tests/compile.log').write_text('$ '+' '.join(cmd)+'\n'+out.stdout+out.stderr+'\nexit='+str(out.returncode)+'\n')
if out.returncode: print(out.stderr);sys.exit(out.returncode)
out=subprocess.run(['/tmp/tbx505x-phase04-tests'],capture_output=True,text=True)
(R/'tests/run.log').write_text(out.stdout+out.stderr+'\nexit='+str(out.returncode)+'\n')
versions=subprocess.check_output([compiler,'--version'],text=True)
(R/'tests/toolchain.txt').write_text(versions)
assert out.returncode==0,out.stderr
strict=[compiler,'-std=c11','-Wall','-Wextra','-Werror','-Wconversion','-Wshadow','-Wstrict-prototypes',
        '-fsyntax-only',str(R/'tests/model-typecheck.c')]
checked=subprocess.run(strict,capture_output=True,text=True)
(R/'tests/model-strict-compile.log').write_text('$ '+' '.join(strict)+'\n'+checked.stdout+checked.stderr+'\nexit='+str(checked.returncode)+'\n')
assert checked.returncode==0,checked.stderr
(R/'tests/results.json').write_text(json.dumps(dict(compile_exit=0,run_exit=0,warnings=0,
    sanitizers=['address','undefined'],scope='memory-only donor excerpts + proposed policy/ceiling design model',
    production_kernel_prototype=False),indent=2)+'\n')
print(out.stdout)

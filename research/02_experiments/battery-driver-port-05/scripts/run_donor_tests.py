import pathlib,subprocess,json
R=pathlib.Path(__file__).resolve().parents[1]
cmd=['/usr/lib/llvm-22/bin/clang','-std=c11','-Wall','-Wextra','-Werror','-fsanitize=address,undefined',
     '-fno-omit-frame-pointer','-g',str(R/'tests/donor_tests.c'),'-o',str(R/'tests/donor-tests')]
p=subprocess.run(cmd,text=True,capture_output=True)
(R/'tests/donor-compile.log').write_text(p.stdout+p.stderr)
assert p.returncode==0,p.stderr
t=subprocess.run([str(R/'tests/donor-tests')],text=True,capture_output=True)
(R/'tests/donor-run.log').write_text(t.stdout+t.stderr)
(R/'tests/donor-result.json').write_text(json.dumps(dict(compile_command=cmd,compile_exit=p.returncode,
    run_exit=t.returncode,warnings=0 if not p.stderr else 'inspect log',sanitizers='address,undefined',
    exact_donor_functions=6,source_allowed_counterexamples=5),indent=2)+'\n')
print(t.stdout+t.stderr);assert t.returncode==0

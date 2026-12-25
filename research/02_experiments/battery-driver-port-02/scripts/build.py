import pathlib, subprocess, shutil, json, hashlib, sys
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
B=W.parent/'battery-phase-a-build'
P=pathlib.Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-09/build')
env=__import__('os').environ.copy()
env['PATH']='/usr/lib/llvm-22/bin:'+env['PATH']
def run(args, log):
    with (R/'build'/log).open('w') as f:
        f.write('COMMAND: '+' '.join(map(str,args))+'\n'); f.flush()
        ret=subprocess.run(list(map(str,args)), stdout=f, stderr=subprocess.STDOUT, env=env).returncode
    print(log, ret, flush=True)
    if ret:
        print((R/'build'/log).read_text()[-9000:]);sys.exit(ret)
if not B.exists():
    B.mkdir()
    shutil.copyfile(P/'.config',B/'.config')
    shutil.copyfile(P/'.config',R/'build/accepted.config')
    subprocess.run([str(W/'scripts/config'),'--file',str(B/'.config'),'--module','QCOM_BATTERY_COMMON'],check=True)
    (R/'build/compiler-version.txt').write_bytes(subprocess.check_output(['/usr/lib/llvm-22/bin/clang','--version']))
    (R/'build/llvm-version.txt').write_bytes(subprocess.check_output(['/usr/lib/llvm-22/bin/ld.lld','--version']))
make=['make','-C',W,'O='+str(B),'ARCH=arm64','LLVM=1','LOCALVERSION=',
      'PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole']
run(make+['olddefconfig'],'01-olddefconfig.log')
run(make+['-j4','modules_prepare'],'02-prepare.log')
shutil.copyfile(P/'Module.symvers',B/'Module.symvers')
shutil.copyfile(P/'Module.symvers',R/'build/accepted.Module.symvers')
shutil.copyfile(B/'.config',R/'build/phase-a.config')
attempt=sys.argv[1] if len(sys.argv)>1 else '1'
if '--clean' in sys.argv:
    run(make+['M='+str(W/'drivers/power/supply/qcom-battery-common'),'clean'],f'clean-{attempt}.log')
run(make+['W=1','-j4','M='+str(W/'drivers/power/supply/qcom-battery-common'),'modules'],f'03-compile-{attempt}.log')

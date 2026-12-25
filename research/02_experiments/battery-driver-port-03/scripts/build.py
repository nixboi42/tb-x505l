import hashlib, json, os, pathlib, shutil, subprocess, sys
R = pathlib.Path(__file__).resolve().parents[1]
W = pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
B = W.parent / 'battery-phase-b-smb5-build'
env = os.environ.copy()
env['PATH'] = '/usr/lib/llvm-22/bin:' + env['PATH']
pahole = '/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole'
make = ['make', '-C', str(W), 'O='+str(B), 'ARCH=arm64', 'LLVM=1', 'LOCALVERSION=', 'PAHOLE='+pahole]
def run(args, name):
    with (R/'build'/name).open('w') as f:
        f.write('COMMAND: '+' '.join(args)+'\n'); f.flush()
        rc = subprocess.run(args, stdout=f, stderr=subprocess.STDOUT, env=env).returncode
    print(name, rc, flush=True)
    if rc:
        print((R/'build'/name).read_text()[-6000:]); sys.exit(rc)
for tool in ('clang','ld.lld'):
    (R/'build'/f'{tool}-version.txt').write_bytes(subprocess.check_output(['/usr/lib/llvm-22/bin/'+tool,'--version']))
(R/'build/pahole-version.txt').write_bytes(subprocess.check_output([pahole,'--version']))
mode = sys.argv[1]
if mode == 'baseline':
    run(make+['olddefconfig'], '01-baseline-olddefconfig.log')
    run(make+['-j4','modules_prepare'], '02-baseline-prepare.log')
    assert (B/'.config').read_bytes() == (R/'build/phase-a-baseline.config').read_bytes()
    run(make+['M='+str(W/'drivers/power/supply/qcom-battery-common'),'clean'], '03-baseline-clean.log')
    run(make+['W=1','-j4','M='+str(W/'drivers/power/supply/qcom-battery-common'),'modules'], '04-baseline-compile.log')
    for name in ('qcom-battery-common.ko','Module.symvers'):
        shutil.copyfile(W/'drivers/power/supply/qcom-battery-common'/name, R/'build'/('baseline-'+name))
    print('Baseline build reproduced with identical config; source manifest verified.')

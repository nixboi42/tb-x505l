import pathlib, shutil, subprocess
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
B=W.parent/'battery-phase-a-build'
for n in ['01-olddefconfig.log','02-prepare.log','phase-a.config']:
    shutil.copyfile(R/'build'/n,R/'build'/('initial-'+n))
shutil.copyfile(R/'build/accepted.config',B/'.config')
subprocess.run([str(W/'scripts/config'),'--file',str(B/'.config'),'--module','QCOM_BATTERY_COMMON'],check=True)
P=pathlib.Path('/home/user/tbx505x/session-2026-09-27/build/display-probe-02-resume1/vmlinux')
shutil.copyfile(P,B/'vmlinux')
subprocess.run(['make','-C',str(W),'O='+str(B),'ARCH=arm64','LLVM=-22',
                'M='+str(W/'drivers/power/supply/qcom-battery-common'),'clean'],check=True)
print('Accepted config restored; existing pahole 1.31 and frozen vmlinux used for BTF.')

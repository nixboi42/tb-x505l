import hashlib, json, os, pathlib, re, shutil, subprocess
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
B=W.parent/'battery-phase-b-smb5-build'
D=R.parent/'battery-driver-port-01/source/stock/drivers/power/supply/qcom'
env=os.environ.copy();env['PATH']='/usr/lib/llvm-22/bin:'+env['PATH']
pahole='/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole'
make=['make','-C',str(W),'O='+str(B),'ARCH=arm64','LLVM=1','LOCALVERSION=','PAHOLE='+pahole,'W=1','-j4']
def execute(args, name):
    with (R/'build'/name).open('w') as f:
        f.write('COMMAND: '+' '.join(args)+'\n');f.flush()
        rc=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,env=env).returncode
    print(name,rc,flush=True)
    return rc
for name in ('qcom-battery-common.ko','Module.symvers'):
    shutil.copyfile(W/'drivers/power/supply/qcom-battery-common'/name,R/'build'/('baseline-'+name))
assert not re.search(r'\bwarning:',(R/'build/04-baseline-compile.log').read_text())
files=['qpnp-smb5.c','smb5-lib.c','smb5-lib.h','smb5-reg.h','battery.c','battery.h',
       'step-chg-jeita.c','step-chg-jeita.h','schgm-flash.c','schgm-flash.h','storm-watch.c','storm-watch.h']
for n in files:shutil.copyfile(D/n,R/'staging'/n)
(R/'staging/Makefile').write_text('obj-m += smb5-donor-diagnostic.o\nsmb5-donor-diagnostic-y := qpnp-smb5.o smb5-lib.o battery.o step-chg-jeita.o schgm-flash.o storm-watch.o\n')
raw_rc=execute(make+['M='+str(R/'staging'),'modules'],'05-unadapted-donor-diagnostic.log')
assert raw_rc!=0
# Isolate the exact donor callback; test declarations supply only fields it
# accesses. No control implementation is supplied and no link/load is attempted.
s=(D/'qpnp-smb5.c').read_text()
start=s.index('static int thermal_notifier_callback(')
end=s.index('\nstatic int lct_register_powermanger',start)
body=s[start:end].strip()
P=R/'tests/thermal-api';P.mkdir(parents=True,exist_ok=True)
prefix='''/* Diagnostic only: exact donor callback with minimal test declarations. */
#include <linux/fb.h>
#include <linux/workqueue.h>
#include <linux/power_supply.h>
struct smb_charger { struct notifier_block notifier; struct work_struct fb_notify_work; };
extern bool lct_backlight_off;
'''
(P/'thermal-api-probe.c').write_text(prefix+body.replace('static int thermal_notifier_callback','static int __maybe_unused thermal_notifier_callback',1)+'\n')
(P/'Makefile').write_text('obj-m += thermal-api-probe.o\n')
thermal_rc=execute(make+['M='+str(P),'thermal-api-probe.o'],'06-thermal-api-diagnostic.log')
assert thermal_rc!=0
log=(R/'build/06-thermal-api-diagnostic.log').read_text()
assert "undeclared identifier 'FB_EARLY_EVENT_BLANK'" in log
assert "undeclared identifier 'FB_EVENT_BLANK'" in log
observer_tokens=['FB_EARLY_EVENT_BLANK','FB_EVENT_BLANK','msm_drm_register_client','drm_panel_notifier_register']
observer_hits=[]
for root in (W/'drivers/gpu',W/'drivers/video',W/'include'):
    for p in root.rglob('*'):
        if not p.is_file() or p.suffix not in ('.c','.h'):continue
        for i,l in enumerate(p.read_text(errors='replace').splitlines(),1):
            for t in observer_tokens:
                if t in l:observer_hits.append(dict(file=str(p.relative_to(W)),line=i,token=t))
record=dict(raw_donor_returncode=raw_rc,thermal_diagnostic_returncode=thermal_rc,
            thermal_donor_file='drivers/power/supply/qcom/qpnp-smb5.c',
            thermal_callback_start=s[:start].count('\n')+1,
            thermal_callback_original_sha256=hashlib.sha256(body.encode()).hexdigest(),
            observer_tokens=observer_tokens,observer_hits=observer_hits,
            baseline_build_pass=True,baseline_config_identical=True,
            phase_b_production_files_ported=[],phase_b_module_built=False,
            classification='SAFETY_SEMANTICS_BLOCKED')
(R/'raw/compile-diagnostics.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))

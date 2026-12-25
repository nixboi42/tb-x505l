import hashlib,json,pathlib,shutil,subprocess
R=pathlib.Path(__file__).resolve().parents[1];P=R.parent
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
records=[]
def copy(src,rel):
    dst=R/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    records.append(dict(source=str(src),saved=rel,sha256=sha(dst),bytes=dst.stat().st_size))
for p in sorted((P/'battery-driver-port-01/source/stock/drivers/power/supply/qcom').glob('*')):
    if p.is_file():copy(p,'raw/donor/qcom/'+p.name)
copy(P/'battery-driver-port-01/source/stock/drivers/usb/phy/phy-msm-usb.c','raw/donor/phy-msm-usb.c')
for name in ['qpnp-smb5.c','smb5-lib.c','smb5-lib.h','smb5-reg.h','battery.c','step-chg-jeita.c','schgm-flash.c']:
    assert sha(R/'raw/donor/qcom'/name)==sha(P/'battery-driver-port-04/raw/donor'/name),name
for rel in ['include/linux/pmic-voter.h','include/linux/power_supply.h','include/linux/regmap.h','include/linux/spmi.h']:
    copy(P/'battery-driver-port-01/source/stock'/rel,'raw/donor/'+rel)
for rel in ['drivers/mfd/qcom-spmi-pmic.c','drivers/base/regmap/regmap-spmi.c','drivers/base/regmap/regmap.c',
            'drivers/base/regmap/internal.h','drivers/base/regmap/regmap-debugfs.c',
            'drivers/spmi/spmi.c','drivers/spmi/spmi-pmic-arb.c',
            'drivers/power/supply/qcom-battery-common/voter.c','include/linux/qcom-battery-voter.h']:
    if (W/rel).exists():copy(W/rel,'raw/target/'+rel)
    else:records.append(dict(source=str(W/rel),missing=True))
for rel in ['dt/x505x/boot/candidate-001.json','dt/x505x/dtbo/candidate-019.json',
            'dt/x505x/selected-power-tree.json','dt/x505x/stock.config','X505X_POWER_DT.md']:
    copy(P/'battery-bringup-02'/rel,'raw/stock/'+pathlib.Path(rel).name)
copy(W.parent/'battery-phase-b-smb5-build/.config','raw/target/accepted.config')
external=R/'raw/donor/smb1355-charger.c'
records.append(dict(source='https://raw.githubusercontent.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X/115aa7f0b35f16fda3c7f3b9b08715471849cc25/drivers/power/supply/qcom/smb1355-charger.c',
                    saved=external.relative_to(R).as_posix(),sha256=sha(external),bytes=external.stat().st_size,
                    identity='PINNED_RELATED_DONOR_SOURCE, not exact4.9.205 production source'))
status=subprocess.check_output(['git','-C',str(W),'status','--porcelain=v1'],text=True)
assert status==''
(R/'raw/source-receipt.json').write_text(json.dumps(records,indent=2)+'\n')
(R/'raw/initial-worktree.json').write_text(json.dumps(dict(worktree=str(W),status=status,
    head=subprocess.check_output(['git','-C',str(W),'rev-parse','HEAD'],text=True).strip(),
    config_sha256=sha(W.parent/'battery-phase-b-smb5-build/.config')),indent=2)+'\n')
print(json.dumps(dict(files=len(records),missing=[x['source'] for x in records if x.get('missing')]),indent=2))

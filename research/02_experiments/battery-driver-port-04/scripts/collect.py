import hashlib,json,pathlib,re,shutil,subprocess
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
P=R.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot(src,rel):
    dest=R/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
    return dict(source=str(src),saved=rel,sha256=sha(src),bytes=src.stat().st_size)
paths=['include/drm/drm_panel.h','drivers/gpu/drm/drm_panel.c','include/drm/drm_client.h',
       'drivers/gpu/drm/drm_client.c','drivers/gpu/drm/drm_client_event.c','drivers/gpu/drm/drm_fb_helper.c',
       'drivers/gpu/drm/drm_client_modeset.c','drivers/gpu/drm/drm_bridge.c','drivers/gpu/drm/bridge/panel.c',
       'drivers/gpu/drm/msm/dsi/dsi_manager.c','drivers/gpu/drm/msm/msm_kms.c','drivers/gpu/drm/msm/msm_drv.c',
       'drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c',
       'include/linux/fb.h','drivers/video/fbdev/core/fbmem.c','drivers/video/fbdev/core/fb_notify.c',
       'include/linux/suspend.h','kernel/power/main.c','kernel/power/suspend.c',
       'include/linux/backlight.h','drivers/video/backlight/backlight.c',
       'include/linux/thermal.h','drivers/thermal/thermal_core.c','include/linux/notifier.h']
records=[];missing=[]
for rel in paths:
    if (W/rel).exists():records.append(snapshot(W/rel,'raw/target/'+rel))
    else:missing.append(rel)
records.append(snapshot(W.parent/'battery-phase-b-smb5-build/.config','raw/target/accepted.config'))
for rel in ['dt/x505x/stock.config','dt/x505x/selected-power-tree.json','firmware/x505x/vendor/etc/thermal-engine.conf',
            'raw/x505x-vendor-recovery-receipt.json','raw/x505x-recovery-receipt.json']:
    records.append(snapshot(P/'battery-bringup-02'/rel,'raw/stock/'+rel))
for n in ['qpnp-smb5.c','smb5-lib.c','smb5-lib.h','smb5-reg.h','battery.c','step-chg-jeita.c','schgm-flash.c']:
    records.append(snapshot(P/'battery-driver-port-03/staging'/n,'raw/donor/'+n))
records.append(snapshot(P/'battery-driver-port-01/source/stock/include/linux/fb.h','raw/donor/fb.h'))
records.append(snapshot(P/'display-permanent-01/PERMANENT_DISPLAY_RESULT.md','raw/target/permanent-display-evidence.md'))
for p in sorted((R/'raw/vendor-extract').rglob('*')):
    if p.is_file():records.append(dict(source='validated stock vendor.img member '+p.relative_to(R/'raw/vendor-extract').as_posix(),saved=p.relative_to(R).as_posix(),sha256=sha(p),bytes=p.stat().st_size))
blob=(R/'raw/vendor-extract/bin/thermal-engine').read_bytes()
strings=[m.group().decode('ascii') for m in re.finditer(rb'[ -~]{5,}',blob)]
matches=[x for x in strings if re.search(r'charge_control|thermalcall|/sys/.+batt|wait_for_fb|fb0|screen|battery|quiet-therm',x,re.I)]
(R/'raw/stock-thermal-binary-strings.txt').write_text('\n'.join(matches)+'\n')
tokens=['FB_EARLY_EVENT_BLANK','FB_EVENT_BLANK','drm_panel_add_follower','panel_prepared','panel_enabled',
        'panel_unpreparing','panel_disabling','drm_panel_disable','drm_panel_enable','drm_client_dev_suspend',
        'drm_client_dev_resume','register_pm_notifier','blocking_notifier','thermal_notify','drm_atomic_helper_suspend',
        'drm_mode_config_helper_suspend']
hits=[]
for rec in records:
    p=R/rec['saved']
    if p.suffix not in ('.c','.h'):continue
    for i,l in enumerate(p.read_text(errors='replace').splitlines(),1):
        if any(t in l for t in tokens):hits.append(dict(file=rec['saved'],line=i,text=l))
(R/'raw/target-api-hits.json').write_text(json.dumps(hits,indent=2)+'\n')
status=subprocess.check_output(['git','-C',str(W),'status','--porcelain=v1']).decode()
assert status==''
initial=dict(worktree=str(W),head=subprocess.check_output(['git','-C',str(W),'rev-parse','HEAD']).decode().strip(),
             status=status,source_manifest_sha256=sha(P/'battery-driver-port-03/SOURCE_SHA256SUMS'),
             config_sha256=sha(W.parent/'battery-phase-b-smb5-build/.config'))
(R/'raw/initial-worktree.json').write_text(json.dumps(initial,indent=2)+'\n')
(R/'raw/source-receipt.json').write_text(json.dumps(dict(local=records,missing_target_paths=missing),indent=2)+'\n')
print(json.dumps(dict(snapshot_files=len(records),missing_paths=missing,thermal_strings=matches[:25],worktree=initial),indent=2))

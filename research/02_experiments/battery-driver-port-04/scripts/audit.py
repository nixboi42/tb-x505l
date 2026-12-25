import hashlib, json, pathlib, re, subprocess
R = pathlib.Path(__file__).resolve().parents[1]
W = pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name, obj): (R/name).write_text(json.dumps(obj, indent=2)+'\n')
rows = []
for n in ['qpnp-smb5.c','smb5-lib.c','battery.c','step-chg-jeita.c','schgm-flash.c']:
    p=R/'raw/donor'/n; s=p.read_text()
    for m in re.finditer(r'\b(smblib_(?:write|masked_write|batch_write|set_charge_param|set_icl_current|set_usb_suspend)|regmap_(?:write|bulk_write|update_bits))\s*\(', s):
        end=m.end(); depth=1
        while depth and end<len(s):
            depth += (s[end]=='(')-(s[end]==')'); end+=1
        rows.append(dict(file=n,line=s.count('\n',0,m.start())+1,call=' '.join(s[m.start():end].split())))
write('raw/write-call-inventory.json', rows)
nodes=json.loads((R/'raw/stock/dt/x505x/selected-power-tree.json').read_text())
chosen=[]
for n in nodes:
    if (n['path'].endswith('/quiet-therm-adc') or n['path'].endswith('/quiet-therm-step')
        or n['path'] in ['/qcom,battery-data/qcom,atl_4850mah','/qcom,battery-data/qcom,sunwoda_4850mah']
        or 'qcom,thermal-mitigation' in n['properties']): chosen.append(n)
write('raw/selected-contract-nodes.json', chosen)
# Search actual pinned target source, including APIs missed by Phase 03's name scan.
patterns=['FB_EARLY_EVENT_BLANK','FB_EVENT_BLANK','drm_register_client','msm_drm_register_client',
          'drm_panel_notifier_register','register_early_suspend','drm_panel_add_follower',
          'backlight_register_notifier','drm_client_dev_suspend','drm_client_dev_resume']
hits={p:[] for p in patterns}
for top in ['include','drivers/gpu','drivers/video','kernel/power']:
    for f in (W/top).rglob('*'):
        if f.suffix not in ['.c','.h']: continue
        for i,l in enumerate(f.read_text(errors='replace').splitlines(),1):
            for pat in patterns:
                if pat in l: hits[pat].append(dict(file=f.relative_to(W).as_posix(),line=i,text=l))
write('raw/target-extended-api-search.json', hits)
records=[]
commit='115aa7f0b35f16fda3c7f3b9b08715471849cc25'
for name,rel in [('fbmem.c','drivers/video/fbdev/core/fbmem.c'),('fb_notify.c','drivers/video/fbdev/core/fb_notify.c'),('mdss_fb.c','drivers/video/fbdev/msm/mdss_fb.c')]:
    records.append(dict(path='raw/donor/'+name,sha256=sha(R/'raw/donor'/name),source='https://raw.githubusercontent.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X/'+commit+'/'+rel,commit=commit))
write('raw/donor-producer-retrieval.json', records)
image=R.parent/'battery-bringup-02/firmware/x505x/image/vendor.img'
expected='23907b2dc4b35dac04d446400940d6f7f856e9a5394752cd583bcc6229445e30'
assert sha(image)==expected
write('raw/vendor-member-extraction.json', dict(image=str(image),image_sha256=expected,
    method='7-Zip 26.03 read-only member extraction from preserved matched S001149 vendor.img',
    members=[dict(path=p.relative_to(R/'raw/vendor-extract').as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted((R/'raw/vendor-extract').rglob('*')) if p.is_file()],
    extraction_result='5 files, Everything is Ok; sparse-image archive data-after-end warning retained as format limitation',
    evidence_scope='static config/init and binary strings; no live execution or production kernel disassembly'))
print(json.dumps(dict(write_calls=len(rows),target_api_hits={p:len(v) for p,v in hits.items()},stock_nodes=len(chosen)),indent=2))

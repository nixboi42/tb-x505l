from pathlib import Path
import re,hashlib,json,subprocess,os,shutil
src=Path('/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src')
kg=Path('outputs/display-freeze-01/known-good');out=kg.parent
base='57ea9b913b941efb86215f9997e13c8ad7172986';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
changed=subprocess.check_output(['git','-C',str(src),'diff','--name-only',base]).decode().splitlines()
expected={'arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts','drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c','drivers/soc/qcom/ubwc_config.c','drivers/gpu/drm/msm/Kconfig','drivers/gpu/drm/msm/Makefile','drivers/gpu/drm/msm/dsi/phy/dsi_phy.c','drivers/gpu/drm/msm/dsi/phy/dsi_phy.h','drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c','drivers/gpu/drm/msm/dsi/dsi_host.c'}
assert set(changed)==expected,changed
for name in changed:
    data=(src/name).read_text()
    assert not re.search(r'TBX505X_TRACE|tbx_probe|probe=|tbx0[3-9]|tbx1[0-2]|kretprobe|register_kprobe|hrtimer|fb_sample',data,re.I),name
    dest=out/'clean-source'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src/name,dest)
# All pure diagnostic changed paths must be byte-identical to baseline.
diagnostic=[n for n in (kg/'SOURCE_STATUS.txt').read_text().splitlines() if n.startswith(' M ')]
for row in diagnostic:
    name=row[3:]
    if name not in expected:
        assert (src/name).read_bytes()==subprocess.check_output(['git','-C',str(src),'show',base+':'+name]),name
for name in ['arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts','drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c','drivers/soc/qcom/ubwc_config.c']:
    assert (src/name).read_bytes()==(kg/'changed-source'/name).read_bytes(),name
# Ensure PHY programming sequence, register values and waits are identical.
old=(kg/'changed-source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c').read_text()
new=(src/'drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c').read_text()
def operations(t):
    t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
    return [re.sub(r'\s+','',x) for x in re.findall(r'\b(?:writel|wmb|udelay|ndelay|readl_poll_timeout_atomic)\s*\(.*?\);',t,re.S)]
assert operations(old)==operations(new),'PHY write/wait/order changed'
assert '.supply = "vcca"' in new and '.num_regulators = ARRAY_SIZE(dsi_phy_12nm_regulators)' in new
host=(src/'drivers/gpu/drm/msm/dsi/dsi_host.c').read_text()
assert 'dsi_link_clk_disable_6g_internal(msm_host, false);' in host
assert 'dsi_link_clk_disable_6g_internal(msm_host, true);' in host
assert 'msm_host->power_on && msm_host->id == 0' in host and 'of_machine_is_compatible("lenovo,tbx505x")' in host
patches=sorted((out/'patches').glob('*.patch'));assert len(patches)==6
# Replay the series into a temporary Git index without touching worktree files.
idx=Path('/home/user/tbx505x/session-2026-09-27/display-clean-replay.index');assert not idx.exists()
env=dict(os.environ,GIT_INDEX_FILE=str(idx))
subprocess.run(['git','-C',str(src),'read-tree',base],env=env,check=True)
for p in patches:subprocess.run(['git','-C',str(src),'apply','--cached',str(p.resolve())],env=env,check=True)
tree=subprocess.check_output(['git','-C',str(src),'write-tree'],env=env).decode().strip()
assert tree==subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD^{tree}']).decode().strip()
result={'base':base,'clean_commit':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip(),'patches':{p.name:sha(p) for p in patches},'changed_paths':changed,'PHY_register_write_wait_order_identical_to_known_good':True,'patch_replay_exact_tree':tree,'static':'PASS'}
(out/'clean-source/STATIC_RECEIPT.json').write_text(json.dumps(result,indent=2))
(out/'patches/SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in patches))
print(json.dumps(result,indent=2))

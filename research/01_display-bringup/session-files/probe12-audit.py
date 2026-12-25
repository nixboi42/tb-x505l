from pathlib import Path
import hashlib, difflib, subprocess, json
base=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/source')
fresh=Path('/home/user/tbx505x/session-2026-09-27/stock-phy-build-12/source')
out=Path('outputs/stock-phy-build-12')
rel='drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c'
old=(base/rel).read_text(); new=(fresh/rel).read_text()
expected=old.replace('[1b 0b 0c 07 50 90 70 0b]', '[1b 0b 0c 07 05 09 07 0b]')
for a,b in [('0x50 | BIT(7), base + HSTX_DATALANE_HS0STATE','0x05 | BIT(7), base + HSTX_DATALANE_HS0STATE'),('0x90 | BIT(6), base + HSTX_DATALANE_TRAILSTATE','0x09 | BIT(6), base + HSTX_DATALANE_TRAILSTATE'),('0x70, base + HSTX_DATALANE_REQSTATE','0x07, base + HSTX_DATALANE_REQSTATE')]:
    assert expected.count(a)==1; expected=expected.replace(a,b)
trace='''\tdev_info(&phy->pdev->dev,
\t\t "TBX505X_TRACE: probe=12 phy%d stage=stock_timing_pre_video hs0=%#x trail=%#x req=%#x expected=0x85/0x49/0x07\\n",
\t\t phy->id, readl(base + HSTX_DATALANE_HS0STATE_TIM_CTRL),
\t\t readl(base + HSTX_DATALANE_TRAILSTATE_TIM_CTRL),
\t\t readl(base + HSTX_DATALANE_REQSTATE_TIM_CTRL));
'''
anchor='\n\treturn 0;\n}\n\nstatic void dsi_12nm_phy_disable'
assert expected.count(anchor)==1
expected=expected.replace(anchor, '\n'+trace+anchor)
assert new==expected, 'unexpected PHY source delta'
# Check every accepted source path and byte, excluding Git administrative data.
def inventory(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts}
a=inventory(base); b=inventory(fresh)
assert set(a)==set(b), 'source path set changed'
changed=[n for n in a if a[n]!=b[n]]
assert changed==[rel], changed
assert subprocess.check_output(['git','-C',str(base),'diff','--binary'])==subprocess.check_output(['git','-C',str(fresh),'diff','--binary']), 'tracked accepted patch changed'
patch=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
(out/'probe12-only.patch').write_text(patch)
(out/'source-audit.json').write_text(json.dumps({'files_compared':len(a),'changed':changed,'old_sha256':a[rel],'new_sha256':b[rel],'behavioral_delta':'THREE STOCK PHY DATA-LANE TIMING VALUES','read_only_trace':'three readl calls, one dev_info before enable returns','result':'PASS'},indent=2))
print('FULL_SOURCE_AUDIT_PASS; ONLY THREE LITERALS PLUS COMMENT AND READ-ONLY TRACE')

from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-07'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-06')
fresh=old.with_name('cleanup-regression-build-07')
phase=sys.argv[1];src=(old if phase=='before' else fresh)/'source'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected=json.loads((a.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
for receipt in ['cleanup-regression-03/SOURCE_AFTER_RECEIPT.json','cleanup-regression-06/SOURCE_AFTER_RECEIPT_V2.json']:
 for n,h in json.loads((a.parent/receipt).read_text())['staged_SHA256'].items():expected[n]['sha256']=h
del expected['drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h']
targets=['drivers/gpu/drm/msm/dsi/dsi_host.c','drivers/gpu/drm/msm/dsi/dsi.h','drivers/gpu/drm/msm/dsi/phy/dsi_phy.c','drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c']
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert set(actual)==set(expected)
links=lambda root:{p.relative_to(root).as_posix():os.readlink(p) for p in root.rglob('*') if p.is_symlink() and '.git' not in p.relative_to(root).parts}
assert links(src)==links(old/'source') and len(links(src))==100
changed=[]
for n,p in actual.items():
 assert p.stat().st_mode&0o777==expected[n]['mode'],n
 if sha(p)!=expected[n]['sha256']:changed.append(n)
if phase=='before':
 assert not changed,changed
 assert sha(old/'objects-subtract06/msm.ko')=='c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071'
 diff=''
 for n in targets:
  before=(src/n).read_text();after=(a/'source-files'/Path(n).name).read_text()
  assert set(after.splitlines())<=set(before.splitlines()),n
  functional='dsi_write|writel|wmb|mb|udelay|mdelay|msleep|usleep_range|complete|wait_for_completion_timeout|pm_runtime_resume_and_get|pm_runtime_put_autosuspend|pm_runtime_put|dev_pm_opp_set_rate|clk_set_rate|clk_prepare_enable|clk_disable_unprepare|msm_dsi_manager_cmd_xfer|dsi_cmd_dma_tx|regulator_bulk_enable|regulator_bulk_disable|readl_poll_timeout_atomic'
  def calls(s):
   s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
   return [re.sub(r'\s+','',m[0]) for m in re.finditer(r'\b(?:'+functional+r')\s*\([^;]*?\);',s,re.S)]
  assert calls(before)==calls(after),n
  diff+=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+n,tofile='b/'+n))
 patch=a/'c2-only.patch'
 with patch.open('x') as f:f.write(diff)
 subprocess.run(['git','apply','--check','--whitespace=error-all',str(patch)],cwd=src,check=True)
 subprocess.run(['git','apply','--stat',str(patch)],cwd=src,check=True)
else:
 assert set(changed)==set(targets),changed
 for n in targets:assert (src/n).read_bytes()==(a/'source-files'/Path(n).name).read_bytes()
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
 assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
receipt={'phase':phase,'result':'PASS','regular_source_files':len(actual),'symlinks_verified':100,'changed':changed,'deleted':[],'staged_SHA256':{n:sha(src/n) for n in targets},'baseline_MSM':'c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071'}
with (a/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt),flush=True)

from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-06'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05')
fresh=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-06')
phase=sys.argv[1];revision='_V2' if len(sys.argv)>2 else '';src=(old if phase=='before' else fresh)/'source'
expected=json.loads((a.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
expected['drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c']['sha256']='083915a335a44b33dabea2354cc07315a00bcb23daac7170ce4fb76e6a38ae38'
for n,h in json.loads((a.parent/'cleanup-regression-03/SOURCE_AFTER_RECEIPT.json').read_text())['staged_SHA256'].items():expected[n]['sha256']=h
expected['drivers/gpu/drm/msm/dsi/dsi_host.c']['sha256']='32c132702eb2a910df0c42e5ba89441956368b16d5d6a562c788dd1083cc6b8a'
deleted='drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h'
expected[deleted]['sha256']='d5eceb8f93038a98533e826f76dfe925666695e1e80d67446889b10e47d6a6f4'
targets=['drivers/gpu/drm/msm/dsi/dsi_host.c','drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c','drivers/gpu/drm/msm/dsi/phy/dsi_phy.h']
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert set(actual)==set(expected)-({deleted} if phase=='after' else set())
links=lambda root:{p.relative_to(root).as_posix():os.readlink(p) for p in root.rglob('*') if p.is_symlink() and '.git' not in p.relative_to(root).parts}
assert links(src)==links(old/'source') and len(links(src))==100
changed=[]
for n,p in actual.items():
 assert p.stat().st_mode&0o777==expected[n]['mode'],n
 if sha(p)!=expected[n]['sha256']:changed.append(n)
if phase=='before':
 assert not changed,changed
 assert sha(old/'objects-subtract05/msm.ko')=='80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81'
 diff=''
 for n in targets+[deleted]:
  before=(src/n).read_text();after='' if n==deleted else (a/'source-files'/Path(n).name).read_text()
  if n!=deleted:
   # C1 removals introduce no new nonblank source lines.
   assert set(after.splitlines())<=set(before.splitlines()),n
   def calls(s,names):
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
    return [re.sub(r'\s+','',m[0]) for m in re.finditer(r'\b(?:'+names+r')\s*\([^;]*?\);',s,re.S)]
   functional='dsi_write|writel|wmb|mb|udelay|mdelay|msleep|usleep_range|complete|wait_for_completion_timeout|pm_runtime_resume_and_get|pm_runtime_put_autosuspend|pm_runtime_put|dev_pm_opp_set_rate|clk_set_rate|clk_prepare_enable|clk_disable_unprepare|msm_dsi_manager_cmd_xfer|dsi_cmd_dma_tx|regulator_[a-z_]+'
   assert calls(before,functional)==calls(after,functional),n
   assert calls(before,'pr_info|dev_info|tbx06_[a-z_]+|msm_dsi_host_tbx06_snapshot')==calls(after,'pr_info|dev_info|tbx06_[a-z_]+|msm_dsi_host_tbx06_snapshot'),n
   assert not re.search(r'tbx04|tbx_dsi_trace|tbx_trace_seq|tbx_irq_ns|tbx_irq_seq|tbx_gcc|tbx_phy|tbx_dma_ptr|tbx_dma_len',after),n
  diff+=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+n,tofile='/dev/null' if n==deleted else 'b/'+n))
 patch=a/('c1-only'+revision+'.patch')
 with patch.open('x') as f:f.write(diff)
 subprocess.run(['git','apply','--check','--whitespace=error-all',str(patch)],cwd=src,check=True)
 subprocess.run(['git','apply','--stat',str(patch)],cwd=src,check=True)
else:
 assert set(changed)==set(targets),changed
 for n in targets:assert (src/n).read_bytes()==(a/'source-files'/Path(n).name).read_bytes()
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
 assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
receipt={'phase':phase,'result':'PASS','regular_source_files':len(actual),'symlinks_verified':100,'changed':changed,'deleted':[deleted] if phase=='after' else [],'staged_SHA256':{n:sha(src/n) for n in targets},'baseline_MSM':'80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81'}
with (a/('SOURCE_'+phase.upper()+'_RECEIPT'+revision+'.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2),flush=True)

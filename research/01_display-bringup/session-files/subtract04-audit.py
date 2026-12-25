from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-04'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-03')
fresh=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-04')
phase=sys.argv[1];src=(old if phase=='before' else fresh)/'source'
expected=json.loads((a.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
expected['drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c']['sha256']='083915a335a44b33dabea2354cc07315a00bcb23daac7170ce4fb76e6a38ae38'
for n,h in json.loads((a.parent/'cleanup-regression-03/SOURCE_AFTER_RECEIPT.json').read_text())['staged_SHA256'].items():expected[n]['sha256']=h
target='drivers/gpu/drm/msm/dsi/dsi_host.c'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert set(actual)==set(expected)
links={p.relative_to(src).as_posix():os.readlink(p) for p in src.rglob('*') if p.is_symlink() and '.git' not in p.relative_to(src).parts}
oldlinks={p.relative_to(old/'source').as_posix():os.readlink(p) for p in (old/'source').rglob('*') if p.is_symlink() and '.git' not in p.relative_to(old/'source').parts}
assert links==oldlinks and len(links)==100
changed=[]
for n,p in actual.items():
 assert p.stat().st_mode&0o777==expected[n]['mode'],n
 if sha(p)!=expected[n]['sha256']:changed.append(n)
if phase=='before':
 assert changed==[],changed
 assert sha(old/'objects-subtract03/msm.ko')=='0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541'
else:
 assert changed==[target],changed
 before=(old/'source'/target).read_text();after=(src/target).read_text()
 assert (src/target).read_bytes()==(a/'source-files/dsi_host.c').read_bytes()
 blocks=json.loads((a/'B1_REMOVED_BLOCKS.json').read_text());assert len(blocks)==9
 reconstructed=before
 for b in blocks:
  assert reconstructed.count(b+'\n')==1
  reconstructed=reconstructed.replace(b+'\n','',1)
 assert reconstructed==after,'Non-B1 delta'
 def calls(s,names):
  s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
  return [re.sub(r'\s+','',m[0]) for m in re.finditer(r'\b(?:'+names+r')\s*\([^;]*?\);',s,re.S)]
 functional='dsi_write|writel|wmb|mb|udelay|mdelay|msleep|usleep_range|complete|wait_for_completion_timeout|pm_runtime_resume_and_get|pm_runtime_put_autosuspend|pm_runtime_put|dev_pm_opp_set_rate|clk_set_rate|clk_prepare_enable|clk_disable_unprepare|msm_dsi_manager_cmd_xfer|dsi_cmd_dma_tx'
 assert calls(before,functional)==calls(after,functional),'Functional operation sequence'
 assert calls(before,'tbx04_[a-zA-Z_]+')==calls(after,'tbx04_[a-zA-Z_]+'),'B2 operation sequence'
 assert before.count('ktime_get_ns()')-after.count('ktime_get_ns()')==8
 assert before.count('dsi_read(')-after.count('dsi_read(')==12
 assert before.count('pr_info(')-after.count('pr_info(')==9
 diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+target,tofile='b/'+target))
 with (a/'b1-only.patch').open('x') as f:f.write(diff)
 subprocess.run(['git','apply','--check',str(a/'b1-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','apply','--stat',str(a/'b1-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
 assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
receipt={'phase':phase,'result':'PASS','regular_source_files':len(actual),'symlinks_verified':len(links),'changed_from_working_subtract03':changed,'baseline_MSM':'0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541','host_SHA256':sha(src/target),'B2_provider_header_SHA256':sha(src/'drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h')}
with (a/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2),flush=True)

from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib
area=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-03'
prior=area.parent/'cleanup-regression-02'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-02')
fresh=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-03')
phase=sys.argv[1];src=(old if phase=='before' else fresh)/'source'
expected=json.loads((area.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
target='drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c'
expected[target]['sha256']='083915a335a44b33dabea2354cc07315a00bcb23daac7170ce4fb76e6a38ae38'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert set(actual)==set(expected)
oldlinks={p.relative_to(old/'source').as_posix():os.readlink(p) for p in (old/'source').rglob('*') if p.is_symlink() and '.git' not in p.relative_to(old/'source').parts}
links={p.relative_to(src).as_posix():os.readlink(p) for p in src.rglob('*') if p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert links==oldlinks and len(links)==100
changed=[]
for n,p in actual.items():
 assert p.stat().st_mode&0o777==expected[n]['mode'],n
 if sha(p)!=expected[n]['sha256']:changed.append(n)
staged={'drivers/gpu/drm/msm/'+p.relative_to(area/'source-files').as_posix():p for p in (area/'source-files').rglob('*') if p.is_file()}
# Local host filename maps to its original subdirectory.
staged['drivers/gpu/drm/msm/dsi/dsi_host.c']=staged.pop('drivers/gpu/drm/msm/dsi_host.c')
assert len(staged)==9
if phase=='before':
 assert changed==[],changed
 assert sha(old/'objects-subtract02/msm.ko')=='283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268'
else:
 assert set(changed)==set(staged),(changed,list(staged))
 diff=''
 for n,p in staged.items():
  assert (src/n).read_bytes()==p.read_bytes(),n
  before=(old/'source'/n).read_text();after=(src/n).read_text()
  diff+=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+n,tofile='b/'+n))
 with (area/'set-a-only.patch').open('x') as f:f.write(diff)
 subprocess.run(['git','apply','--check',str(area/'set-a-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','apply','--stat',str(area/'set-a-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
 # The entire PHY and synchronous DSI provider header remain byte-identical.
 for n in [target,'drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h','drivers/gpu/drm/msm/dsi/phy/dsi_phy.c','drivers/gpu/drm/msm/dsi/phy/dsi_phy.h']:
  assert (src/n).read_bytes()==(old/'source'/n).read_bytes(),n
 for n in changed:
  assert 'msm_tbx07_video_stop' not in (src/n).read_text()
 for n in changed:
  if n.endswith('dsi_host.c'):continue
  assert 'TBX505X_TRACE:' not in (src/n).read_text() and 'tbx06_' not in (src/n).read_text(),n
 assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
receipt={'phase':phase,'result':'PASS','regular_source_files':len(actual),'symlinks_verified':len(links),'changed_from_working_subtract02':sorted(changed),'staged_SHA256':{n:sha(p) for n,p in staged.items()},'baseline_MSM':'283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268','baseline_PHY_SHA256':expected[target]['sha256']}
with (area/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2),flush=True)

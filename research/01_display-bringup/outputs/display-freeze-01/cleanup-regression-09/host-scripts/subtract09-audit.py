from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-09'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07')
fresh=old.with_name('cleanup-regression-build-09');phase=sys.argv[1];src=(old if phase=='before' else fresh)/'source'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected=json.loads((a.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
for receipt in ['cleanup-regression-03/SOURCE_AFTER_RECEIPT.json','cleanup-regression-06/SOURCE_AFTER_RECEIPT_V2.json','cleanup-regression-07/SOURCE_AFTER_RECEIPT.json']:
 for n,h in json.loads((a.parent/receipt).read_text())['staged_SHA256'].items():expected[n]['sha256']=h
del expected['drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h']
n='drivers/gpu/drm/msm/dsi/dsi_host.c'
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert set(actual)==set(expected)
changed=[]
for name,p in actual.items():
 assert p.stat().st_mode&0o777==expected[name]['mode'],name
 if sha(p)!=expected[name]['sha256']:changed.append(name)
before=(old/'source'/n).read_text();after=(a/'source-files/dsi_host.c').read_text()
assert before.count('\t\tmsm_host->tbx07_clear_ops++;\n')==2
assert after==before.replace('\t\tmsm_host->tbx07_clear_ops++;\n','')
assert '\tu32 tbx07_clear_ops;' in after
if phase=='before':
 assert not changed,changed
 assert sha(old/'objects-subtract07/msm.ko')=='7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73'
 patch=a/'counter-only.patch'
 with patch.open('x') as f:f.write(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+n,tofile='b/'+n)))
 subprocess.run(['git','apply','--check','--whitespace=error-all',str(patch)],cwd=src,check=True)
else:
 assert changed==[n],changed
 assert (src/n).read_text()==after
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
receipt={'result':'PASS','phase':phase,'regular_source_files':len(actual),'changed':changed,'staged_SHA256':{n:sha(src/n)},'exact_delta':'two increments removed; struct declaration identical'}
with (a/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt),flush=True)

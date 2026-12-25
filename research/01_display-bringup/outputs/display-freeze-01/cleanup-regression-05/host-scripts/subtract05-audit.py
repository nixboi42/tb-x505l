from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-05'
old=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-04')
fresh=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05')
phase=sys.argv[1];src=(old if phase=='before' else fresh)/'source'
expected=json.loads((a.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
expected['drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c']['sha256']='083915a335a44b33dabea2354cc07315a00bcb23daac7170ce4fb76e6a38ae38'
for n,h in json.loads((a.parent/'cleanup-regression-03/SOURCE_AFTER_RECEIPT.json').read_text())['staged_SHA256'].items():expected[n]['sha256']=h
host='drivers/gpu/drm/msm/dsi/dsi_host.c'
expected[host]['sha256']='32c132702eb2a910df0c42e5ba89441956368b16d5d6a562c788dd1083cc6b8a'
target='drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h'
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
 assert sha(old/'objects-subtract04/msm.ko')=='168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd'
else:
 assert changed==[target],changed
 before=(old/'source'/target).read_text();after=(src/target).read_text()
 assert (src/target).read_bytes()==(a/'source-files/tbx_probe04_trace.h').read_bytes()
 # Independently reconstruct the exact allowed deletion, including two declaration/brace-only adjustments.
 rebuilt=before
 def cut(start,end):
  global rebuilt
  aa=rebuilt.index(start);bb=rebuilt.index(end,aa);rebuilt=rebuilt[:aa]+rebuilt[bb:]
 for text in ['#include <linux/kprobes.h>\n','#define TBX_CORE_NEW_RATE 104\n','#define TBX_RCG_HW 24\n']:
  assert rebuilt.count(text)==1;rebuilt=rebuilt.replace(text,'',1)
 cut('struct tbx04_call {','static u64 tbx04_word')
 cut('enum tbx04_kind {','static void tbx04_cleanup')
 rebuilt=rebuilt.replace('\tint i;\n\tWRITE_ONCE(tbx04_owner,NULL);','\tWRITE_ONCE(tbx04_owner,NULL);')
 cut('\tfor (i=0;i<ARRAY_SIZE(tbx04_probes);i++)\n\t\tif (tbx04_probes[i].live)','\tif (h->tbx_gcc) {')
 cut('/* Called only before/after the transfer, outside all provider locks. */','static void tbx04_flush')
 cut('\t\tif (e->kind == 2) {','\t\t} else {');rebuilt=rebuilt.replace('\t\t} else {','\t\t{',1)
 cut('\tfor (i=0; i<ARRAY_SIZE(tbx04_probes); i++)\n\t\tpr_info("TBX505X_TRACE: stage=hook_missed','}\n\nstatic void tbx04_begin')
 for text in ['\ttbx04_arm(true);\n','\ttbx04_arm(false);\n']:
  assert rebuilt.count(text)==1;rebuilt=rebuilt.replace(text,'',1)
 rebuilt=rebuilt.replace('\tint i, ret, ok=0;\n\tresource_size_t size;\n','\tint ret;\n',1)
 cut('\t/* Compile-time confirmation of LIVE BTF public callback layouts. */','\tif (h->id != 0 || tbx04_host) return;')
 rebuilt=rebuilt[:rebuilt.index('\tfor (i=0;i<ARRAY_SIZE(tbx04_probes);i++) {')]+'}\n'
 assert rebuilt==after,'Unrelated delta'
 # Compare every unmodified snapshot/support function body independently.
 def body(text,name):
  start=text.index(name+'(');brace=text.index('{',start);depth=1;i=brace+1
  while depth:
   depth+=(text[i]=='{')-(text[i]=='}');i+=1
  return text[start:i]
 for name in ['tbx04_word','tbx04_on','tbx04_reserve','tbx04_core','tbx04_rcg','tbx04_snapshot','tbx04_irq','msm_dsi_tbx04_pll_trace','tbx04_dma']:
  assert body(before,name)==body(after,name),name
 for name,line in [('tbx04_begin','\ttbx04_arm(true);\n'),('tbx04_end','\ttbx04_arm(false);\n')]:
  assert body(before,name).replace(line,'')==body(after,name),name
 assert before[before.index('struct tbx04_event {'):before.index('struct tbx04_call {')]==after[after.index('struct tbx04_event {'):after.index('static u64 tbx04_word')]
 assert not re.search(r'kprobe|tbx04_entry|tbx04_return|tbx04_probes|tbx04_update|stage=provider ',after)
 diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='a/'+target,tofile='b/'+target))
 with (a/'provider-probes-only.patch').open('x') as f:f.write(diff)
 subprocess.run(['git','apply','--check','--whitespace=error-all',str(a/'provider-probes-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','apply','--stat',str(a/'provider-probes-only.patch')],cwd=old/'source',check=True)
 subprocess.run(['git','diff','--check'],cwd=src,check=True)
 assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
receipt={'phase':phase,'result':'PASS','regular_source_files':len(actual),'symlinks_verified':len(links),'changed_from_working_subtract04':changed,'baseline_MSM':'168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd','host_SHA256':sha(src/host),'snapshot_header_SHA256':sha(src/target)}
with (a/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2),flush=True)

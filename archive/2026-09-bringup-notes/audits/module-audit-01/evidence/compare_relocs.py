from pathlib import Path
import subprocess,re
base=Path('/work/tbx505x/artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/final-clang22-nobtf');out=Path('/work/builds/tbx505x/module-audit-01/compare')
for name in ['msm','panel-inx-ili9881c-800p','ubwc_config']:
 def d(p):
  text=subprocess.check_output(['readelf','-Wr',str(p)],text=True); groups={};current=None
  for l in text.splitlines():
   m=re.match(r"Relocation section '([^']+)'",l)
   if m:current=m.group(1);groups[current]=[]
   elif current and re.match(r'^[0-9a-fA-F]{16}\s+',l):groups[current].append(l)
  return groups
 a=d(base/(name+'.ko'));b=d(out/(name+'.nobtf.ko'))
 stable=[s for s in a if '.debug' not in s and '.BTF' not in s]
 diff=[s for s in stable if a[s]!=b.get(s)]
 print(name,'nondebug reloc sections',len(stable),'equal',len(stable)-len(diff),'different',diff[:20],'counts',sum(len(a[s]) for s in stable),sum(len(b.get(s,[])) for s in stable))

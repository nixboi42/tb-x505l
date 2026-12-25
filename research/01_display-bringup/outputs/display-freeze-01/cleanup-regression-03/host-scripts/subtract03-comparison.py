from pathlib import Path
import hashlib,difflib,json
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-03'
ref=a.parent/'cleanup-regression-01/exact-source'
diff='';paths=[]
for p in sorted((ref/'probe12').rglob('*')):
 if not p.is_file():continue
 n=p.relative_to(ref/'probe12').as_posix()
 working=a.parent/'cleanup-regression-02/source-files/dsi_phy_12nm.c' if n.endswith('/dsi_phy_12nm.c') else p
 clean=ref/'clean'/n
 before=working.read_text(encoding='utf-8');after=clean.read_text(encoding='utf-8') if clean.is_file() else ''
 if before!=after:
  paths.append(n)
  diff+=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='working-subtract02/'+n,tofile='failed-clean/'+n))
with (a/'WORKING_SUBTRACT02_VS_CLEAN.patch').open('x',encoding='utf-8') as f:f.write(diff)
print('Working subtraction versus failed clean differing paths='+str(len(paths)))
print('\n'.join(paths))

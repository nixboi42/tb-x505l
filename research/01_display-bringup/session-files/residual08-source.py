from pathlib import Path
import subprocess,hashlib,difflib,json
out=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08';out.mkdir(exist_ok=True)
w=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07/source')
c=Path('/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src')
tracked=subprocess.check_output(['git','ls-files','-z'],cwd=c).decode().split('\0');tracked=set(filter(None,tracked))
working={p.relative_to(w).as_posix() for p in w.rglob('*') if (p.is_file() or p.is_symlink()) and '.git' not in p.relative_to(w).parts}
rows=[];patch=''
for n in sorted(tracked|working):
 p=w/n;q=c/n
 if p.is_symlink() or q.is_symlink():
  assert p.is_symlink() and q.is_symlink() and p.readlink()==q.readlink(),n
  continue
 a=p.read_bytes() if p.exists() else b'';b=q.read_bytes() if q.exists() else b''
 if a==b:continue
 row={'file':n,'working_bytes':len(a),'clean_bytes':len(b),'working_SHA256':hashlib.sha256(a).hexdigest(),'clean_SHA256':hashlib.sha256(b).hexdigest()}
 rows.append(row)
 try:
  patch+=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile='working/'+n,tofile='clean/'+n))
 except UnicodeError:patch+='Binary difference: '+n+'\n'
with (out/'COMPLETE_WORKING_TO_CLEAN.diff').open('x') as f:f.write(patch)
with (out/'SOURCE_DIFF_INDEX.json').open('x') as f:json.dump({'paths_compared':len(tracked|working),'clean_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=c).decode().strip(),'differences':rows},f,indent=2)
print(json.dumps(rows,indent=2))

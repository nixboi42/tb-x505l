"""Read exact frozen archive; preserve its object database and compare full trees."""
from pathlib import Path
import hashlib,json,tarfile,subprocess,os,difflib
root=Path.cwd(); out=root/'outputs/display-freeze-01/cleanup-regression-01'
kg=root/'outputs/display-freeze-01/known-good'; clean=root/'outputs/display-freeze-01/clean-source'
archive=kg/'PROBE12_FULL_SOURCE.tar.gz'
with archive.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()=='a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2'
db=out/'frozen-object-db'; db.mkdir(exist_ok=False)
raw=out/'exact-source';raw.mkdir(exist_ok=False)
status=(kg/'SOURCE_STATUS.txt').read_text().splitlines();changed={r[3:] for r in status}
index={};contents={}
with tarfile.open(archive,'r|gz') as t:
    for m in t:
        if not m.isfile():continue
        assert m.name.startswith('source/'),m.name
        name=m.name[len('source/'):]
        assert '..' not in Path(name).parts
        with t.extractfile(m) as f: data=f.read()
        if name.startswith('.git/'):
            # Object DB is an analysis copy, never the original working tree.
            dest=db/name[len('.git/'):];dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:f.write(data)
        else:
            index[name]={'sha256':hashlib.sha256(data).hexdigest(), 'blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),'bytes':len(data),'mode':m.mode}
            if name in changed:
                contents[name]=data
                dest=raw/'probe12'/name;dest.parent.mkdir(parents=True,exist_ok=True)
                with dest.open('xb') as f:f.write(data)
git='C:/Users/user/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
def g(*args,input=None):return subprocess.check_output([git,'--git-dir='+str(db),*args],input=input)
base='57ea9b913b941efb86215f9997e13c8ad7172986'
tree={}
for row in g('ls-tree','-r','-z',base).split(b'\0'):
    if not row:continue
    meta,path=row.split(b'\t',1);mode,kind,blob=meta.decode().split()
    tree[path.decode()]={'mode':mode,'kind':kind,'blob':blob}
tracked_changes={p for p in tree if p in index and tree[p]['kind']=='blob' and tree[p]['blob']!=index[p]['blob']}
untracked={p for p in index if p not in tree}
expected_tracked={r[3:] for r in status if r.startswith(' M ')}
expected_untracked={r[3:] for r in status if r.startswith('?? ')}
assert tracked_changes==expected_tracked,(tracked_changes,expected_tracked)
assert untracked==expected_untracked,(untracked,expected_untracked)
receipt=json.loads((clean/'STATIC_RECEIPT.json').read_text());clean_paths=set(receipt['changed_paths'])
assert clean_paths<=changed
for p in sorted(changed):
    if p in clean_paths:
        b=(clean/p).read_bytes()
    elif p in tree:
        b=g('show',base+':'+p)
    else:b=None
    if b is not None:
        dest=raw/'clean'/p;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as f:f.write(b)
    old=contents[p].decode();new=b.decode() if b is not None else ''
    diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='probe12/'+p,tofile='clean/'+p))
    dest=raw/'diffs'/(p+'.diff');dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('x',encoding='utf-8',newline='') as f:f.write(diff)
result={'archive_sha256':'a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2','base':base,'source_regular_files':len(index),'tracked_changed':sorted(tracked_changes),'untracked':sorted(untracked),'clean_changed':sorted(clean_paths),'full_frozen_tree_vs_git_base_verified':True,'clean_comparison_basis':'Exact preserved nine clean source files plus base-exact paths established by prior static receipt; live WSL worktree unavailable. No six-patch replay or build performed.','config_equal':(kg/'CONFIG').read_bytes()==(root/'outputs/display-freeze-01/build/CONFIG').read_bytes()}
with (out/'FULL_SOURCE_INVENTORY.json').open('x') as f:json.dump(result,f,indent=2)
with (out/'FULL_FROZEN_SOURCE_HASH_INDEX.json').open('x') as f:json.dump(index,f)
print(json.dumps(result,indent=2))

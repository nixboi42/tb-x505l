"""Full source/config gate against frozen Probe-12, before and after subtraction."""
from pathlib import Path
import hashlib,json,os,sys,subprocess,difflib,re,tarfile
area=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-02'
kg=area.parent/'known-good';baseline=Path('/home/user/tbx505x/session-2026-09-27/stock-phy-build-12/source')
fresh=Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-02')
target='drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c'
phase=sys.argv[1];src=baseline if phase=='before' else fresh/'source'
expected=json.loads((area.parent/'cleanup-regression-01/FULL_FROZEN_SOURCE_HASH_INDEX.json').read_text())
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
actual={p.relative_to(src).as_posix():p for p in src.rglob('*') if p.is_file() and not p.is_symlink() and '.git' not in p.relative_to(src).parts}
with tarfile.open(kg/'PROBE12_FULL_SOURCE.tar.gz','r|gz') as t:
    expected_links={m.name.removeprefix('source/'):m.linkname for m in t if m.issym() and not m.name.startswith('source/.git/')}
actual_links={p.relative_to(src).as_posix():os.readlink(p) for p in src.rglob('*') if p.is_symlink() and '.git' not in p.relative_to(src).parts}
assert actual_links==expected_links, 'Frozen symlink set/targets differ'
assert set(actual)==set(expected),{'extra':sorted(set(actual)-set(expected)),'missing':sorted(set(expected)-set(actual))}
changed=[]
for name,p in actual.items():
    assert (p.stat().st_mode & 0o777)==expected[name]['mode'], 'File mode '+name
    if sha(p)!=expected[name]['sha256']:changed.append(name)
if phase=='before':assert changed==[],changed
else:
    assert changed==[target],changed
    old=(kg/'changed-source'/target).read_text();new=(src/target).read_text()
    assert new==(area/'source-files/dsi_phy_12nm.c').read_text()
    assert old.count('stage=analog_on')==1 and old.count('stage=stock_timing_pre_video')==1
    assert 'stage=analog_on' not in new and 'stage=stock_timing_pre_video' not in new
    # Exactly the two audited statements are gone, with adjacent blank retained.
    start=old.index('\tdev_info(&phy->pdev->dev,\n\t\t "TBX505X_TRACE: phy%d stage=analog_on')
    end=old.index('\n\n\treturn 0;',start)
    assert old[:start]+old[end+1:]==new
    def operations(t):
        t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
        return [re.sub(r'\s+','',x) for x in re.findall(r'\b(?:writel|wmb|udelay|ndelay|readl_poll_timeout_atomic)\s*\(.*?\);',t,re.S)]
    assert operations(old)==operations(new)
    diff=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+target,tofile='b/'+target))
    with (area/'post-phy-only.patch').open('x') as f:f.write(diff)
    subprocess.run(['git','apply','--check',str(area/'post-phy-only.patch')],cwd=baseline,check=True)
    subprocess.run(['git','apply','--stat',str(area/'post-phy-only.patch')],cwd=baseline,check=True)
    subprocess.run(['git','diff','--check'],cwd=src,check=True)
    assert sha(fresh/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
result={'phase':phase,'source':str(src),'regular_source_files':len(actual),'symlinks_verified':len(actual_links),'changed_from_frozen_probe12':changed,'target_sha256':sha(src/target),'baseline_source_archive_sha256':'a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2','result':'PASS'}
with (area/('SOURCE_'+phase.upper()+'_RECEIPT.json')).open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2),flush=True)

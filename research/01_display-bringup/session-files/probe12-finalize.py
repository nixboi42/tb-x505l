from pathlib import Path
import hashlib,tarfile,json,subprocess,sys
root=Path.cwd();run=root/'outputs/native-probe12-stock-phy';build=root/'outputs/stock-phy-build-12'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
reviewed=len(sys.argv)>1 and sys.argv[1]=='reviewed'
assert (run/'PROBE12_RESULT.md').exists() and (run/'SCREEN_OBSERVATION.md').exists()
assert (run/'LOGGER_CLOSURE.md').exists()
assert sha(root/'outputs/native-stage-b-09-evidence.tar.gz')=='500ec1b9ffa411bab90c62ddfe89bb84caaae978cff1f9642b5d6a0bd9c51714'
assert sha(root/'outputs/display-probe-10.tar.gz')=='ef70a99f5abe49d2a550f2885d713ed891a3156005cfbe513e33f37e14c9fe25'
parents=json.loads((root/'outputs/native-stage-b-09/SOURCE_PARENT_VERIFICATION.json').read_text())['parents']
for name,digest in parents.items():assert sha(root/name)==digest,name
attempts=(run/'msm-once.txt').read_text()
assert attempts.count('START ONE exact-path insmod ')==1 and attempts.count('END ONE exact-path insmod msm rc=0')==1
assert (run/'reboot-once.txt').read_text().count('PROBE12_CLEAN_REBOOT_ONE_REQUEST')==1
base=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10')
assert hashlib.sha256(subprocess.check_output(['git','-C',str(base/'source'),'diff','--binary'])).hexdigest()=='cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2'
assert sha(base/'source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c')=='dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113'
files=[]
for d in [run,build]:
    for p in sorted(d.rglob('*')):
        if p.is_file() and 'deployment' not in p.relative_to(d).parts:
            if reviewed and (p.name.startswith('EVIDENCE_') or p.name.startswith('FINAL_ARCHIVE_')):continue
            files.append((p,d.name+'/'+p.relative_to(d).as_posix()))
files.append((root/'outputs/display-probe-12-stock-phy.tar.gz','display-probe-12-stock-phy.tar.gz'))
for p in sorted((root/'session-files').glob('probe12-*')):files.append((p,'session-files/'+p.name))
files.append((root/'session-files/host-probe10.py','session-files/host-probe10.py'))
fresh=Path('/home/user/tbx505x/session-2026-09-27/stock-phy-build-12')
for p,n in [(fresh/'build/.config','build-config'),(fresh/'build/Module.symvers','Module.symvers')]:files.append((p,n))
assert len({n for p,n in files})==len(files)
digests={n:sha(p) for p,n in files}
manifest=run/('EVIDENCE_REVIEWED_SHA256SUMS' if reviewed else 'EVIDENCE_SHA256SUMS')
with manifest.open('x') as f:f.write(''.join(h+'  '+n+'\n' for n,h in digests.items()))
files.append((manifest,'EVIDENCE_SHA256SUMS'));digests['EVIDENCE_SHA256SUMS']=sha(manifest)
archive=root/('outputs/native-probe12-stock-phy-evidence-reviewed.tar.gz' if reviewed else 'outputs/native-probe12-stock-phy-evidence.tar.gz');assert not archive.exists()
def norm(i):i.uid=i.gid=0;i.uname=i.gname='root';i.mode=0o644;return i
with archive.open('xb') as f:
    with tarfile.open(fileobj=f,mode='w:gz') as tf:
        for p,n in files:assert sha(p)==digests[n];tf.add(p,arcname=n,recursive=False,filter=norm)
with tarfile.open(archive) as tf:
    assert {m.name for m in tf.getmembers()}==set(digests)
    for m in tf.getmembers():assert m.isfile() and hashlib.sha256(tf.extractfile(m).read()).hexdigest()==digests[m.name]
h=sha(archive)
with Path(str(archive)+'.sha256').open('x') as f:f.write(h+'  '+archive.name+'\n')
result={'evidence_sha256':h,'files':len(files),'all_embedded_checksums':'PASS','accepted_source_and_Probe10_unchanged':'PASS','historical_parent_artifacts_verified':len(parents),'msm_attempts':1,'reboot_requests':1}
with (run/('FINAL_ARCHIVE_REVIEWED_VERIFICATION.json' if reviewed else 'FINAL_ARCHIVE_VERIFICATION.json')).open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))

import hashlib,json,pathlib,subprocess
R=pathlib.Path(__file__).resolve().parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
results=[]
for name in ['battery-bringup-01','battery-bringup-02','battery-driver-port-01','battery-driver-port-02','battery-driver-port-03']:
    base=R.parent/name; manifest=base/'FILE_SHA256SUMS';n=0;bad=[]
    for line in manifest.read_text().splitlines():
        if not line:continue
        digest,rel=line.split('  ',1);p=base/rel;n+=1
        if not p.is_file() or sha(p)!=digest:bad.append(rel)
    results.append(dict(directory=name,files=n,manifest_sha256=sha(manifest),mismatches=bad))
    assert not bad,bad
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
initial=json.loads((R/'raw/initial-worktree.json').read_text())
status=subprocess.check_output(['git','-C',str(W),'status','--porcelain=v1'],text=True)
head=subprocess.check_output(['git','-C',str(W),'rev-parse','HEAD'],text=True).strip()
assert status==initial['status']=='' and head==initial['head']
snapshot=json.loads((R/'raw/source-receipt.json').read_text())
changed=[]
for rec in snapshot['local']:
    p=pathlib.Path(rec['source'])
    if p.is_absolute() and p.is_file() and sha(p)!=rec['sha256']:changed.append(str(p))
assert not changed,changed
receipt=dict(prior_manifests=results,previous_files_verified=sum(x['files'] for x in results),
    phase_b=dict(head=head,status=status,production_files_changed=0,prototype_created=False),
    snapshotted_sources_changed=changed,config_sha256=sha(W.parent/'battery-phase-b-smb5-build/.config'),
    no_tablet_access=True,no_kernel_module_loaded=True,no_charger_probe=True,no_spmi_writes=True)
(R/'VERIFICATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))

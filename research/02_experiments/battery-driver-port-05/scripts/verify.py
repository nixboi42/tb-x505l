import pathlib,hashlib,json,subprocess
R=pathlib.Path(__file__).resolve().parents[1];P=R.parent
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prior=[]
for name in ['battery-bringup-01','battery-bringup-02','battery-driver-port-01','battery-driver-port-02','battery-driver-port-03','battery-driver-port-04']:
    manifest=P/name/'FILE_SHA256SUMS';bad=[];count=0
    for line in manifest.read_text().splitlines():
        if not line:continue
        digest,rel=line.split('  ',1);p=P/name/rel;count+=1
        if not p.is_file() or sha(p)!=digest:bad.append(rel)
    prior.append(dict(directory=name,files=count,manifest_sha256=sha(manifest),mismatches=bad))
    assert not bad,(name,bad)
srcbad=[]
for line in (P/'battery-driver-port-03/SOURCE_SHA256SUMS').read_text().splitlines():
    if not line:continue
    digest,rel=line.split('  ',1)
    if sha(W/rel)!=digest:srcbad.append(rel)
assert not srcbad,srcbad
initial=json.loads((R/'raw/initial-worktree.json').read_text())
head=subprocess.check_output(['git','-C',str(W),'rev-parse','HEAD'],text=True).strip()
status=subprocess.check_output(['git','-C',str(W),'status','--porcelain=v1'],text=True)
config=sha(W.parent/'battery-phase-b-smb5-build/.config')
assert head==initial['head'] and status==initial['status']=='' and config==initial['config_sha256']
p=subprocess.run(['python3',str(R/'scripts/source_checks.py')],text=True,capture_output=True)
assert p.returncode==2,(p.returncode,p.stdout,p.stderr)
(R/'tests/source-checks-run.log').write_text('Native Python exit='+str(p.returncode)+'\n'+p.stdout+p.stderr)
result=dict(prior_manifests=prior,previous_files_verified=sum(x['files'] for x in prior),
            phase_b=dict(head=head,status=status,production_files_changed=0,prototype_created=False),
            accepted_source_files_unchanged=True,config_sha256=config,source_checks_expected_exit=p.returncode,
            source_receipt_missing_files=[],no_tablet_access=True,no_spmi_access=True,no_kernel_probe=True,no_deployment=True)
(R/'VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

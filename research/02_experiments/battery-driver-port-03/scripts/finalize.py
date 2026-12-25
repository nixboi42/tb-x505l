import hashlib, json, pathlib, subprocess
R=pathlib.Path(__file__).resolve().parents[1]
A=R.parent/'battery-driver-port-02'
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
WA=W.parent/'battery-phase-a-src'
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def git(p,*a):return subprocess.check_output(['git','-C',str(p),*a])
record=json.loads((R/'raw/worktree-identity.json').read_text())
assert git(W,'status','--porcelain=v1')==b''
assert git(WA,'status','--porcelain=v1').decode()==record['phase_a_status']
assert hashlib.sha256(git(WA,'diff','--binary','HEAD')).hexdigest()==record['phase_a_diff_sha256']
for l in (A/'SOURCE_SHA256SUMS').read_text().splitlines():
    digest,rel=l.split('  ',1)
    assert sha(WA/rel)==digest and sha(W/rel)==digest and sha(R/'source'/rel)==digest
assert git(W,'diff','--name-only',record['phase_a_baseline_commit'])==b''
assert (W.parent/'battery-phase-b-smb5-build/.config').read_bytes()==(R/'build/phase-a-baseline.config').read_bytes()
frozen={x['path']:x['sha256'] for x in json.loads((A/'raw/donor-classification.json').read_text())['files']}
for l in (R/'DONOR_SHA256SUMS').read_text().splitlines():
    digest,rel=l.split('  ',1)
    assert digest==frozen['drivers/power/supply/qcom/'+rel]
    assert sha(R/'staging'/rel)==digest
for p in (R/'tests/smb5-logic/compile.log',R/'tests/compile.log'):
    assert 'warning:' not in p.read_text() and 'error:' not in p.read_text()
assert 'PASS 20759 assertions' in (R/'tests/smb5-logic/run.log').read_text()
assert 'PASS: 21306 assertions' in (R/'tests/run.log').read_text()
expected='00-SUMMARY WORKTREE SMB5_DEPENDENCY_CLOSURE SMB5_POWER_SUPPLY_COMPAT CHARGER_MASTER PMI632_RESOURCE_MAP SAFETY_PARAMETER_AUDIT USB_APSD POGO THERMAL_JEITA SMB5_API_ADAPTATIONS KCONFIG_KBUILD SYMBOL_CLOSURE COMPILE_LOG TESTS PATCH_SERIES FIRST_DEPLOYMENT_DESIGN NEXT_ACTION'.split()
assert all((R/(n+'.md')).is_file() for n in expected)
prior=[]
for phase in ('battery-bringup-01','battery-bringup-02','battery-driver-port-01','battery-driver-port-02'):
    root=R.parent/phase; count=0; failures=[]
    for l in (root/'FILE_SHA256SUMS').read_text().splitlines():
        digest,rel=l.split('  ',1);p=root/rel;count+=1
        if not p.is_file() or sha(p)!=digest:failures.append(rel)
    prior.append(dict(phase=phase,files=count,changed_or_missing=failures,passed=not failures))
    print(phase,count,'PASS' if not failures else failures,flush=True)
assert all(x['passed'] for x in prior)
(R/'raw/prior-phase-integrity.json').write_text(json.dumps(prior,indent=2)+'\n')
# Recheck permanent kernel's content/status against Phase-A final identity.
old=json.loads((A/'raw/base-identity.json').read_text())
S=pathlib.Path('/home/user/tbx505x/src/msm89x7-linux')
assert git(S,'status','--porcelain=v1').decode()==old['permanent_initial_status']
assert hashlib.sha256(git(S,'diff','--binary','HEAD')).hexdigest()==old['permanent_diff_sha256']
assert all(sha(S/n)==h for n,h in old['untracked_sha256'].items())
(R/'raw/worktree-final-status.txt').write_bytes(git(W,'status','--porcelain=v1'))
checks=dict(phase_a_checkout_and_index_unchanged=True,permanent_kernel_unchanged=True,
            phase_b_clean=True,phase_b_production_diff_empty=True,config_identical=True,
            staged_donor_bytes_verified=True,prior_manifest_files=sum(x['files'] for x in prior),
            requested_reports=len(expected),passed=True)
(R/'raw/final-integrity.json').write_text(json.dumps(checks,indent=2)+'\n')
report='''# Evidence bundle contents

18 requested reports;12 Phase-A source files;12 unchanged donor diagnostic C/header inputs; separate preserved Phase-A patch; source/donor SHA manifests; exact accepted config and tool versions; Phase-A rebuilt common module (not SMB5), full common imports/exports/ELF metadata; failed native donor and thermal compiler diagnostics; sanitizer host harnesses, extraction receipts and results; worktree/stock-resource/property/candidate/integrity receipts and reproducible scripts.

No Phase-B patch, SMB5 module, enabled DT fragment or deployment artifact exists. source/ is the Phase-A baseline. staging/ is unchanged donor input. tests/ contains host-only fixtures/excerpts, with one explicitly documented APSD induction-variable adaptation. Full SMB5 closure remains unverified.

FILE_SHA256SUMS hashes every output file except itself; EVIDENCE_SHA256.txt hashes that manifest. Prior-phase manifests were verified unchanged. See VERIFICATION.json and raw/final-integrity.json for scope and measured results.
'''
(R/'BUNDLE_CONTENTS.md').write_text(report)
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in ('FILE_SHA256SUMS','EVIDENCE_SHA256.txt'))
(R/'FILE_SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(R).as_posix()}\n' for p in files))
(R/'EVIDENCE_SHA256.txt').write_text(sha(R/'FILE_SHA256SUMS')+'  FILE_SHA256SUMS\n')
print(json.dumps(checks,indent=2))

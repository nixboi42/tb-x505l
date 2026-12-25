import hashlib,json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
required=['00-SUMMARY.md','DONOR_THERMAL_EVENT_CONTRACT.md','STOCK_THERMAL_EVENT_EVIDENCE.md',
    'TARGET_NOTIFICATION_APIS.md','THERMAL_EVENT_MAPPING.md','USB_3A_FALLBACK_AUDIT.md',
    'HARDWARE_REACHABILITY.md','CURRENT_CEILING_DESIGN.md','FAILURE_BEHAVIOR.md',
    'PROFILE_THERMAL_SEPARATION.md','COMPATIBILITY_DESIGN.md','TESTS.md','RESUME_GATE.md','NEXT_ACTION.md']
for name in required:assert (R/name).is_file() and (R/name).stat().st_size>0
results=json.loads((R/'tests/results.json').read_text())
assert results['compile_exit']==results['run_exit']==results['warnings']==0
static=json.loads((R/'tests/static-source-checks.json').read_text());assert static['passed']==28
verified=json.loads((R/'VERIFICATION.json').read_text())
assert verified['previous_files_verified']==6075 and verified['phase_b']['status']==''
assert not verified['phase_b']['prototype_created']
members=[p for p in sorted(R.rglob('*')) if p.is_file() and p.name not in ['FILE_SHA256SUMS','EVIDENCE_SHA256.txt']]
(R/'FILE_SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in members))
digest=sha(R/'FILE_SHA256SUMS')
(R/'EVIDENCE_SHA256.txt').write_text('FILE_SHA256SUMS SHA256 '+digest+'\n'+
    'Manifest members '+str(len(members))+'\nRequired reports14\n'+
    'Primary classification USB_FALLBACK_SAFETY_BLOCKED\nResume gate CLOSED\n'+
    'Prototype NONE\nNo device access or deployment\n')
for line in (R/'FILE_SHA256SUMS').read_text().splitlines():
    expected,rel=line.split('  ',1);assert sha(R/rel)==expected,rel
print(json.dumps(dict(required_reports=len(required),sealed_files=len(members),manifest_sha256=digest,
                     classification='USB_FALLBACK_SAFETY_BLOCKED',gate='CLOSED'),indent=2))

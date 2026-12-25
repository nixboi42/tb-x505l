import pathlib,hashlib,json,re
R=pathlib.Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
required=['00-SUMMARY','PMI632_SAFETY_REGISTER_MAP','REGISTER_WRITER_CLOSURE','USB_ICL_OWNERSHIP','FCC_OWNERSHIP',
          'FV_OWNERSHIP','SENTINEL_SEMANTICS','OWNERSHIP_TRANSFER','SAFE_PROBE_ORDER','MODE_TRANSITIONS','PARALLEL_CHARGING',
          'POGO_OWNERSHIP','BYPASS_AUDIT','GUARD_ARCHITECTURE','READBACK_VERIFICATION','FAILURE_MATRIX','STATE_MACHINE_TESTS',
          'SOURCE_CHECKS','RESUME_GATE','NEXT_ACTION']
assert all((R/(name+'.md')).is_file() for name in required)
assert len(list(R.glob('*.md')))==20
verify=json.loads((R/'VERIFICATION.json').read_text());assert verify['previous_files_verified']==6166
results=[json.loads((R/'tests'/name).read_text()) for name in ['state-machine-result.json','raw-guard-result.json']]
assert all(x['result']=='PASS' for x in results)
assert json.loads((R/'tests/donor-result.json').read_text())['run_exit']==0
checks=json.loads((R/'tests/source-checks.json').read_text());assert checks['characterization_pass']==15 and checks['production_fail']==13
sources=[]
for p in sorted((R/'raw/target').rglob('*')):
    if p.is_file() and p.suffix in ['.c','.h']:
        for n,line in enumerate(p.read_text().splitlines(),1):
            if re.search(r'regmap_|spmi_|PMIC_ARB_TIMEOUT|REGMAP_ALLOW_WRITE|force_active|force_val|effective_result|\.pm\s*=',line):
                sources.append(f'{p.relative_to(R).as_posix()}:{n}:{line}')
(R/'queries/native-transport-voter.txt').write_text('\n'.join(sources)+'\n')
# Note-only supplement: signed termination conversion and VBAT truncation from exact source expressions.
q=R/'raw/donor/qcom/qpnp-smb5.c';h=R/'raw/donor/qcom/smb5-lib.h'
threshold=[]
for p in [q,h]:
    for n,line in enumerate(p.read_text().splitlines(),1):
        if re.search(r'ITERM_|RAW_TERM_CURR|sign_extend32|VBAT_TO_VRAW|term_current_thresh|auto_recharge|temp & 0x',line):threshold.append(f'{p.relative_to(R).as_posix()}:{n}:{line}')
(R/'queries/termination-recharge-encoding.txt').write_text('\n'.join(threshold)+'\n')
excluded={'FILE_SHA256SUMS','EVIDENCE_SHA256.txt'}
files=[p for p in sorted(R.rglob('*')) if p.is_file() and p.name not in excluded and '__pycache__' not in p.parts]
manifest=R/'FILE_SHA256SUMS';manifest.write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in files))
digest=sha(manifest)
(R/'EVIDENCE_SHA256.txt').write_text(f'Classification: MULTIPLE_OWNERSHIP_GAPS_REMAIN\nResume gate: CLOSED\nFiles sealed: {len(files)}\nFILE_SHA256SUMS SHA256: {digest}\nNo hardware access or production/prototype edit.\n')
print(json.dumps(dict(files=len(files),manifest_sha256=digest,gate='CLOSED',classification='MULTIPLE_OWNERSHIP_GAPS_REMAIN'),indent=2))

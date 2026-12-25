from pathlib import Path
import hashlib,json,re
R=Path(__file__).resolve().parents[1]
required=['00-SUMMARY','LOCAL_EVIDENCE','ONLINE_BOARD_SOURCES','BOARD_IDENTITY','PHYSICAL_POWER_TREE','USB_ROUTING','POGO_ROUTING','SMB1355_POPULATION','SECONDARY_CHARGER_ROLE','SECONDARY_VOLTAGE_SEMANTICS','PHYSICAL_INHIBIT_CONTRACT','INHIBIT_ACKNOWLEDGEMENT','PHOTO_CORRELATION','DT_TO_HARDWARE_MAP','USERSPACE_POLICY_CORRELATION','BOARD_OWNERSHIP_CONTRACT','SAFETY_OBLIGATION_RECHECK','RESUME_GATE','NEXT_ACTION']
assert all((R/(x+'.md')).is_file() for x in required)
prior=json.loads((R/'queries/prior-manifest-verification.json').read_text())
assert len(prior)==7 and sum(x['checked'] for x in prior)==6286 and all(not x['failures'] for x in prior)
obligations=json.loads((R/'queries/safety-obligation-recheck.json').read_text())
assert len(obligations)==13 and all(x['status']=='STILL_OPEN' for x in obligations)
gate=json.loads((R/'queries/resume-gate.json').read_text())
assert len(gate['conditions'])==8 and gate['state']=='CLOSED'
pdf=R/'documents/fccid-public-pdf-candidate.pdf'
assert pdf.read_bytes().startswith(b'%PDF-')
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='07536747d39113f4197949b34d686b851b8da28aaef0c7753c4bb9eb9bf6e034'
assert len(json.loads((R/'documents/fcc-photo-review/extracted-text.json').read_text())['pages'])==20
v={'required_reports':len(required),'all_reports_present':True,'primary_classification':gate['primary_classification'],'resume_gate':'CLOSED','board_conditions_closed':0,'board_conditions_total':8,'production_obligations_closed':0,'production_obligations_total':13,'prior_manifests':prior,'prior_files_verified':6286,'phase_b':{'head':'30570021083af89e2deb4803f2d8d7eff1ca71cd','git_status':'','read_only_git_check':True,'config_path':'/home/user/tbx505x/worktrees/battery-phase-b-smb5-build/.config','config_sha256':'6b152c1a807e81cdf57248f3eaa180ec618021177dac47eb12297b945c7c2f36','config_match_phase05':True},'recovered_documents':[{'file':str(pdf.relative_to(R)),'bytes':pdf.stat().st_size,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'class':'SAME_FAMILY_BOARD','pages':20,'model':'TB-X505F','report':'EP912606 Rev.01','pcb_observed':'LLGM402 REV:B3-3 CA-F122B'}],'no_new_source_audit':True,'no_firmware_extraction':True,'no_kernel_build':True,'no_kernel_modifications':True,'no_dt_modifications':True,'no_tablet_access':True,'no_opening_or_probing':True,'no_charging_changes':True,'no_deployment':True,'report_validation':'PASS; documentary completeness and integrity only, not safety-gate closure'}
(R/'VERIFICATION.json').write_text(json.dumps(v,indent=2),encoding='utf-8')
files=[p for p in sorted(R.rglob('*')) if p.is_file() and p.name not in ('FILE_SHA256SUMS','EVIDENCE_SHA256.txt') and '__pycache__' not in p.parts]
lines=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(R).as_posix() for p in files]
(R/'FILE_SHA256SUMS').write_text('\n'.join(lines)+'\n',encoding='utf-8')
manifest_hash=hashlib.sha256((R/'FILE_SHA256SUMS').read_bytes()).hexdigest()
(R/'EVIDENCE_SHA256.txt').write_text(manifest_hash+'  FILE_SHA256SUMS\n',encoding='utf-8')
for line in lines:
 h,rel=line.split('  ',1); assert hashlib.sha256((R/rel).read_bytes()).hexdigest()==h
print(json.dumps({'reports':len(required),'sealed_files':len(files),'manifest_sha256':manifest_hash,'prior_files_verified':6286,'gate':'CLOSED','classification':gate['primary_classification'],'validation':'PASS'},indent=2))

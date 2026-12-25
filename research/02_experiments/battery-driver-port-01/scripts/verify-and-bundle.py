import hashlib,json,pathlib,re,zipfile
R=pathlib.Path(__file__).resolve().parents[1];C=R/'source/current/home/user/tbx505x/src/msm89x7-linux';S=R/'source/stock'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
required=['00-SUMMARY.md','SOURCE_DEPENDENCIES.md','DEPENDENCY_GRAPH.md','SYMBOL_AND_HEADER_INVENTORY.md','SMB5_ARCHITECTURE.md','QG_ARCHITECTURE.md','API_COMPATIBILITY.md','KCONFIG_KBUILD.md','DT_PROPERTY_MAP.md','PROFILE_INTEGRATION.md','PORT_MINIMIZATION.md','PHASED_PORT_PLAN.md','SAFETY_GATE.md','PATCH_SERIES.md','IMPLEMENTATION_STATUS.md','NEXT_ACTION.md']
for n in required:
 t=(R/n).read_text(encoding='utf-8');assert len(t)>200 and 'â€“' not in t and 'â€”' not in t,n
receipt=load(S/'dependency-retrieval-receipt.json');assert not receipt['errors'] and receipt['commit']=='115aa7f0b35f16fda3c7f3b9b08715471849cc25'
for f in receipt['files']:assert sha(S/f['path'])==f['sha256'],f['path']
graphs=load(R/'raw/dependency-graph.json')
for name,g in graphs.items():assert all(e['stock_file_preserved'] for e in g['include_edges']),name
builds=set(p for g in graphs.values() for p in g['build_sources']);assert len(builds)==14
nodes=load(R/'evidence/stock-power.json');prefixes=['/soc/qcom,spmi@200f000/qcom,pmi632@2/qcom,qpnp-smb5','/soc/qcom,spmi@200f000/qcom,pmi632@2/qpnp,qg','/qcom,battery-data']
expected={(n['path'],k):v for n in nodes if any(n['path']==p or n['path'].startswith(p+'/') for p in prefixes) for k,v in n['properties'].items()}
mapped=load(R/'raw/dt-property-map.json');actual={(x['path'],x['property']):x['raw'] for x in mapped};assert expected==actual and len(actual)==192
for row in mapped:
 for consumer in row['consumers']:
  source=(S/consumer['file']).read_text(encoding='utf-8',errors='replace').splitlines()
  assert '"'+row['property']+'"' in source[consumer['line']-1],consumer
props=load(R/'raw/power-supply-property-inventory.json');assert len(props)==86 and sum(not x['current_header_present'] for x in props)==59
alarm=(C/'include/linux/alarmtimer.h').read_text();assert 'void\t\t\t(*function)' in alarm
assert 'struct device *dev' in (C/'include/linux/pm_wakeup.h').read_text()
assert (C/'.git/refs/heads/hw/display-probe-02').read_text().strip()=='57ea9b913b941efb86215f9997e13c8ad7172986'
prior={}
for phase in ['battery-bringup-01','battery-bringup-02']:
 p=R.parent/phase;count=0
 for line in (p/'FILE_SHA256SUMS').read_text(encoding='utf-8').splitlines():
  expected_hash,rel=line.split('  ',1);assert sha(p/rel)==expected_hash,(phase,rel);count+=1
 prior[phase]=count
verification={'result':'PASS_STATIC_EVIDENCE','required_reports':required,'donor_commit':receipt['commit'],'donor_source_version':'4.9.122 RELATED_SOURCE, exact production4.9.205 source UNKNOWN','donor_source_hashes_verified':len(receipt['files']),'current_snapshot_head':'57ea9b913b941efb86215f9997e13c8ad7172986','direct_private_header_edges_preserved':True,'distinct_stack_C_sources':len(builds),'exact_DT_property_instances_mapped':len(actual),'property_source_line_references_verified':True,'used_power_supply_properties':len(props),'absent_current_properties':59,'prior_phase_manifest_files_unchanged':prior,'classification':'SHARED_FRAMEWORK_PORT_REQUIRED','SMB5':'SMB5_PORT_MAJOR','QG':'QG_PORT_MAJOR','compile_only_port_created':False,'build_run':False,'module_hashes':None,'hardware_actions':False,'charger_gate':'NO_CHARGER_ENABLE','limits':'Verification is static source/evidence coverage, not compiler/linker or hardware equivalence proof.'}
(R/'raw/VERIFICATION.json').write_text(json.dumps(verification,indent=2)+'\n',encoding='utf-8')
(R/'BUNDLE_CONTENTS.md').write_text('''# Design evidence package\n\nContains sixteen design reports, raw dependency/symbol/export/config/property inventories, pinned donor sources and direct headers, a partial current-source API snapshot with recorded Git metadata, authoritative prior stock/profile/config evidence, retrieval/extraction diagnostics and verification scripts. Current-source snapshot is audit material, not a complete kernel checkout or worktree.\n\nNo executable port, module, DT patch or deployable image is included. The package has no compile result. FILE_SHA256SUMS covers every included evidence file except the archive/hash sidecar itself. EVIDENCE_SHA256.txt records the verified ZIP hash. Source/report absolute links target this workspace; raw inventories retain relative source paths for other machines.\n''',encoding='utf-8')
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in ['FILE_SHA256SUMS','EVIDENCE_SHA256.txt','BATTERY_DRIVER_PORT_01_DESIGN.zip'] and '__pycache__' not in p.parts)
manifest={p.relative_to(R).as_posix():sha(p) for p in files}
(R/'FILE_SHA256SUMS').write_text(''.join(h+'  '+rel+'\n' for rel,h in manifest.items()),encoding='utf-8')
archive=R/'BATTERY_DRIVER_PORT_01_DESIGN.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files+[R/'FILE_SHA256SUMS']:z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for rel,h in manifest.items():assert hashlib.sha256(z.read(rel)).hexdigest()==h,rel
checksum=sha(archive);(R/'EVIDENCE_SHA256.txt').write_text(checksum+'  '+archive.name+'\n',encoding='utf-8')
print(json.dumps({'result':'PASS_STATIC_EVIDENCE','reports':len(required),'donor_files_verified':len(receipt['files']),'prior_files_unchanged':prior,'bundle_files':len(files)+1,'bundle_bytes':archive.stat().st_size,'bundle_sha256':checksum},indent=2))

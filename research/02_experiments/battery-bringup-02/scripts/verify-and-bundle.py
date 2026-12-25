import collections,hashlib,importlib.util,json,pathlib,shutil,zipfile,zlib
R=pathlib.Path(__file__).resolve().parents[1];P=R.parent/'battery-bringup-01'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
required=['00-SUMMARY.md','X505X_FIRMWARE_CANDIDATES.md','X505X_POWER_DT.md','X505L_VS_X505X_POWER.md','BATTERY_ID.md','PROFILE_SELECTION.md','KERNEL_SOURCE_VARIANT_EVIDENCE.md','APPLICABILITY.md','DRIVER_FEASIBILITY.md','NEXT_ACTION.md']
assert all((R/f).is_file() and (R/f).stat().st_size>200 for f in required)
prior_count=0
for line in (P/'FILE_SHA256SUMS').read_text(encoding='utf-8').splitlines():
 expected,rel=line.split('  ',1);assert digest(P/rel)==expected,rel;prior_count+=1
shutil.copyfile(P/'scripts/fdt-evidence.py',R/'scripts/fdt-evidence.py')
spec=importlib.util.spec_from_file_location('fdt',R/'scripts/fdt-evidence.py');fdt=importlib.util.module_from_spec(spec);spec.loader.exec_module(fdt)
pairs=load(R/'raw/x505x-x505l-candidate-comparison.json');assert len(pairs)==84
counts=collections.Counter()
for c in pairs:
 x=R/(c['x505x_artifact']+'.dtb');l=P/(c['x505l_artifact']+'.dtb');b=x.read_bytes()
 assert b==l.read_bytes() and digest(x)==c['x505x_sha256']==c['x505l_sha256'];fdt.parse(b)
 counts[c['source']]+=1
 dest=R/'dt/x505l'/l.relative_to(P/'stock');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(l,dest)
for rel in ['boot/candidate-001.json','dtbo/candidate-019.json','build.prop','stock.config','vendor/build.prop','vendor/etc/thermal-engine.conf']:
 dest=R/'dt/x505l'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(P/'stock'/rel,dest)
assert counts=={'boot.img':20,'dtbo.img':22,'recovery.img':42}
assert (R/'dt/x505x/stock.config').read_bytes()==(R/'dt/x505l/stock.config').read_bytes()
assert (R/'firmware/x505x/vendor/etc/thermal-engine.conf').read_bytes()==(R/'dt/x505l/vendor/etc/thermal-engine.conf').read_bytes()
rec=load(R/'raw/x505x-recovery-receipt.json')
for c in rec['selected_members']:
 p=R/c['output'];assert p.stat().st_size==c['size'] and digest(p)==c['sha256']
 assert '%08x'%(zlib.crc32(p.read_bytes())&0xffffffff)==c['crc32']
source=load(R/'source/x505x/retrieval-receipt.json');assert source['tree_truncated']==False and not source['errors']
for c in source['files']:assert digest(R/'source/x505x'/c['path'])==c['sha256']
baseline=load(R/'baseline/raw/VERIFICATION.json');live=(R/'raw/live-battery-id.txt').read_text()
assert baseline['live_boot_unchanged'] in live
for p,h in baseline['unchanged_live_file_hashes'].items():
 if p.startswith('/boot/'):assert h+'  '+p in live
properties=load(R/'raw/power-property-comparison.json');assert all(c['x505x']==c['x505l'] and c['same'] for c in properties)
propnames={c['property'] for c in properties};assert {'qcom,jeita-fcc-ranges','qcom,jeita-fv-ranges','interrupts','interrupt-names','qcom,chg-term-current-ma','qcom,qg-iterm-ma'}<=propnames
verification={'result':'PASS','reports':required,'prior_phase_manifest_files_unchanged':prior_count,'candidate_counts':dict(counts),'direct_byte_identical_candidate_pairs':len(pairs),'power_properties_identical':len(properties),'firmware_member_hash_crc_rechecks':len(rec['selected_members']),'pinned_related_source_files_hash_rechecked':len(source['files']),'live_boot_id':baseline['live_boot_unchanged'],'boot_file_hashes_unchanged':{p:h for p,h in baseline['unchanged_live_file_hashes'].items() if p.startswith('/boot/')},'stock_config_identical':True,'vendor_thermal_config_identical':True,'physical_manufacturer':'UNKNOWN','changes':'Local evidence files only; no DT patch, driver port, deployment, reboot, charger parameters or display/GPU change.'}
(R/'raw/VERIFICATION.json').write_text(json.dumps(verification,indent=2)+'\n',encoding='utf-8')
excluded={'firmware/x505x/image/vendor.img','dt/x505x/boot-kernel-decompressed.bin'}
(R/'BUNDLE_CONTENTS.md').write_text('''# Evidence bundle contents\n\nThe bundle contains all ten reports, raw X505X and corresponding X505L DT blobs, decoded X505X DTS/JSON, stock boot/DTBO/recovery images, product metadata, vendor thermal file, pinned related source, retrieval/search/live receipts, baseline evidence and verification scripts.\n\nTwo large redundant files remain in the local output tree but are omitted from the ZIP: `firmware/x505x/image/vendor.img` and `dt/x505x/boot-kernel-decompressed.bin`. Their hashes are included in FILE_SHA256SUMS; vendor recovery has its own transfer/CRC receipt. The bundle is an evidence package, not a flash/deployment package. The original complete firmware ZIP was not downloaded.\n\nFILE_SHA256SUMS hashes the local evidence files, including the two excluded files. The archive cannot include its own final SHA; EVIDENCE_SHA256.txt beside it records that value.\n''',encoding='utf-8')
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in ['FILE_SHA256SUMS','EVIDENCE_SHA256.txt','BATTERY_BRINGUP_02_EVIDENCE.zip'] and '__pycache__' not in p.parts)
(R/'FILE_SHA256SUMS').write_text(''.join(digest(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in files),encoding='utf-8')
archive=R/'BATTERY_BRINGUP_02_EVIDENCE.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True) as z:
 for p in files+[R/'FILE_SHA256SUMS']:
  rel=p.relative_to(R).as_posix()
  if rel not in excluded:z.write(p,rel)
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 for p in files:
  rel=p.relative_to(R).as_posix()
  if rel not in excluded:assert hashlib.sha256(z.read(rel)).hexdigest()==digest(p),rel
checksum=digest(archive)
(R/'EVIDENCE_SHA256.txt').write_text(checksum+'  '+archive.name+'\n',encoding='utf-8')
print(json.dumps({'verification':'PASS','prior_files_unchanged':prior_count,'pair_count':len(pairs),'evidence_files':len(files),'bundle_bytes':archive.stat().st_size,'bundle_sha256':checksum,'excluded_large_files':sorted(excluded)},indent=2))

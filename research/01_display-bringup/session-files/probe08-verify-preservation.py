from pathlib import Path
import hashlib,json,re,tarfile
run=Path('outputs/native-stage-b-07');snap=(run/'pre-reboot-current.txt').read_text()
assert 'PRE_REBOOT_READONLY_PRESERVATION_PASS' in snap
expected={p:d for d,p in re.findall(r'^([a-f0-9]{64})  (/root/tbx505x-display-probe-07-native-06/state/[^\n]+)$',snap,re.M)}
count=0;archive=run/'probe07-current-state-before-reboot.tar.gz'
with tarfile.open(archive) as tf:
 for m in tf.getmembers():
  assert not m.name.startswith('/') and '..' not in Path(m.name).parts and (m.isdir() or m.isfile())
  if not m.isfile() or not m.name.startswith('state/'):continue
  p='/root/tbx505x-display-probe-07-native-06/'+m.name
  assert hashlib.sha256(tf.extractfile(m).read()).hexdigest()==expected[p],p
  count+=1
assert count==len(expected) and count>10
previous=hashlib.sha256(Path('outputs/native-stage-b-06-evidence.tar.gz').read_bytes()).hexdigest()
assert previous=='ddd1859b726a73e38520f57aa9ea0f5368a1a8fabaabd1f913c3b59bfe171c23'
result={'previous_bundle_sha256':previous,'current_tablet_state_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'state_files_verified':count,'previous_boot_id':re.search(r'PRE_REBOOT_CURRENT_BOOT=(\S+)',snap)[1],'preservation':'PASS'}
with (run/'PRE_REBOOT_PRESERVATION.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))

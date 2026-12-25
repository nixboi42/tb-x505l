from pathlib import Path
import hashlib,tarfile,re,json
run=Path('outputs/native-probe12-stock-phy'); text=(run/'pre-reboot-current.txt').read_text()
expected={p.removeprefix('/root/'):h for h,p in re.findall(r'^([0-9a-f]{64})  (/root/tbx505x-display-probe-10-native-09/state/[^\n]+)$',text,re.M)}
assert expected and 'PRE_REBOOT_READONLY_PRESERVATION_PASS' in text
archive=run/'pre-reboot-probe10-state.tar.gz'
with tarfile.open(archive) as tf:
    actual={m.name:hashlib.sha256(tf.extractfile(m).read()).hexdigest() for m in tf.getmembers() if m.isfile()}
assert actual==expected, 'all previous state files must be byte-identical'
result={'previous_state_files_verified':len(actual),'state_bundle_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'current_dmesg_and_kernel_journal_preserved':True,'result':'PASS'}
with (run/'PRE_REBOOT_PRESERVATION.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))

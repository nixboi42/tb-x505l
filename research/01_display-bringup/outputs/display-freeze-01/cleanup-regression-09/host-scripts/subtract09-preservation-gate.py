from pathlib import Path
import tarfile,json,hashlib
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-09'
s=(a/'working-boot-preserved.txt').read_text(encoding='utf-8')
assert '<UUID>' in s and 'PASSIVE_END' in s
with tarfile.open(a/'working-state.tar.gz') as t:
 assert t.extractfile('state/expected-boot-id').read().strip()==b'<UUID>'
 assert t.extractfile('state/msm-insmod.rc').read().strip()==b'0'
 for m in t:
  if m.isfile():t.extractfile(m).read()
for n in ['ABI_REPORT.json','PACKAGE_GATE.json','BINARY_GATE.json']:assert json.loads((a/n).read_text())['result']=='PASS'
for n in ['working-boot-preserved.txt','working-state.tar.gz']:print(n,hashlib.sha256((a/n).read_bytes()).hexdigest())
print('PRE_REBOOT_PRESERVATION_PASS')

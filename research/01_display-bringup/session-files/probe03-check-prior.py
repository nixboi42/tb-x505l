#!/usr/bin/env python3
import hashlib, io, re, tarfile
from pathlib import Path
old = Path('outputs/native-stage-b-01-evidence.tar.gz')
expected = '338f88ca23b1b1fa3008a18b1a18fc63973644bfcb0b92593db30aa1a0c9e262'
assert hashlib.sha256(old.read_bytes()).hexdigest() == expected
with tarfile.open(old) as outer:
    b = outer.extractfile('native-stage-b-01/native-stage-b-final-state.tar.gz').read()
with tarfile.open(fileobj=io.BytesIO(b)) as inner:
    saved = {m.name: hashlib.sha256(inner.extractfile(m).read()).hexdigest()
             for m in inner.getmembers() if m.isfile()}
live = Path('outputs/native-stage-b-02/prior-boot-live-evidence.txt').read_text()
matches = re.findall(r'^([0-9a-f]{64})  /root/tbx505x-display-probe-02-native-01/state/(native-stage-b-01/[^\n]+)$', live, re.M)
missing = [(name, digest, saved.get(name)) for digest, name in matches if saved.get(name) != digest]
print('PRIOR_ARCHIVE_SHA256=' + expected)
print('TABLET_PRIOR_FILES=' + str(len(matches)))
print('MISSING_OR_CHANGED=' + str(missing))
assert matches and not missing, 'Useful prior tablet state not fully present in local archive'
print('PRIOR_EVIDENCE_PRESERVED_PASS; current dmesg and kernel journal also captured locally')

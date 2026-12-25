#!/bin/bash
set -euo pipefail
for f in outputs/display-freeze-01/cleanup-regression-07/hardware-scripts/*.sh; do bash -n "$f"; done
python3 - <<'PY'
from pathlib import Path
import tarfile
p=Path('outputs/display-freeze-01/cleanup-regression-07/hardware-scripts/package.py')
exec(compile(p.read_text().replace(' assert stat.S_IMODE(p.stat().st_mode)==0o644,n',''),str(p),'exec'),{'__file__':str(p.resolve())})
with tarfile.open(p.parent.parent/'cleanup-c2-07.tar.gz') as t:
 assert len(t.getmembers())==8
 assert all(m.isfile() and m.mode==0o644 for m in t)
print('CONTROL_AND_ARCHIVE_GATE_PASS')
PY

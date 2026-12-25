from pathlib import Path
import hashlib,tarfile
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-05'
with tarfile.open(a/'cleanup-provider-05-tools.tar.gz','x:gz') as t:
 for p in sorted((a/'hardware-scripts').iterdir()):
  assert b'\r' not in p.read_bytes(),p
  info=t.gettarinfo(str(p),'tools/'+p.name);info.mode=0o755 if p.suffix=='.sh' else 0o644
  with p.open('rb') as f:t.addfile(info,f)
toolhash=hashlib.sha256((a/'cleanup-provider-05-tools.tar.gz').read_bytes()).hexdigest()
pkg=hashlib.sha256((a/'cleanup-provider-05.tar.gz').read_bytes()).hexdigest()
text='''#!/bin/sh
set -eu
ROOT=/root/tbx505x-cleanup-provider-05
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/cleanup-provider-05.tar.gz | cut -d' ' -f1)" = PACKAGE_HASH ]
[ "$(sha256sum /home/user/cleanup-provider-05-tools.tar.gz | cut -d' ' -f1)" = TOOLS_HASH ]
tar -xzf /home/user/cleanup-provider-05.tar.gz -C "$ROOT"
tar -xzf /home/user/cleanup-provider-05-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
'''.replace('PACKAGE_HASH',pkg).replace('TOOLS_HASH',toolhash)
with (Path.cwd()/'session-files/subtract05-install.sh').open('x',newline='\n') as f:f.write(text)
print('TOOLS_SHA256='+toolhash)

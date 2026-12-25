set -eu
python3 - <<'PY'
from pathlib import Path
from subprocess import check_output
import hashlib
def read(file):
 d=check_output(['zstd','-dc','../../idle/'+file]); i=0; files={}
 while i<len(d) and d[i:i+6]==b'070701':
  n=int(d[i+94:i+102],16)
  a=(i+110+n+3)&~3
  b=a+int(d[i+54:i+62],16)
  name=d[i+110:i+109+n].decode()
  files[name]=d[a:b];i=(b+3)&~3
 print(file,len(files),len(d)-i,files.get('usr/lib/modules/initramfs.load',b'')[:250])
 return files
a,b=map(read,['pre-goodix.zst','initramfs.goodix'])
for name in sorted(set(a)|set(b)):
 if a.get(name)!=b.get(name):print(name,hashlib.sha256(b.get(name,b'')).hexdigest())
print([k for k,v in a.items() if '7.1.3-msm89x7' not in k and b'7.1.3-msm89x7' in v])
print([k for k in a if k.endswith('.ko.zst') and 'kernel/' not in k])
PY
grep 'zst\|compress\|depmod' ~/perf713-series/src/scripts/Makefile.modinst
cat ~/perf713-series/build-control/include/config/kernel.release

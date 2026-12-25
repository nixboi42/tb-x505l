set -eu
nice -n 15 python3 -u - <<'PY'
import package as pkg
from pathlib import Path
p=Path('../../idle')
d=pkg.zread(p/'initramfs.goodix')
entries=pkg.entries(d)
n,=[k for k in entries if k.endswith('/goodix_ts.ko.zst')]
entries[n]=(entries[n][0],(p/'goodix-v2.ko.zst').read_bytes())
new=pkg.encode(entries)
for flags in [['-3'],['-3','--zstd=wlog=21'],['-5'],['-6','--zstd=wlog=21'],['-1'],['-9','--zstd=wlog=21']]:
 out=pkg.check_output(['zstd','-q','-T1','-c',*flags],input=new)
 print(flags,pkg.sha(out))
 if pkg.sha(out)=='98b44cf90753ea7b840034dd8f35a4f59ef57712014a32242f15de8d535afd2d':break
PY

python3 - <<'PY'
import package as pkg
from pathlib import Path
p=Path('../../idle')
a=pkg.zread(p/'initramfs.goodix')
print('old repack',pkg.sha(pkg.zpack(a)))
b=pkg.zread(p/'pre-goodix.zst')
print('before',pkg.sha(b))
for s in ['goodix_ts.ko.zst','goodix-v2.ko.zst']:
 d=(p/s).read_bytes()
 entries=pkg.entries(b)
 n,=[k for k in entries if k.endswith('/goodix_ts.ko.zst')]
 entries[n]=(entries[n][0],d)
 print('archive',s,pkg.sha(pkg.encode(entries)),pkg.sha(pkg.zpack(pkg.encode(entries))))
 print('equal',pkg.encode(entries)==a)
print('weakdep',pkg.entries(a)['usr/lib/modules/7.1.3-msm89x7/modules.weakdep'][1][:200])
PY
df -h /mnt/c; du -sh ~/perf713-series/build-control

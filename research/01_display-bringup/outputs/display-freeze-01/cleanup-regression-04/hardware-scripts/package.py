from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': 'ec52a6bd57d5e16b0a03f2d0219af5940c8eef67ba0dd037598667030658aec2', 'BUILD_PROVENANCE.json': '40c6fc7421c5dc2e7406fb90bce3403a4bab59cfeb5b5d8c9b9431c9546d7b19', 'INSTRUMENTATION_DELTA.md': '371414c355156b76998eda1a35144cb8bc02cc3b8d31c8663fa05d35bfb632f0', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': '168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_B1_04_PACKAGE_PASS')

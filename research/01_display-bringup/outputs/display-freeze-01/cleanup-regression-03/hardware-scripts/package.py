from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': '801d818dc3d768df94f0953166a3e8ca683bd4583afccec2601a4cebf9707c11', 'BUILD_PROVENANCE.json': '2993182efc269cb9eab5ce44bd4819a8cfa61d86c2c2a9ffbc8be313d127a2d4', 'INSTRUMENTATION_DELTA.md': '0b74a974d5300775bbbc9894446d5c3edd8586aa393f4b7ded36e34a2214d4fe', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': '0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_BISECT03_PACKAGE_PASS')

from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': '9dd9269ad5106bfe7a8d4b919c17a0c007ece9fdc4540cd2dc5bc89905e5a933', 'BUILD_PROVENANCE.json': 'c8115585e519cbe6ff3d17703bea78463bc5cd8b71c1a7d8793aeb97ca84756b', 'INSTRUMENTATION_DELTA.md': 'b784a38753d833539acb90f02a231df7c0ff5157f42006fede0092da66084b7a', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': 'c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_C1_06_PACKAGE_PASS')

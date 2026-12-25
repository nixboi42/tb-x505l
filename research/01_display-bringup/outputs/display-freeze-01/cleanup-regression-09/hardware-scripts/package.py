from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': '1e9825288b7671f5190c45743cbbbbefa0df52d69c68c3ca274b4f22a7747f1d', 'BUILD_PROVENANCE.json': '9745b46d945ba927c1263388f8e07d445b6cd436e6ac4752f13aa33f39c7bd21', 'INSTRUMENTATION_DELTA.md': '4d78db11e52bb2c80064ea7655392e60558298a921f9202b9488c88a6e465fc2', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': 'cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_COUNTER_09_PACKAGE_PASS')

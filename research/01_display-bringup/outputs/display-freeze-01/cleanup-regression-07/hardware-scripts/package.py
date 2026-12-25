from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': '00e8140b73907463f386349a67e22e6610ccd18be65a7ccdb39250dd55b02a25', 'BUILD_PROVENANCE.json': 'ae95437770d6426111fe3b1d992a35e284c7ecbc3346aba95db7179f547050a4', 'INSTRUMENTATION_DELTA.md': '60bcc4dfff215aa31238c2b70846741f07fbcc6fd6d50e66418715586f9a721a', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': '7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_C2_07_PACKAGE_PASS')

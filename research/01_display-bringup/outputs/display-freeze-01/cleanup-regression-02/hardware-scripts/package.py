from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': '59a24c8cd3936050e4ee9a20647625fe471a7fca2e422bd65441af0d336a4950', 'BUILD_PROVENANCE.json': '5b619f5afb5edabc099ca4cde264746e0c87971ea64bc21e0b17d3d3708dde16', 'INSTRUMENTATION_DELTA.md': '51dd7da673674ecaa5f10f4961b38ef463ecff5dce9a8206a73a56d5267a791c', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': '283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('POST_PHY_SUBTRACT02_PACKAGE_PASS')

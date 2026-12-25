from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected={'ABI_REPORT.json': 'e6d7bf2cfe69470a81b905b1bbe3e5e7ceb5517ab28127e5c5e93412798ab609', 'BUILD_PROVENANCE.json': '7c232d804e85eb59e1ed8227baff3955e16bf9bc8b1813536c76a6a91cbca7e8', 'INSTRUMENTATION_DELTA.md': '21a64504e77cf32930106f83f9defc3668bfc0dec4a04a15245aa7d5dbe7c604', 'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d', 'payload/modules/msm.ko': '80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81', 'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6', 'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\n' for n,h in expected.items())
print('CLEANUP_PROVIDER05_PACKAGE_PASS')

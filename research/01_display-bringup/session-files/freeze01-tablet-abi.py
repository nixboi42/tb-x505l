#!/usr/bin/env python3
import hashlib, pathlib, struct, subprocess, gzip
root = pathlib.Path(__file__).resolve().parent.parent
pkg = root / 'package'
expected = {
 'msm.ko':'03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a',
 'panel-inx-ili9881c-800p.ko':'ee1dbdc2e88243afc637e152707b4cb4ed00dae50b12b9f78b46c72928023e8e',
 'ubwc_config.ko':'25b2e8dc3de6b4745f44ead0373807d36b774a817426cee3cb1c6555e810f60c'}
for name, digest in expected.items():
    b=(pkg/'payload/modules'/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',b,18)[0]==183
    shoff=struct.unpack_from('<Q',b,40)[0]; ent,count,stridx=struct.unpack_from('<HHH',b,58)
    hdr=[struct.unpack_from('<IIQQQQIIQQ',b,shoff+i*ent) for i in range(count)]
    st=b[hdr[stridx][4]:hdr[stridx][4]+hdr[stridx][5]]
    def cstr(buf,off): return buf[off:buf.index(b'\0',off)].decode()
    sec={cstr(st,h[0]):h for h in hdr}
    assert sec['.gnu.linkonce.this_module'][5]==0x500
    assert '__versions' not in sec and '.BTF' not in sec and '.BTF.ext' not in sec
    mi=sec['.modinfo']; items=b[mi[4]:mi[4]+mi[5]].split(b'\0')
    assert b'vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64' in items
    if name != 'ubwc_config.ko':
        ini=sec['.init.text']; assert b[ini[4]:ini[4]+4]==bytes.fromhex('3530bb6f')
    if name == 'msm.ko':
        assert b'depends=drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper' in items
assert subprocess.check_output(['uname','-r']).strip()==b'7.1.3-msm89x7'
assert subprocess.check_output(['uname','-m']).strip()==b'aarch64'
config=gzip.decompress(pathlib.Path('/proc/config.gz').read_bytes()).decode()
assert hashlib.sha256(config.encode()).hexdigest()=='72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e'
assert '# CONFIG_MODVERSIONS is not set' in config and 'CONFIG_CFI=y' in config
print('CLEAN_DEPLOYED_ABI_PASS this_module=0x500 KCFI=compatible MODVERSIONS=disabled')

"""Exact frozen package/ELF identity gate; no rebuild and no tablet access."""
from pathlib import Path
import hashlib,json,struct,tarfile
root=Path.cwd();kg=root/'outputs/display-freeze-01/known-good';out=kg.parent/'cleanup-regression-01'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
expected_package='d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e'
assert sha(kg/'display-probe-12-stock-phy.tar.gz')==expected_package
pkg=kg/'package';manifest={}
for line in (pkg/'SHA256SUMS').read_text().splitlines():
    h,n=line.split('  ',1);manifest[n]=h;assert sha(pkg/n)==h,n
assert {p.relative_to(pkg).as_posix() for p in pkg.rglob('*') if p.is_file()}==set(manifest)|{'SHA256SUMS'}
assert len(manifest)==11
with tarfile.open(kg/'display-probe-12-stock-phy.tar.gz','r:gz') as t:
    members=[m for m in t.getmembers() if m.isfile()]
    assert len(members)==12
    for m in members:
        n=m.name.removeprefix('display-probe-12-stock-phy/')
        assert m.mode==0o644 and '..' not in Path(n).parts and Path(n).name not in ('Image','boot.img')
        assert t.extractfile(m).read()==(pkg/n).read_bytes(),n
result={'package_sha256':expected_package,'manifest_checks':'11/11','archive_files':12,'modules':{},'DTB_sha256':sha(pkg/'payload/dtb/sdm429-lenovo-tbx505x.dtb'),'config_sha256':sha(kg/'CONFIG'),'config_matches_clean':(kg/'CONFIG').read_bytes()==(kg.parent/'build/CONFIG').read_bytes(),'source_relation':'RELATED_SOURCE','gate':'PASS'}
for name in ['msm.ko','panel-inx-ili9881c-800p.ko','ubwc_config.ko']:
    p=pkg/'payload/modules'/name;b=p.read_bytes()
    assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',b,18)[0]==183
    shoff=struct.unpack_from('<Q',b,40)[0];entsize,count,stridx=struct.unpack_from('<HHH',b,58)
    headers=[struct.unpack_from('<IIQQQQIIQQ',b,shoff+i*entsize) for i in range(count)]
    names=b[headers[stridx][4]:headers[stridx][4]+headers[stridx][5]]
    def cs(buf,off):return buf[off:buf.index(b'\0',off)].decode()
    sections={cs(names,h[0]):h for h in headers}
    assert sections['.gnu.linkonce.this_module'][5]==0x500
    assert not any(s in sections for s in ['__versions','.BTF','.BTF.ext'])
    info=sections['.modinfo'];items=b[info[4]:info[4]+info[5]].split(b'\0')
    vermagic='7.1.3-msm89x7 SMP preempt mod_unload aarch64'
    assert ('vermagic='+vermagic).encode() in items
    sym=sections['.symtab'];st=headers[sym[6]];strings=b[st[4]:st[4]+st[5]];kcfi=0;init_ok=False;has_init=False
    for off in range(sym[4],sym[4]+sym[5],sym[9]):
        n,info_,other,idx,val,size=struct.unpack_from('<IBBHQQ',b,off);n=cs(strings,n)
        kcfi+=n.startswith('__kcfi_typeid_')
        if n=='init_module':
            has_init=True
            init=headers[idx]
            init_ok=val>=4 and b[init[4]+val-4:init[4]+val]==bytes.fromhex('3530bb6f')
    assert init_ok or (name=='ubwc_config.ko' and not has_init), 'KCFI init gate '+name
    if name=='msm.ko':assert kcfi>=241 and sha(p)=='fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba'
    result['modules'][name]={'sha256':sha(p),'architecture':'AArch64','this_module':'0x500','vermagic':vermagic,'KCFI_init':'0x6fbb3035' if has_init else 'NO_INIT_ENTRY (library UBWC)','KCFI_symbols':kcfi,'MODVERSIONS':'disabled/no __versions','deployment_BTF':'absent','depends':[i.decode() for i in items if i.startswith(b'depends=')]}
assert '# CONFIG_MODVERSIONS is not set' in (kg/'CONFIG').read_text()
with (out/'ARTIFACT_VERIFICATION.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))

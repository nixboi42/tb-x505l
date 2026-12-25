"""Generate offline test archives, never install or flash."""
from pathlib import Path
import sys, hashlib, subprocess, os, shutil, tempfile, re
from collections import OrderedDict
from subprocess import check_output, run

def sha(d): return hashlib.sha256(d).hexdigest()
def zread(path): return check_output(['zstd','-dc',path])
def zpack(data):
    return check_output(['zstd','-q','-5','-T1','--zstd=wlog=21','-c'],input=data)
def entries(data):
    result=OrderedDict()
    pos=0
    while pos<len(data):
        assert data[pos:pos+6]==b'070701',pos
        h=[int(data[pos+6+8*i:pos+14+8*i],16) for i in range(13)]
        name=data[pos+110:pos+109+h[11]].decode()
        start=(pos+110+h[11]+3)&~3
        end=start+h[6]
        assert name not in result
        result[name]=(h,data[start:end])
        pos=(end+3)&~3
    assert 'TRAILER!!!' in result
    return result
def encode(items):
    out=bytearray()
    for name,(h,payload) in items.items():
        n=name.encode()+b'\0'
        h=h.copy()
        h[11]=len(n);h[6]=len(payload)
        out+=b'070701'+b''.join(('%08X'%v).encode() for v in h)+n
        out+=bytes(-len(out)%4)+payload
        out+=bytes(-len(out)%4)
    return bytes(out)
def template():
    idle=Path('../../idle')
    raw=(idle/'pre-goodix.zst').read_bytes()
    assert sha(raw)=='b1fbca7da1df0826c5f4c1f6c6d9fd54f6d226a915f65eae061883fb147f43ca'
    items=entries(zread(idle/'pre-goodix.zst'))
    key,=[n for n in items if n.endswith('/goodix_ts.ko.zst')]
    h,old=items[key]
    assert sha(old)=='17b967deb139731919402608d3693bef6f89d4daf64593cc481d7e222ab80e8c'
    new=(idle/'goodix-v2.ko.zst').read_bytes()
    assert sha(new)=='b815bd3f63ef7f25dbed2b2ec2067aacb21e1e49c0e8d41bda2ba9a0ae1676ab'
    items[key]=(h,new)
    data=zread(idle/'pre-goodix.zst')
    start=data.index(old)
    header=data.index(key.encode()+b'\0')-110
    patched=data[:header+54]+('%08X'%len(new)).encode()+data[header+62:start]+new+bytes(-len(new)%4)+data[(start+len(old)+3)&~3:]
    assert [(n,d) for n,(h,d) in entries(patched).items()]==[(n,d) for n,(h,d) in items.items()]
    image=zpack(patched)
    print('Reconstructed v2',sha(image))
    assert sha(patched)=='aeb04cd5074d54e19286b8fc25cfd41e2ab4aa26d35f07273f4144f1026b8bd8'
    if sha(image)!='98b44cf90753ea7b840034dd8f35a4f59ef57712014a32242f15de8d535afd2d':
        print('Offline template only. Live archive equivalence unverified.')
    return items

def index(stage,rel):
    r=run(['/sbin/depmod','-b',str(stage),rel],capture_output=True,text=True,check=True)
    if r.stderr: print(r.stderr)
    assert 'ERROR' not in r.stderr
    return stage/'lib/modules'/rel

def package(out,items):
    rel=(out/'release').read_text().strip()
    assert rel=='7.1.3-msm89x7-perf-'+out.name
    assert sha((out/'sdm429-lenovo-tbx505x.dtb').read_bytes())=='d19a11a0e5965b0cb00ee2761d38a95bbb7bb2c115e2ed2745760c7a98385403'
    assert (out/'Image').read_bytes()[56:60]==b'ARM\x64'
    stage=out/'stage'
    mods=stage/'lib/modules'/rel
    # Debian 11 kmod lacks Zstd support. Keep signed .ko files intact.
    for path in mods.rglob('*.ko.zst'):
        dest=path.with_suffix('')
        dest.write_bytes(zread(path))
        assert dest.read_bytes()==zread(path)
        path.unlink()
    build=mods/'build'
    if build.is_symlink(): build.unlink()
    index(stage,rel)
    files={str(p.relative_to(mods)):p for p in mods.rglob('*.ko')}
    assert len(files)>100
    for p in files.values():
        assert b'vermagic='+rel.encode()+b' ' in p.read_bytes(),p
    for name in ['goodix_ts','msm','tbx505x_qg_ro','venus-core','venus-dec','panel-inx-ili9881c-800p','nfnetlink_queue','nft_queue']:
        p,=[p for p in files.values() if p.name==name+'.ko']
        if name=='goodix_ts': assert b'Goodix IRQ follows panel power' in p.read_bytes()
    deps={line.split(':')[0]:line.split(':')[1].split() for line in (mods/'modules.dep').read_text().splitlines()}
    assert set(deps)==set(files)
    old='usr/lib/modules/7.1.3-msm89x7'
    new='usr/lib/modules/'+rel
    needed={n[len(old)+1:-4] for n in items if n.startswith(old+'/') and n.endswith('.ko.zst')}
    print('Full module count',len(files),'early modules',len(needed))
    assert needed and not needed-set(files),needed-set(files)
    more={dep for n in needed for dep in deps[n]}-needed
    needed.update(more)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        root=Path(tmp)
        sub=root/'lib/modules'/rel
        for n in needed:
            (sub/n).parent.mkdir(parents=True,exist_ok=True)
            os.link(files[n],sub/n)
        for n in ['modules.order','modules.builtin','modules.builtin.modinfo']:
            shutil.copyfile(mods/n,sub/n)
        index(root,rel)
        newitems=OrderedDict()
        inode=max(h[0] for h,d in items.values())+1
        example=items[old+'/modules.dep'][0]
        for n,(h,data) in items.items():
            if n==old or n.startswith(old+'/'):
                if n.endswith('.zst'): n=n[:-4]
                if n.startswith(old+'/modules.weakdep') and not (sub/'modules.weakdep').exists():
                    assert all(x.startswith(b'#') or not x for x in data.splitlines())
                    continue
                if h[1]&0o170000==0o100000:
                    data=(sub/n[len(old)+1:]).read_bytes()
                n=n.replace(old,new,1)
            if n=='TRAILER!!!':
                for path in sorted(sub.rglob('*')):
                    target=new+'/'+str(path.relative_to(sub))
                    if target in newitems: continue
                    attrs=(items[old][0] if path.is_dir() else example).copy()
                    attrs[0]=inode;inode+=1
                    newitems[target]=(attrs,b'' if path.is_dir() else path.read_bytes())
            newitems[n]=(h,data)
        result=out/'initramfs'
        result.write_bytes(zpack(encode(newitems)))
        verify=entries(zread(result))
        assert list(verify)==list(newitems)
        for n,(h,data) in verify.items():
            assert data==newitems[n][1] and not n.startswith(old+'/')
        assert all(verify[new+'/'+n][1]==files[n].read_bytes() for n in needed)
    run(['tar','-C',stage,'-cf',str(out/'modules.tar'),'lib'],check=True)
    names=['Image','initramfs','sdm429-lenovo-tbx505x.dtb','modules.tar','config','System.map','Module.symvers']
    (out/'SHA256SUMS').write_bytes(check_output(['sha256sum',*names],cwd=out))
    run(['sha256sum','-c','SHA256SUMS'],cwd=out,check=True)
if __name__=='__main__':
    items=template()
    if len(sys.argv)>1: package(Path.home()/'perf713-series'/sys.argv[1],items)

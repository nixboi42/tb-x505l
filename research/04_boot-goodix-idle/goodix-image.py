import gzip,hashlib
from pathlib import Path
import subprocess
source=Path('pre-goodix.zst').read_bytes()
assert hashlib.sha256(source).hexdigest()=='b1fbca7da1df0826c5f4c1f6c6d9fd54f6d226a915f65eae061883fb147f43ca'
def decompress(b):
    return subprocess.check_output(['zstd','-dc'],input=b)
data=decompress(source)
def entries(d):
    i=0
    while i<len(d):
        assert d[i:i+6]==b'070701'
        n=int(d[i+94:i+102],16)
        a=(i+110+n+3)&~3
        b=a+int(d[i+54:i+62],16)
        yield d[i+110:i+109+n],i,a,d[a:b]
        i=(b+3)&~3
target=b'usr/lib/modules/7.1.3-msm89x7/kernel/drivers/input/touchscreen/goodix_ts.ko.zst'
(_,i,a,old),=[e for e in entries(data) if e[0]==target]
assert hashlib.sha256(old).hexdigest()=='17b967deb139731919402608d3693bef6f89d4daf64593cc481d7e222ab80e8c'
new=Path('goodix_ts.ko.zst').read_bytes()
result=data[:i+54]+('%08X'%len(new)).encode()+data[i+62:a]+new+bytes(-len(new)%4)+data[(a+len(old)+3)&~3:]
out=subprocess.check_output(['zstd','-q','-5','-T1','--zstd=wlog=21','-c'],input=result)
assert [(n,v) for n,_,_,v in entries(decompress(out))]==[(n,new if n==target else v) for n,_,_,v in entries(data)]
Path('initramfs.goodix').write_bytes(out)
print(hashlib.sha256(out).hexdigest())

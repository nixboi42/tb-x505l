import gzip, hashlib, subprocess, sys
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
if hashlib.sha256(src).hexdigest()!="f453ed32f7379876c0c5a183d6603faf3cff90beab5913d3729510948999568d":
    sys.exit("Boot image changed")
def entries(data):
    i=0
    while i<len(data):
        if data[i:i+6]!=b"070701": raise ValueError(i)
        size=int(data[i+54:i+62],16)
        ns=int(data[i+94:i+102],16)
        name=data[i+110:i+109+ns].decode()
        start=(i+110+ns+3)&~3
        yield name,i,start,data[start:start+size]
        i=(start+size+3)&~3
data=gzip.decompress(src)
(i,start,old),=[(i,a,b) for n,i,a,b in entries(data) if n=="init_functions.sh"]
needle=b"\n\tfind_root_partition\n\twhile "
fast=b"""
    # TB-X505X: try the verified nested layout before global blkid scans.
    if [ "$root_uuid" = <UUID> ] &&
       [ "$boot_uuid" = <UUID> ] &&
       [ -z "$PMOS_ROOT$PMOS_BOOT$SUBPARTITION_LOOP" ] &&
       grep -qx PARTNAME=userdata /sys/class/block/mmcblk0p58/uevent; then
        local candidate
        candidate="$(losetup $losetup_args /dev/mmcblk0p58 2>/dev/null)" || candidate=""
        if [ -n "$candidate" ]; then
            if [ "$(blkid -s UUID -o value "${candidate}p2")" = "$root_uuid" ] &&
               [ "$(blkid -s UUID -o value "${candidate}p1")" = "$boot_uuid" ]; then
                SUBPARTITION_DEV=/dev/mmcblk0p58
                SUBPARTITION_LOOP="$candidate"
                PMOS_ROOT="${candidate}p2"
                PMOS_BOOT="${candidate}p1"
                echo "Verified TB-X505X boot and root UUIDs on $candidate"
                return 0
            fi
            losetup -d "$candidate"
        fi
    fi
"""
if old.count(needle)!=1: sys.exit("Unexpected partition code")
new=old.replace(needle,fast+needle)
result=data[:i+54]+("%08X"%len(new)).encode()+data[i+62:start]+new+bytes(-len(new)%4)+data[(start+len(old)+3)&~3:]
def manifest(d):
    return [(n,hashlib.sha256(b).digest()) for n,_,_,b in entries(d) if n!="init_functions.sh"]
if manifest(data)!=manifest(result): sys.exit("Archive mismatch")
print(len(manifest(result)), "other entries unchanged")
Path("boot-functions.sh").write_bytes(new)
if len(sys.argv)>2:
    subprocess.run(["busybox","ash","-n","boot-functions.sh"],check=True)
    z=subprocess.run(["zstd","-q","-5","-T1","--zstd=wlog=21","-c"],input=result,stdout=subprocess.PIPE,check=True).stdout
    if subprocess.check_output(["zstd","-dc"],input=z)!=result: sys.exit("Roundtrip failed")
    Path("initramfs.fast").write_bytes(z)
    print(len(z),hashlib.sha256(z).hexdigest())

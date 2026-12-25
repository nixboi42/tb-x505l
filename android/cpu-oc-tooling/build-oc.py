"""Make a CPU overclock test image from the r8-c9 boot image (TB-X505L, SDM429 MTP dtb only).
Usage: build-oc.py MHZ MV_ADD FPS OUT.img   (MHZ a multiple of 19.2; MV_ADD raises only the top level)
Replaces the 2016 MHz level by MHZ at the same voltage corner (6). The corner-frequency map is
left alone on purpose: changing it would lower the voltage targets of the slower corners.
MV_ADD raises corner 6's start voltage/ceiling and CPR target. This tablet starts at 900 mV and the
vendor limit for this corner is 980 mV, which the driver still enforces. FPS 60 = panel untouched;
otherwise the kernel ignores the dtbo's framerate and uses FPS (the dtbo partition is not changed).
"""
import gzip, hashlib, os, struct, sys, zlib
SRC = os.environ.get("OC_SRC") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "boot-images", "tb-x505l-r8-c9-oc3645-cpu1305-boot.img")
SHA = "773611c66e7458529446c05aa974c25d4c4cef8a7d49329af40bd3ea1f75b4ce"
mhz, mv, fps, out = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
assert 0 <= mv <= 80 and 60 <= fps <= 100; qadd = 2 * mv
hz = round(mhz * 1e6); L, rem = divmod(hz, 19200000)
assert rem == 0 and 105 <= L <= 125, "need a multiple of 19.2 MHz above 2016"
d = bytearray(open(SRC, "rb").read())
assert hashlib.sha256(d).hexdigest() == SHA
ks = struct.unpack_from("<I", d, 8)[0]
page = struct.unpack_from("<I", d, 36)[0]
rest = struct.unpack_from("<IIIIII", d, 12)[1], struct.unpack_from("<I", d, 24)[0]
assert rest == (0, 0), "unexpected ramdisk/second"
z = zlib.decompressobj(31); img = bytearray(z.decompress(bytes(d[page:page + ks]))); tail = bytearray(z.unused_data)

# PLL table entry and PLL fmax
e = 0x1C1A148; assert struct.unpack_from("<7I", img, e) == (2016000000, 105, 0, 1, 0, 0, 0)
struct.pack_into("<II", img, e, hz, L)
f = 0x1C1A178; assert struct.unpack_from("<Q", img, f)[0] == 2020000000
struct.pack_into("<Q", img, f, hz + 4000000)

if fps != 60:   # default 60 -> fps, and always take the default
    assert struct.unpack_from("<I", img, 0x57F250)[0] == 0x52800789 and struct.unpack_from("<I", img, 0x57F264)[0] == 0x1A89A108
    struct.pack_into("<I", img, 0x57F250, 0x52800009 | fps << 5)
    struct.pack_into("<I", img, 0x57F264, 0x2A0903E8)

if len(sys.argv) > 5 and sys.argv[5] == "gpuprobe":
    # ask GPLL3 for post-divider 1 and halve in the clock mux instead: 364.5 MHz if the divider is free, 182 MHz if fused to 2
    assert struct.unpack_from("<II", img, 0x1C1381C) == (0x100, 0x4001055B) and struct.unpack_from("<I", img, 0x1C13BE4)[0] == 0x201
    struct.pack_into("<I", img, 0x1C1381C, 0); struct.pack_into("<I", img, 0x1C13BE4, 0x203)

# second appended dtb = SDM429 MTP
o = struct.unpack_from(">I", tail, 4)[0]
assert tail[o:o + 4] == b"\xd0\x0d\xfe\xed"
b = memoryview(tail)[o:o + struct.unpack_from(">I", tail, o + 4)[0]]
raw = bytes(b); _, tot, ost, ostr = struct.unpack(">4I", raw[:16])
props = {}; p = ost; path = []
while True:
    t = struct.unpack_from(">I", raw, p)[0]; p += 4
    if t == 1: q = raw.index(0, p); path.append(raw[p:q].decode()); p = (q + 4) & ~3
    elif t == 2: path.pop()
    elif t == 3:
        l, n = struct.unpack_from(">2I", raw, p); p += 8
        props["/".join(path) + ":" + raw[ostr + n:raw.index(0, ostr + n)].decode()] = (p, l); p = (p + l + 3) & ~3
    elif t == 9: break
assert raw[props[":model"][0]:].startswith(b"Qualcomm Technologies, Inc. SDM429 MTP")
def swap(key, old, new):
    pos, l = props[key]; w = list(struct.unpack_from(">%dI" % (l // 4), raw, pos))
    assert w.count(old) == 1, key
    struct.pack_into(">I", b, pos + 4 * w.index(old), new)
swap("/soc/qcom,cpu-clock-8939@b111050:qcom,speed4-bin-v0-c1", 2016000000, hz)
for k in ("/soc/qcom,msm-cpufreq:qcom,cpufreq-table", "/soc/devfreq-cpufreq/cpubw-cpufreq:cpu-to-dev-map",
          "/soc/devfreq-cpufreq/cci-cpufreq:cpu-to-dev-map", "/energy-costs/core-cost0:busy-cost-data",
          "/energy-costs/cluster-cost0:busy-cost-data"):
    swap(k, 2016000, hz // 1000)
pos, l = props["/soc/regulator@b018000:qcom,cpr-virtual-corner-quotient-adjustment"]
v = list(struct.unpack_from(">%di" % (l // 4), raw, pos)); assert len(v) == 18
for r in range(3): v[r * 6 + 5] += qadd
struct.pack_into(">18i", b, pos, *v)
if mv:   # add qcom,cpr-virtual-corner-init-voltage-adjustment beside it
    name = b"qcom,cpr-virtual-corner-init-voltage-adjustment\0"
    nb = bytes(b); h = list(struct.unpack(">10I", nb[:40]))   # magic tot struct strings rsv ver lastv cpu szstr szstruct
    assert h[2] < h[3] and h[2] + h[9] <= h[3] and h[3] + h[8] <= h[1]
    at = pos + l; prop = struct.pack(">3I", 3, 72, h[8]) + struct.pack(">18i", *([0, 0, 0, 0, 0, mv * 1000] * 3))
    st = nb[h[2]:at] + prop + nb[at:h[2] + h[9]]; sr = nb[h[3]:h[3] + h[8]] + name
    pre = nb[:h[2]]; end = h[1]; h[9] = len(st); h[8] = len(sr); h[3] = h[2] + len(st)
    body = st + sr; body += b"\0" * (-(len(pre) + len(body)) % 4); h[1] = len(pre) + len(body)
    nb = struct.pack(">10I", *h) + pre[40:] + body
    b.release(); tail[o:o + end] = nb

k = gzip.compress(bytes(img), 9, mtime=0) + bytes(tail)
new = bytearray(d[:page]); struct.pack_into("<I", new, 8, len(k)); new += k
cl = bytes(new[64:576]).rstrip(b"\0")  # command line unchanged from r8
new += b"\0" * (len(d) - len(new)); assert len(new) == 67108864
open(out, "wb").write(new); print(out, "L", L, "sha256", hashlib.sha256(new).hexdigest())

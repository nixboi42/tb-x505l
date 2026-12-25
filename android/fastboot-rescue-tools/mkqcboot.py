"""Build a Qualcomm-style Android boot image (header v0 with dt_size) with a
single-entry QCDT (dtbTool v3) so stock aboot can find the DTB.
Usage: mkqcboot.py kernel ramdisk dtb msm_id soc_rev variant subtype "cmdline" out.img
"""
import hashlib, struct, sys

kernel, ramdisk, dtbf, msm, socrev, variant, subtype, cmdline, out = sys.argv[1:]
K = open(kernel, "rb").read(); R = open(ramdisk, "rb").read(); D = open(dtbf, "rb").read()
PAGE = 2048
pad = lambda b: b + b"\0" * (-len(b) % PAGE)

# QCDT v3: magic, version, count; entry: platform, variant, subtype, soc_rev,
# pmic0..3, offset, size
hdr_len = 12 + 40 * 1 + 4  # + terminating zero
dt_off = (hdr_len + PAGE - 1) // PAGE * PAGE
qcdt = struct.pack("<4sII", b"QCDT", 3, 1)
qcdt += struct.pack("<10I", int(msm, 0), int(variant, 0), int(subtype, 0), int(socrev, 0),
                    0, 0, 0, 0, dt_off, len(D))
qcdt += struct.pack("<I", 0)
qcdt = qcdt + b"\0" * (dt_off - len(qcdt)) + pad(D)

base = 0x80000000
sha = hashlib.sha1()
for blob in (K, R, b"", qcdt):
    sha.update(blob); sha.update(struct.pack("<I", len(blob)))
cmd = cmdline.encode()
assert len(cmd) < 512
hdr = struct.pack("<8s10I16s512s32s1024s", b"ANDROID!",
                  len(K), base + 0x8000, len(R), base + int(__import__("os").environ.get("RD_OFF","0x1000000"),0),
                  0, base + 0xF00000, base + 0x100, PAGE, len(qcdt), 0,
                  b"", cmd, sha.digest(), b"")
open(out, "wb").write(pad(hdr) + pad(K) + pad(R) + pad(qcdt))
print(out, len(pad(hdr) + pad(K) + pad(R) + pad(qcdt)))

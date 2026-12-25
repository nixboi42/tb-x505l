"""Fastboot flasher over libusb, for the stock Tab M10 bootloader on generic WinUSB.
Usage: fbflash.py erase PART | flash PART IMG | flashraw PART IMG (split into sparse pieces)
       | boot IMG | reboot
Raw images larger than one piece are sent as sparse files that skip the other regions,
which is what the official fastboot does.
"""
import os, struct, sys, time
import usb.core, usb.util, libusb_package

PIECE = 256 << 20
BLK = 4096

d = usb.core.find(idVendor=0x18D1, idProduct=0xD00D, backend=libusb_package.get_libusb1_backend())
if d is None:
    sys.exit("no fastboot device")
d.set_configuration()
intf = d.get_active_configuration()[(0, 0)]
def ep(direction):
    return usb.util.find_descriptor(
        intf, custom_match=lambda e: usb.util.endpoint_direction(e.bEndpointAddress) == direction)
out, inp = ep(usb.util.ENDPOINT_OUT), ep(usb.util.ENDPOINT_IN)

def response(timeout):
    while True:
        r = bytes(inp.read(512, timeout)).decode(errors="replace")
        if r[:4] in ("INFO", "TEXT"):
            print("(bootloader)", r[4:], flush=True)
            continue
        return r[:4], r[4:]

def cmd(c, want="OKAY", timeout=600000):
    out.write(c.encode(), 10000)
    tag, msg = response(timeout)
    print(f"{c} -> {tag} {msg}", flush=True)
    if tag != want:
        sys.exit(f"FAILED: {c}: {tag} {msg}")
    return msg

def download(parts, size):
    msg = cmd("download:%08x" % size, want="DATA")
    if int(msg.strip()[:8], 16) != size:
        sys.exit("bootloader accepted a different size: " + msg)
    sent = 0
    for p in parts:
        for i in range(0, len(p), 1 << 20):
            b = p[i:i + (1 << 20)]
            n = out.write(b, 60000)
            if n != len(b):
                sys.exit(f"short USB write: {n} of {len(b)}")
            sent += n
    assert sent == size, (sent, size)
    tag, msg = response(60000)
    if tag != "OKAY":
        sys.exit(f"FAILED: download: {tag} {msg}")

def flash_whole(part, path):
    data = open(path, "rb").read()
    assert len(data) <= PIECE * 2 - (8 << 20), "too large for one download"
    download([data], len(data))
    cmd("flash:" + part)

def flash_raw(part, path):
    size = os.path.getsize(path)
    assert size % BLK == 0, "image is not block aligned"
    total = size // BLK
    with open(path, "rb") as f:
        assert f.read(4) != b"\x3a\xff\x26\xed", "already sparse"
        f.seek(0)
        start = 0
        while start < total:
            data = f.read(PIECE)
            n = len(data) // BLK
            rest = total - start - n
            chunks = []
            if start:
                chunks.append(struct.pack("<HHII", 0xCAC3, 0, start, 12))
            chunks.append(struct.pack("<HHII", 0xCAC1, 0, n, 12 + len(data)))
            chunks.append(data)
            if rest:
                chunks.append(struct.pack("<HHII", 0xCAC3, 0, rest, 12))
            count = 1 + bool(start) + bool(rest)
            hdr = struct.pack("<IHHHHIIII", 0xED26FF3A, 1, 0, 28, 12, BLK, total, count, 0)
            # one buffer, so the short final packet only occurs at the very end
            buf = b"".join([hdr] + chunks)
            t = time.time()
            download([buf], len(buf))
            cmd("flash:" + part)
            start += n
            print(f"  {start * 100 // total}% ({time.time() - t:.0f}s)", flush=True)

a = sys.argv[1:]
if a[0] == "erase":
    cmd("erase:" + a[1])
elif a[0] == "flash":
    flash_whole(a[1], a[2])
elif a[0] == "flashraw":
    flash_raw(a[1], a[2])
elif a[0] == "boot":
    data = open(a[1], "rb").read()
    download([data], len(data))
    cmd("boot")
elif a[0] == "reboot":
    cmd("reboot")
else:
    sys.exit(__doc__)

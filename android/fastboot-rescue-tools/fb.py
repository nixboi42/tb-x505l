"""Minimal fastboot client over libusb (works with the generic WinUSB driver).
Usage: fb.py getvar <name> | fb.py oem <args> | fb.py boot <boot.img> | fb.py raw <cmd>
"""
import sys, usb.core, usb.util, libusb_package

be = libusb_package.get_libusb1_backend()
d = usb.core.find(idVendor=0x18d1, idProduct=0xd00d, backend=be)
if d is None:
    sys.exit("no fastboot device")
d.set_configuration()
intf = d.get_active_configuration()[(0, 0)]
ep_out = usb.util.find_descriptor(intf, custom_match=lambda e: usb.util.endpoint_direction(e.bEndpointAddress) == usb.util.ENDPOINT_OUT)
ep_in = usb.util.find_descriptor(intf, custom_match=lambda e: usb.util.endpoint_direction(e.bEndpointAddress) == usb.util.ENDPOINT_IN)

def cmd(c, timeout=10000):
    ep_out.write(c.encode(), timeout)
    while True:
        r = bytes(ep_in.read(512, timeout)).decode(errors="replace")
        tag, msg = r[:4], r[4:]
        if tag == "INFO":
            print("(bootloader)", msg)
            continue
        if tag == "TEXT":
            sys.stdout.write(msg); continue
        return tag, msg

def check(tag, msg):
    print(tag, msg)
    if tag not in ("OKAY", "DATA"):
        sys.exit(1)

a = sys.argv[1:]
if a[0] == "getvar":
    check(*cmd("getvar:" + a[1]))
elif a[0] in ("oem", "raw"):
    c = " ".join(a[1:]) if a[0] == "raw" else "oem " + " ".join(a[1:])
    check(*cmd(c, 30000))
elif a[0] == "boot":
    data = open(a[1], "rb").read()
    check(*cmd("download:%08x" % len(data)))
    for i in range(0, len(data), 1 << 20):
        ep_out.write(data[i:i + (1 << 20)], 60000)
    tag, msg = cmd("", 60000) if False else (None, None)
    r = bytes(ep_in.read(512, 60000)).decode(errors="replace")
    check(r[:4], r[4:])
    check(*cmd("boot", 30000))
if a[0] == "flash":
    data = open(a[2], "rb").read()
    check(*cmd("download:%08x" % len(data)))
    for i in range(0, len(data), 1 << 20):
        ep_out.write(data[i:i + (1 << 20)], 60000)
    r = bytes(ep_in.read(512, 60000)).decode(errors="replace")
    check(r[:4], r[4:])
    check(*cmd("flash:" + a[1], 120000))

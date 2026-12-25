import socket, sys, time
# Minimal telnet: send one command to the pmOS debug shell and print output.
s = socket.create_connection(("172.16.42.1", 23), timeout=10)
def drain(t):
    out = b""; end = time.time() + t
    s.settimeout(0.3)
    while time.time() < end:
        try:
            d = s.recv(65536)
            if not d: break
            # refuse all telnet options
            while b"\xff" in d:
                i = d.index(b"\xff")
                if i + 2 < len(d) and d[i+1] in (251, 252, 253, 254):
                    s.send(bytes([255, 254 if d[i+1] in (251, 252) else 252, d[i+2]]))
                    d = d[:i] + d[i+3:]
                else:
                    break
            out += d; end = max(end, time.time() + 0.8)
        except socket.timeout:
            pass
    return out.decode(errors="replace")
drain(1.5)
s.send((sys.argv[1] + "\n").encode())
print(drain(float(sys.argv[2]) if len(sys.argv) > 2 else 3))

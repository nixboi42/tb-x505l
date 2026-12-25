"""Pinned-key Windows SSH transport, no action retries or saved credentials."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import base64
import hashlib
import time
sys.path.insert(0, str(Path.cwd() / 'outputs/display-freeze-01/cleanup-regression-01/host-tooling/python-libs'))
import paramiko

p = argparse.ArgumentParser()
p.add_argument('--host', choices=['192.168.0.'+str(i) for i in range(20,30)], default='<LAN-IP>')
p.add_argument('--script', required=True)
p.add_argument('--output', required=True)
a = p.parse_args()
secret = os.environ['TBX_PASSWORD']
data = (secret+'\n').encode() + Path(a.script).read_bytes().replace(b'\r\n',b'\n')
with open(a.output, 'xb', buffering=0) as out:
    transport = paramiko.Transport((a.host,22))
    transport.get_security_options().key_types = ('ecdsa-sha2-nistp256',)
    transport.start_client(timeout=12)
    key = transport.get_remote_server_key()
    fingerprint = 'SHA256:'+base64.b64encode(hashlib.sha256(key.asbytes()).digest()).decode().rstrip('=')
    assert fingerprint == 'SHA256:EAkFbDdodBxRTciOjbKlXt02+Y4/DaOtGL4ICEdS71U', 'Tablet host-key mismatch'
    transport.auth_password('kerem', secret)
    channel = transport.open_session(timeout=12)
    channel.exec_command('sudo -S -p "" sh -s')
    channel.sendall(data)
    channel.shutdown_write()
    try:
        while True:
            if channel.recv_ready(): out.write(channel.recv(65536))
            if channel.recv_stderr_ready(): sys.stderr.buffer.write(channel.recv_stderr(65536)); sys.stderr.buffer.flush()
            if channel.exit_status_ready() and not channel.recv_ready() and not channel.recv_stderr_ready(): break
            time.sleep(0.05)
        rc = channel.recv_exit_status()
    finally:
        channel.close()
        transport.close()
print('SSH_EXIT='+str(rc)+' OUTPUT='+a.output)
sys.exit(rc)

"""Read-only SSH collection using the project-pinned tablet host key."""
import argparse, base64, hashlib, json, os, pathlib, socket, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'work' / 'ssh-libs'))
import paramiko
p = argparse.ArgumentParser()
p.add_argument('script'); p.add_argument('output'); p.add_argument('--host', default='<LAN-IP>')
a = p.parse_args()
secret = os.environ['TBX_PASSWORD']
transport = paramiko.Transport((a.host, 22))
transport.get_security_options().key_types = ('ecdsa-sha2-nistp256',)
transport.start_client(timeout=12)
fingerprint = 'SHA256:' + base64.b64encode(hashlib.sha256(transport.get_remote_server_key().asbytes()).digest()).decode().rstrip('=')
assert fingerprint == 'SHA256:EAkFbDdodBxRTciOjbKlXt02+Y4/DaOtGL4ICEdS71U', 'Tablet host key mismatch'
transport.auth_password('kerem', secret)
channel = transport.open_session(timeout=12)
channel.exec_command('sudo -S -p "" sh -s')
channel.sendall((secret+'\n').encode() + pathlib.Path(a.script).read_bytes().replace(b'\r\n', b'\n'))
channel.shutdown_write()
outpath = pathlib.Path(a.output); outpath.parent.mkdir(parents=True, exist_ok=True)
start = time.monotonic()
with outpath.open('xb', buffering=0) as out:
    while True:
        if channel.recv_ready(): out.write(channel.recv(65536))
        if channel.recv_stderr_ready(): out.write(channel.recv_stderr(65536))
        if channel.exit_status_ready() and not channel.recv_ready() and not channel.recv_stderr_ready(): break
        if time.monotonic() - start > 240: raise TimeoutError('Bounded collection expired')
        time.sleep(.05)
rc = channel.recv_exit_status(); channel.close(); transport.close()
print('SSH_EXIT='+str(rc)+' OUTPUT='+str(outpath)+' VERIFIED_HOST_KEY='+fingerprint)
sys.exit(rc)

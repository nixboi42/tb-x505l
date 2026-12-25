import argparse, base64, hashlib, os, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent / 'ssh-libs'))
import paramiko
p = argparse.ArgumentParser()
p.add_argument('script'); p.add_argument('output')
a = p.parse_args()
secret = os.environ['TBX_PASSWORD']
transport = paramiko.Transport(('<LAN-IP>', 22))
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
        if time.monotonic() - start > 180: raise TimeoutError('Bounded collection expired')
        time.sleep(.05)
rc = channel.recv_exit_status(); channel.close(); transport.close()
print('SSH_EXIT='+str(rc)+' OUTPUT='+str(outpath))
sys.exit(rc)

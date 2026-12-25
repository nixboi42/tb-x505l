#!/usr/bin/env python3
"""Host SSH transport. Password is memory-only; no automatic command retries."""
import argparse, getpass, os, subprocess, sys
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument('--command')
p.add_argument('--command-file')
p.add_argument('--output')
p.add_argument('--upload', nargs=2, metavar=('LOCAL', 'REMOTE'))
a = p.parse_args()
secret = os.environ.get('TBX_PASSWORD') or getpass.getpass('Tablet SSH/sudo password: ')
env = os.environ.copy()
env['SSHPASS'] = secret
opts = ['-o', 'HostKeyAlias=<LAN-IP>', '-o', 'HostKeyAlgorithms=ecdsa-sha2-nistp256', '-o', 'StrictHostKeyChecking=yes', '-o', 'PreferredAuthentications=password', '-o', 'PubkeyAuthentication=no', '-o', 'ConnectTimeout=12', '-o', 'ServerAliveInterval=10', '-o', 'ServerAliveCountMax=6']
if a.upload:
    import shlex
    with open(a.upload[0], 'rb') as source:
        rc = subprocess.call(['sshpass', '-e', 'ssh', '-T', *opts, 'kerem@<LAN-IP>', 'set -C; cat > ' + shlex.quote(a.upload[1])], stdin=source, env=env)
else:
    if a.command_file:
        command = 'sudo -S -p "" sh -s'
        data = (secret + '\n').encode() + Path(a.command_file).read_bytes().replace(b'\r\n', b'\n')
    else:
        import shlex
        command = 'sudo -S -p "" sh -c ' + shlex.quote(a.command)
        data = (secret + '\n').encode()
    out = open(a.output, 'xb', buffering=0) if a.output else sys.stdout.buffer
    proc = subprocess.Popen(['sshpass', '-e', 'ssh', '-T', *opts, 'kerem@<LAN-IP>', command], env=env, stdin=subprocess.PIPE, stdout=out)
    proc.stdin.write(data)
    proc.stdin.close()
    rc = proc.wait()
    if a.output:
        out.close()
        print(f'SSH_EXIT={rc} OUTPUT={a.output}', flush=True)
sys.exit(rc)

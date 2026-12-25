"""Scoped SSH transport; strict saved tablet host key, no action retries."""
import argparse,getpass,os,pathlib,shlex,subprocess,sys
p=argparse.ArgumentParser()
p.add_argument('--host',required=True,choices=['192.168.0.'+str(i) for i in range(20,30)])
p.add_argument('--command');p.add_argument('--command-file');p.add_argument('--output')
p.add_argument('--upload',nargs=2,metavar=('LOCAL','REMOTE'))
a=p.parse_args();secret=os.environ.get('TBX_PASSWORD') or getpass.getpass('Tablet SSH/sudo password: ')
env=os.environ.copy();env['SSHPASS']=secret
opts=['-o','HostKeyAlias=<LAN-IP>','-o','HostKeyAlgorithms=ecdsa-sha2-nistp256','-o','StrictHostKeyChecking=yes','-o','PreferredAuthentications=password','-o','PubkeyAuthentication=no','-o','ConnectTimeout=12','-o','ServerAliveInterval=10','-o','ServerAliveCountMax=6']
dest='kerem@'+a.host
if a.upload:
    with open(a.upload[0],'rb') as source:
        rc=subprocess.call(['sshpass','-e','ssh','-T',*opts,dest,'set -C; cat > '+shlex.quote(a.upload[1])],stdin=source,env=env)
else:
    if a.command_file:
        command='sudo -S -p "" sh -s';data=(secret+'\n').encode()+pathlib.Path(a.command_file).read_bytes().replace(b'\r\n',b'\n')
    else:
        command='sudo -S -p "" sh -c '+shlex.quote(a.command);data=(secret+'\n').encode()
    out=open(a.output,'xb',buffering=0) if a.output else sys.stdout.buffer
    proc=subprocess.Popen(['sshpass','-e','ssh','-T',*opts,dest,command],env=env,stdin=subprocess.PIPE,stdout=out)
    proc.stdin.write(data);proc.stdin.close();rc=proc.wait()
    if a.output:out.close();print('SSH_EXIT='+str(rc)+' OUTPUT='+a.output,flush=True)
sys.exit(rc)

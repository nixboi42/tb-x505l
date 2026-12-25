from pathlib import Path
import os,sys,hashlib,base64
sys.path.insert(0,str(Path.cwd()/'outputs/display-freeze-01/cleanup-regression-01/host-tooling/python-libs'))
import paramiko
area=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-02'
assert (area/'PACKAGE_GATE.json').exists()
t=paramiko.Transport(('<LAN-IP>',22));t.get_security_options().key_types=('ecdsa-sha2-nistp256',)
t.start_client(timeout=12)
assert 'SHA256:'+base64.b64encode(hashlib.sha256(t.get_remote_server_key().asbytes()).digest()).decode().rstrip('=')=='SHA256:EAkFbDdodBxRTciOjbKlXt02+Y4/DaOtGL4ICEdS71U'
t.auth_password('kerem',os.environ['TBX_PASSWORD'])
s=paramiko.SFTPClient.from_transport(t)
remote='/home/user/post-phy-subtract-02-transfer';s.mkdir(remote)
items=[(area/'post-phy-subtract-02.tar.gz',remote+'/post-phy-subtract-02.tar.gz')]
s.mkdir(remote+'/tools')
items += [(p,remote+'/tools/'+p.name) for p in sorted((area/'hardware-scripts').iterdir())]
for p,dst in items:
 with p.open('rb') as f, s.open(dst,'wx') as g:
  while True:
   b=f.read(1024*1024)
   if not b:break
   g.write(b)
 s.chmod(dst,0o644)
 print('TRANSFERRED '+p.name+' SHA256='+hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
s.close();t.close()

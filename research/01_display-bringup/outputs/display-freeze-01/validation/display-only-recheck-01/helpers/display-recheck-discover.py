"""Check only authorized .20-.29 SSH endpoints; authenticate no passwords."""
import concurrent.futures,hashlib,json,pathlib,socket,subprocess,sys,base64
known=subprocess.check_output(['ssh-keygen','-F','<LAN-IP>'],text=True)
keys={tuple(line.split()[1:3]) for line in known.splitlines() if line and not line.startswith('#')}
assert any(k[0]=='ecdsa-sha2-nistp256' for k in keys),'Saved tablet host key absent'
def probe(host):
    result={'host':host,'tcp22':False,'tablet_host_key_match':False}
    try:
        with socket.create_connection((host,22),timeout=2):result['tcp22']=True
    except OSError as exc:
        result['error']=str(exc);return result
    p=subprocess.run(['ssh-keyscan','-T','3','-t','ecdsa',host],text=True,capture_output=True,timeout=8)
    for line in p.stdout.splitlines():
        if line.startswith('#'):continue
        cols=line.split()
        if len(cols)>=3:
            key=tuple(cols[1:3]);result['tablet_host_key_match']|=key in keys
            result['ecdsa_sha256']='SHA256:'+base64.b64encode(hashlib.sha256(base64.b64decode(cols[2])).digest()).decode().rstrip('=')
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
    results=list(pool.map(probe,['192.168.0.'+str(i) for i in range(20,30)]))
matches=[r['host'] for r in results if r['tablet_host_key_match']]
output={'authorized_range':'<LAN-IP>-29','probes':results,'matching_tablets':matches}
print(json.dumps(output,indent=2),flush=True)
sys.exit(0 if len(matches)==1 else 1)

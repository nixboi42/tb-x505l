import pathlib, json, re, shutil, subprocess, sys
R=pathlib.Path(__file__).resolve().parents[1];T=R/'tests';T.mkdir(exist_ok=True)
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
for n in ['voter.c','battery-data.c']:
    shutil.copyfile(W/'drivers/power/supply/qcom-battery-common'/n,T/n)
for n in ['qcom-battery-voter.h','qcom-battery-data.h']:
    p=T/'linux'/n;p.parent.mkdir(exist_ok=True);shutil.copyfile(W/'include/linux'/n,p)
for n in ['host-shim.h','host-tests.c']:shutil.copyfile(R/'scripts'/n,T/n)
for n in ['debugfs','module','seq_file','bitops','printk','slab','string','mutex','types','of','math64']:
    (T/'linux'/f'{n}.h').write_text('#include "host-shim.h"\n')
(T/'linux/errno.h').write_text('#include_next <linux/errno.h>\n')
raw=R.parent/'battery-bringup-02/dt/x505x/selected-power-tree.json'
data=json.loads(raw.read_text())
root=next(n for n in data if n['path']=='/qcom,battery-data')
profiles=[n for n in data if n['path'].startswith(root['path']+'/') and n['path'].count('/')==2]
names=re.findall(r'"(qcom,[^"]+-lut)"',(T/'battery-data.c').read_text())
assert len(names)==16 and len(profiles)==2
nodes=[root]
for profile in profiles:
    nodes.append(profile)
    nodes += [next(n for n in data if n['path']==profile['path']+'/'+name) for name in names]
lines=['static struct device_node fixture_nodes[35];']
for i,node in enumerate(nodes):
    props=list(node['properties'].items())
    for j,(name,obj) in enumerate(props):
        b=bytes.fromhex(obj['hex'])
        lines.append(f'static const unsigned char bytes_{i}_{j}[] = {{'+','.join(str(v) for v in b)+'};')
    lines.append(f'static struct property props_{i}[{len(props)}] = {{')
    for j,(name,obj) in enumerate(props):
        nxt=f'&props_{i}[{j+1}]' if j+1<len(props) else 'NULL'
        lines.append('{'+json.dumps(name)+f',sizeof(bytes_{i}_{j}),bytes_{i}_{j},{nxt}'+'},')
    lines.append('};')
lines.append('static struct device_node fixture_nodes[35] = {')
for i,node in enumerate(nodes):
    child='&fixture_nodes[1]' if i==0 else f'&fixture_nodes[{i+1}]' if i in (1,18) else 'NULL'
    nxt='&fixture_nodes[18]' if i==1 else 'NULL' if i in (0,17,18,34) else f'&fixture_nodes[{i+1}]'
    lines.append('{'+json.dumps(node['path'].split('/')[-1])+f',{child},{nxt},props_{i},0'+'},')
lines.append('};')
lines.append('static const char *fixture_names[] = {'+','.join(json.dumps(bytes.fromhex(p['properties']['qcom,battery-type']['hex']).decode().rstrip('\0')) for p in profiles)+'};')
(T/'stock-fixture.h').write_text('\n'.join(lines)+'\n')
(T/'fixture-source.json').write_text(json.dumps({'path':str(raw),'sha256':__import__('hashlib').sha256(raw.read_bytes()).hexdigest(),'nodes':len(nodes),'raw_properties':sum(len(n['properties']) for n in nodes)},indent=2)+'\n')
cmd=['/usr/lib/llvm-22/bin/clang','-std=gnu11','-O1','-g','-Wall','-Wextra','-Werror','-Wno-unused-parameter','-fsanitize=address,undefined','-fno-omit-frame-pointer','-pthread','-I'+str(T),str(T/'host-tests.c'),'-o',str(T/'host-tests')]
with (T/'compile.log').open('w') as f:
    f.write('COMMAND: '+' '.join(cmd)+'\n');f.flush()
    ret=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
if ret:print((T/'compile.log').read_text());sys.exit(ret)
with (T/'run.log').open('w') as f:
    ret=subprocess.run([str(T/'host-tests')],stdout=f,stderr=subprocess.STDOUT).returncode
print((T/'run.log').read_text());sys.exit(ret)

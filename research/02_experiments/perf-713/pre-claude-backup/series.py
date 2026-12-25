"""Serial local WSL trial builds. No remote commands or boot operations."""
import os,sys,time,subprocess as sp,signal,shutil
from pathlib import Path
root=Path.home()/'perf713-series'
here=Path.cwd()
assert (root/'source.ready').exists()
def log(msg):
    print(time.strftime('%F %T'),msg,flush=True)
def monitor(pid,variant):
    cmd=Path('/proc')/str(pid)/'cmdline'
    last=0
    while cmd.exists():
        args=cmd.read_bytes().split(b'\0')
        if not args or b'build-one.sh' not in args or variant.encode() not in args: return
        free=shutil.disk_usage('/mnt/c').free
        if time.time()-last>=300:
            log(f'{variant} running, host free {free/2**30:.1f} GiB')
            last=time.time()
        if free<3*2**30:
            if os.getpgid(pid)==pid and cmd.read_bytes().split(b'\0')==args:
                os.killpg(pid,signal.SIGTERM)
            raise RuntimeError('Stopped to preserve 3 GiB of host space')
        time.sleep(20)
for v in ['control','thin','thin-a53']:
    out=root/v
    d=root/('build-'+v)
    if (out/'verified').exists(): continue
    if v=='control' and len(sys.argv)>1:
        monitor(int(sys.argv[1]),v)
    if not (out/'built').exists():
        if v=='control' and len(sys.argv)>1: raise RuntimeError('Check control-build.log')
        assert shutil.disk_usage('/mnt/c').free>4*2**30
        log('Starting '+v)
        with open(here/(v+'-build.log'),'ab') as f:
            p=sp.Popen(['bash','build-one.sh',v],stdout=f,stderr=sp.STDOUT,start_new_session=True)
            time.sleep(1)
            monitor(p.pid,v)
            if p.wait(): raise RuntimeError('Check '+v+'-build.log')
    assert (out/'built').exists()
    log('Packaging '+v)
    sp.run(['python3','-u','package.py',v],check=True)
    config=(out/'config').read_text()
    if v=='thin':
        delta=sp.check_output([root/'src/scripts/diffconfig',root/'control/config',out/'config'],text=True)
        log(delta)
        assert all(line.strip().lstrip('+-').split()[0].startswith('LTO') for line in delta.splitlines())
    args=(out/'core.cmd').read_text()
    assert ('-mcpu=cortex-a53' in args)==(v=='thin-a53')
    assert ('-flto=thin' in args)==(v!='control')
    assert (d/'include/config/kernel.release').read_text()==(out/'release').read_text()
    for name in ['SHA256SUMS','config','live.diff','core.cmd','release']:
        shutil.copyfile(out/name,here/(v+'-'+name))
    (out/'verified').touch()
    log(v+' verified offline')
    # Reclaim generated object files in this trial only after the staged copy verifies.
    if v!='thin-a53':
        assert d.resolve()==root/('build-'+v) and root.resolve()==Path('/home/user/perf713-series')
        sp.run(['make','-s','-C',root/'src','O='+str(d),'ARCH=arm64','LLVM=-22','clean'],check=True)
log('Three offline candidates complete. No boot changes.')

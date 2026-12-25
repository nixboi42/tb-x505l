"""Exactly one setter pair per phase; expose syscall errno, never read getter."""
import datetime,errno,json,os,pathlib,sys,time
run,phase=sys.argv[1:]
assert run in ('display-only-recheck-01-boot1','display-only-recheck-01-boot2','display-only-recheck-01-boot3')
assert phase in ('pre-blank','post-unblank','startup')
state=pathlib.Path('/root/tbx505x-display-clean-01/state')/run
boot=pathlib.Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert boot==(state/'expected-boot-id').read_text().strip()
assert (state/'msm-insmod.rc').read_text().strip()=='0'
assert not (state/'brightness-stop.flag').exists()
assert 'msm ' in pathlib.Path('/proc/modules').read_text()
bl=pathlib.Path('/sys/class/backlight/1a94000.dsi.0')
assert bl.is_dir()
records=[]
def emit(kind,**values):
    record={'kind':kind,'phase':phase,'boot_id':boot,'wall_time':datetime.datetime.now().astimezone().isoformat(),'monotonic_ns':time.monotonic_ns(),**values}
    records.append(record); print(json.dumps(record),flush=True)
def persist(ok):
    with (state/(phase+'-brightness-result.json')).open('x') as f:json.dump({'pass':ok,'records':records},f,indent=2)
    if not ok:
        with (state/'brightness-stop.flag').open('x') as f:f.write('STOP: brightness setter failed; no further display operation\n')
with (state/(phase+'-brightness-attempted.flag')).open('x') as f:f.write(boot+'\n')
original=int((bl/'brightness').read_text());maximum=int((bl/'max_brightness').read_text())
lower=original//2 if original>0 else min(1,maximum)
assert 0<=original<=maximum and 0<=lower<=maximum and lower!=original
emit('initial',requested_original=original,requested_lower=lower,max_brightness=maximum,bl_power=(bl/'bl_power').read_text().strip(),dsi_runtime=pathlib.Path('/sys/bus/platform/devices/1a94000.dsi/power/runtime_status').read_text().strip())
for operation,value in [('lower',lower),('restore',original)]:
    emit('write_start',operation=operation,requested_value=value)
    payload=(str(value)+'\n').encode();fd=None
    try:
        fd=os.open(bl/'brightness',os.O_WRONLY)
        count=os.write(fd,payload)
        os.close(fd);fd=None
    except OSError as exc:
        if fd is not None:os.close(fd)
        emit('write_end',operation=operation,requested_value=value,rc=-1,errno=exc.errno,errno_name=errno.errorcode.get(exc.errno),error=str(exc))
        persist(False);sys.exit(1)
    emit('write_end',operation=operation,requested_value=value,rc=0,errno=0,write_return_bytes=count,requested_bytes=len(payload),cached_brightness=(bl/'brightness').read_text().strip(),bl_power=(bl/'bl_power').read_text().strip(),dsi_runtime=pathlib.Path('/sys/bus/platform/devices/1a94000.dsi/power/runtime_status').read_text().strip())
    if count!=len(payload):
        emit('short_write',returned=count,expected=len(payload));persist(False);sys.exit(1)
    time.sleep(2)
emit('setter_pair_pass');persist(True)

#!/bin/sh
set -eu
python3 - <<'PY'
import datetime,errno,json,os,pathlib,sys,time
state=pathlib.Path('/root/tbx505x-display-clean-01/state/display-only-recheck-01-boot1')
boot=pathlib.Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert boot==(state/'expected-boot-id').read_text().strip()
assert json.loads((state/'pre-blank-brightness-result.json').read_text())['pass']
with (state/'user-authorized-restore40-attempted.flag').open('x') as f:f.write('User explicitly requested one additional original-value setter write\n')
bl=pathlib.Path('/sys/class/backlight/1a94000.dsi.0');value=40
assert 0<=value<=int((bl/'max_brightness').read_text())
records=[]
def emit(kind,**data):
    row={'kind':kind,'boot_id':boot,'phase':'user-authorized-extra-restore','requested_value':value,'wall_time':datetime.datetime.now().astimezone().isoformat(),'monotonic_ns':time.monotonic_ns(),**data}
    records.append(row);print(json.dumps(row),flush=True)
emit('write_start',cached_brightness=(bl/'brightness').read_text().strip(),bl_power=(bl/'bl_power').read_text().strip(),dsi_runtime=pathlib.Path('/sys/bus/platform/devices/1a94000.dsi/power/runtime_status').read_text().strip())
fd=None;rc=0
try:
    fd=os.open(bl/'brightness',os.O_WRONLY)
    count=os.write(fd,b'40\n')
    os.close(fd);fd=None
except OSError as exc:
    if fd is not None:os.close(fd)
    rc=1;emit('write_end',rc=-1,errno=exc.errno,errno_name=errno.errorcode.get(exc.errno),error=str(exc))
else:
    emit('write_end',rc=0,errno=0,write_return_bytes=count,requested_bytes=3,cached_brightness=(bl/'brightness').read_text().strip(),bl_power=(bl/'bl_power').read_text().strip(),dsi_runtime=pathlib.Path('/sys/bus/platform/devices/1a94000.dsi/power/runtime_status').read_text().strip())
    if count!=3:rc=1
with (state/'user-authorized-restore40-result.json').open('x') as f:json.dump({'pass':rc==0,'records':records},f,indent=2)
sys.exit(rc)
PY

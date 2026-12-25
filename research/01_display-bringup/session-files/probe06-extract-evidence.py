from pathlib import Path, PurePosixPath
import hashlib, json, re, tarfile
run=Path('outputs/native-stage-b-05')
archive=run/'tablet-state.tar.gz'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='38fa1bc8c3bfcba1dbd04d9d3897374db0b44982b9fe23a6650ee3fef825bdf1'
dest=run/'tablet-state-unpacked'; dest.mkdir(exist_ok=True)
assert not any(dest.iterdir()), 'nonempty extraction directory'
with tarfile.open(archive) as tf:
    for m in tf.getmembers():
        assert not PurePosixPath(m.name).is_absolute() and '..' not in PurePosixPath(m.name).parts
        assert m.isdir() or m.isfile()
    # Runtime is Python3.10: paths and regular-file/directory-only types were
    # explicitly checked above; destination is empty and has no symlink paths.
    tf.extractall(dest)
state=dest/'state/native-stage-b-05'
full=(state/'final-post-probe/dmesg.txt').read_text()
live=(run/'kernel-live.log').read_text()
traces=[s for s in full.splitlines() if 'TBX505X_TRACE:' in s]
scan=[s for s in traces if 'probe=06 ' in s]
with (run/'dmesg.txt').open('x') as f:f.write(full)
with (run/'TBX505X_TRACE-all.txt').open('x') as f:f.write('\n'.join(traces)+'\n')
with (run/'TBX505X_TRACE-scanout.txt').open('x') as f:f.write('\n'.join(scan)+'\n')
commands=[]
for line in traces:
    m=re.search(r'dsi0 seq=(\d+) end type=0x([0-9a-f]+) len=(\d+) ret=(-?\d+)',line)
    if m:commands.append(tuple(map(int, [m[1],str(int(m[2],16)),m[3],m[4]])))
metrics={'trace_lines_dmesg':len(traces),'trace_lines_live':sum('TBX505X_TRACE:' in s for s in live.splitlines()),'scanout_lines':len(scan),'imageblit_lines':sum('stage=imageblit_' in s for s in scan),'command_ends':len(commands),'commands':commands,'module_rcs':{n:(state/(n+'.rc')).read_text().strip() for n in ['ubwc_config','panel_inx_ili9881c_800p','msm-insmod']}}
metrics['raw_scanout_missing_in_live']=sum(s.split('TBX505X_TRACE:',1)[1] not in live for s in scan)
metrics['scanout_stages']={stage:sum('stage='+stage+' ' in s for s in scan) for stage in sorted(set(re.findall(r'stage=([^ ]+)', '\n'.join(scan))))}
with (run/'metrics.json').open('x') as f:json.dump(metrics,f,indent=2)
selected=[]
patterns=['stage=fbdev_alloc','stage=atomic where=tail_entry','stage=connector where=tail_entry','stage=plane where=tail_entry','stage=lm_ctl','stage=sspp','stage=dsi_video where=host_enable','stage=intf where=encoder_enable_done','stage=vblank_control','stage=intf where=before_intf_enable','stage=dsi_video where=before_intf_enable','stage=display_irq_preclear','stage=intf where=after_intf_enable','stage=intf where=flush_wait_success','stage=dsi_video where=flush_wait_success','stage=intf where=vsync_first2','stage=dsi_video where=vsync_first2','stage=intf where=vsync8','stage=dsi_video where=vsync8']
# Include two natural frame observations and control transitions, max25 raw lines.
for line in scan:
    if any(p in line for p in patterns):selected.append(line)
assert 15 <= len(selected) <= 25, len(selected)
with (run/'DECISIVE_TRACE_LINES.txt').open('x') as f:f.write('\n'.join(selected)+'\n')
print(json.dumps({k:v for k,v in metrics.items() if k!='commands'},indent=2))
print('COMMAND_FIRST_LAST',commands[:2],commands[-2:])

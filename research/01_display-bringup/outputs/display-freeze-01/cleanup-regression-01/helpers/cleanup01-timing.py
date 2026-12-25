"""Extract embedded event times separately from journal emission times."""
from pathlib import Path
import json,re,hashlib,subprocess,os
root=Path.cwd();out=root/'outputs/display-freeze-01/cleanup-regression-01'
kg=root/'outputs/display-freeze-01/known-good';clean=kg.parent/'clean-source';db=out/'frozen-object-db'
git='C:/Users/user/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/git/cmd/git.exe'
env=os.environ.copy();env['GIT_INDEX_FILE']=str(out/'clean-comparison.index')
assert not Path(env['GIT_INDEX_FILE']).exists()
def g(*args,input=None):return subprocess.check_output([git,'--git-dir='+str(db),*args],input=input,env=env)
receipt=json.loads((clean/'STATIC_RECEIPT.json').read_text())
g('read-tree',receipt['base'])
entries=[]
for path in receipt['changed_paths']:
    blob=g('hash-object','-w','--stdin',input=(clean/path).read_bytes()).decode().strip()
    entries.append('100644 '+blob+'\t'+path+'\n')
g('update-index','--index-info',input=''.join(entries).encode())
tree=g('write-tree').decode().strip();assert tree==receipt['patch_replay_exact_tree']
lines=(kg/'tablet-evidence/continuous-kernel.log').read_text().splitlines()
selectors={'host_enable':'stage=dsi_video where=host_enable','sleepout_done':'seq=208 stage=packet_result','next_panel_command':'seq=210 stage=xfer','pre_displayon_done':'seq=210 stage=packet_result','displayon_done':'seq=211 stage=packet_result','backlight_done':'seq=212 stage=packet_result','pre_intf':'stage=intf where=before_intf_enable','post_intf':'stage=intf where=after_intf_enable','vsync1':'stage=intf where=vsync_first2'}
events={}
for name,pattern in selectors.items():
    line=next(l for l in lines if pattern in l)
    events[name]={'ns':int(re.search(r' ns=(\d+)',line).group(1)),'raw':line}
line=next(l for l in lines if 'stage=video_buffer_begin' in l)
events['intf_start']={'ns':int(re.search(r'start_ns=(\d+)',line).group(1)),'raw':line}
pairs=[('sleepout_done','next_panel_command'),('sleepout_done','displayon_done'),('pre_displayon_done','displayon_done'),('displayon_done','backlight_done'),('displayon_done','intf_start'),('host_enable','intf_start'),('intf_start','vsync1')]
result={'exact_clean_tree_verified':tree,'probe12_embedded_events':events,'intervals_ms':{a+' -> '+b:(events[b]['ns']-events[a]['ns'])/1e6 for a,b in pairs},'clean_boots':'Per-command/video-enable/PLL event timestamps UNKNOWN; clean build contains no corresponding instrumentation','warning':'Journal emission times are not substituted for embedded event times. Register/sample or printk cost cannot be derived from a single boundary pair.'}
with (out/'STARTUP_TIMING_DATA.json').open('x') as f:json.dump(result,f,indent=2)
print(json.dumps({'clean_tree':tree,'intervals_ms':result['intervals_ms']},indent=2))

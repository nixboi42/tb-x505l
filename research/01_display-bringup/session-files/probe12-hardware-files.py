"""Generate guarded run-specific commands from captured identities."""
from pathlib import Path
import json,re
root=Path.cwd();run=root/'outputs/native-probe12-stock-phy';s=root/'session-files'
stage=__import__('sys').argv[1]
if stage=='reboot':
    text=(run/'pre-reboot-current.txt').read_text()
    assert 'PRE_REBOOT_READONLY_PRESERVATION_PASS' in text
    boot=re.search(r'PRE_REBOOT_CURRENT_BOOT=([0-9a-f-]{36})',text).group(1)
    t='#!/bin/sh\nset -eu\n[ "$(id -u)" = 0 ]\n[ "$(cat /proc/sys/kernel/random/boot_id)" = '+boot+' ]\ndate -Iseconds\nprintf "PROBE12_CLEAN_REBOOT_ONE_REQUEST\\n"\nsync\nreboot\n'
    with (s/'probe12-reboot-once.sh').open('x') as f:f.write(t)
    # Baseline must exclude the actual preserved pre-reboot boot, not historical ID.
    p=s/'probe12-baseline.sh';t=p.read_text().replace('<UUID>',boot).replace('Probe09 boot reused','pre-reboot boot reused');p.write_text(t)
elif stage=='deploy':
    text=(run/'fresh-baseline.txt').read_text(); assert 'FRESH_DSI_VIDEO_BASELINE_PASS' in text
    boot=re.search(r'FRESH_BOOT_ID=([0-9a-f-]{36})',text).group(1)
    digest=json.loads((run/'DEPLOYMENT_IDENTITY.json').read_text())['deployment_sha256']
    t=(s/'probe10-deploy-tablet.sh').read_text()
    for a,b in [('<UUID>',boot),('tbx505x-display-probe-10-native-09','tbx505x-display-probe-12-stock-phy'),('probe10-native09','probe12-stock-phy'),('native-stage-b-09','native-probe12-stock-phy'),('PROBE10','PROBE12'),('6d9584d518387b93fab4b138acb0efb2352e78ef03489caec6d9b299d5bc2516',digest)]:t=t.replace(a,b)
    with (s/'probe12-deploy-tablet.sh').open('x') as f:f.write(t)
    marker=(s/'probe10-marker.sh').read_text().replace('<UUID>',boot).replace('PROBE10','PROBE12').replace('STAGE_B_09','STAGE_B_PROBE12')
    with (s/'probe12-marker.sh').open('x') as f:f.write(marker)
    stability=(s/'probe10-stability.sh').read_text().replace('<UUID>',boot)
    with (s/'probe12-stability.sh').open('x') as f:f.write(stability)
else:raise SystemExit('unknown stage')
print('GUARDED_RUN_COMMANDS_READY stage='+stage)

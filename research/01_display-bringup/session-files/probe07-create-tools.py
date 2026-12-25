"""Generate reviewed legacy workflow tools for a NEW package/run, never mutate old tools."""
from pathlib import Path
root=Path.cwd();sess=root/'session-files'
for name in ['common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','logger-confirm.sh','health.sh']:
    text=(sess/('probe06-'+name)).read_text()
    text=text.replace('tbx505x-display-probe-06-native-05','tbx505x-display-probe-07-native-06')
    text=text.replace('native-stage-b-05','native-stage-b-06').replace('PROBE06','PROBE07').replace('PROBE_06','PROBE_07').replace('STAGE_B_05','STAGE_B_06')
    if name=='baseline.sh':
        text=text.replace('<UUID>','<UUID>')
        text=text.replace('Probe05 boot reused','Probe06 boot reused').replace('FRESH_SCANOUT_BASELINE','FRESH_DSI_VIDEO_BASELINE')
    if name=='package-tablet.py':
        text=text.replace('len(expected) == 11','len(expected) == 12').replace('PACKAGE_PATH_COUNT=12','PACKAGE_PATH_COUNT=13').replace('CHECKSUMS=11/11','CHECKSUMS=12/12')
    with (sess/('probe07-'+name)).open('x',newline='\n') as f:f.write(text)

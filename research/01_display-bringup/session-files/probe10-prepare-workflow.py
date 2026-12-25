"""Mechanical new-run adaptation of reviewed Probe-09 workflow files."""
from pathlib import Path
import hashlib
s=Path('session-files')
module=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/objects-probe10/msm.ko')
digest=hashlib.sha256(module.read_bytes()).hexdigest()
names=['abi.py','common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','logger-confirm.sh','health.sh','create-deployment.py','final-preserve.sh','package-build.py','analyze-evidence.py']
for name in names:
 t=(s/('probe09-'+name)).read_text()
 t=t.replace('tbx505x-display-probe-09-native-08','tbx505x-display-probe-10-native-09')
 t=t.replace('dsi-video-build-09','dsi-video-build-10').replace('objects-probe09','objects-probe10').replace('display-probe-09','display-probe-10').replace('native-stage-b-08','native-stage-b-09').replace('probe09-native08','probe10-native09')
 t=t.replace('probe09-','probe10-').replace('PROBE09','PROBE10').replace('PROBE_09','PROBE_10').replace('STAGE_B_08','STAGE_B_09')
 t=t.replace('ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29',digest)
 if name=='baseline.sh':t=t.replace('<UUID>','<UUID>').replace('Probe08 boot reused','Probe09 boot reused')
 if name=='package-build.py':
  t=t.replace("old=root/'outputs/display-probe-08'","old=root/'outputs/display-probe-09'")
  t=t.replace('INDEPENDENT_REVIEW.md','STATIC_READTHROUGH.md')
 if name=='analyze-evidence.py':
  t=t.replace('probe=09','probe=10')
 with (s/('probe10-'+name)).open('x',newline='\n') as f:f.write(t)
print('PROBE10_WORKFLOW_CREATED; MSM_SHA256='+digest)

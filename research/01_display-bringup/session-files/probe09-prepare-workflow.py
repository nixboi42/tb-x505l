"""Mechanical adaptation of previously reviewed Probe08 tools into new names."""
from pathlib import Path
import hashlib
sess=Path('session-files');module=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-09/objects-probe09/msm.ko')
digest=hashlib.sha256(module.read_bytes()).hexdigest()
names=['validate.py','abi.py','common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','logger-confirm.sh','health.sh','create-deployment.py','preserve-current.sh','verify-preservation.py','final-preserve.sh','stability.sh','retained-fb.sh']
for name in names:
 text=(sess/('probe08-'+name)).read_text()
 text=text.replace('tbx505x-display-probe-08-native-07','tbx505x-display-probe-09-native-08')
 text=text.replace('dsi-video-build-08','dsi-video-build-09').replace('objects-probe08','objects-probe09').replace('display-probe-08','display-probe-09').replace('native-stage-b-07','native-stage-b-08').replace('probe08-native07','probe09-native08')
 text=text.replace('probe08-','probe09-').replace('PROBE08','PROBE09').replace('PROBE_08','PROBE_09').replace('STAGE_B_07','STAGE_B_08')
 text=text.replace('8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17',digest)
 # References to prior evidence/current-state collection remain Probe08/native07.
 if name in ['preserve-current.sh','verify-preservation.py']:
  text=text.replace('display-probe-07-native-06','display-probe-08-native-07').replace('probe07-current-state','probe08-current-state').replace('native-stage-b-06-evidence','native-stage-b-07-evidence').replace('ddd1859b726a73e38520f57aa9ea0f5368a1a8fabaabd1f913c3b59bfe171c23','f941acf2164fe7d61882f94a378810539ab8390f24a617d76445696f81819eb7')
 if name=='baseline.sh':text=text.replace('<UUID>','<UUID>').replace('Probe07 boot reused','Probe08 boot reused')
 if name=='package-tablet.py':text=text.replace('len(expected) == 12','len(expected) == 16').replace('PACKAGE_PATH_COUNT=13; PAYLOAD_CHECKSUMS=12/12','PACKAGE_PATH_COUNT=17; PAYLOAD_CHECKSUMS=16/16')
 with (sess/('probe09-'+name)).open('x',newline='\n') as f:f.write(text)
print('PROBE09_WORKFLOW_CREATED; MSM_SHA256='+digest)

"""Bulk adaptation of reviewed Probe-07 tools into new non-overwriting names."""
from pathlib import Path
import hashlib
root=Path.cwd();sess=root/'session-files'
module=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/objects-probe08/msm.ko')
digest=hashlib.sha256(module.read_bytes()).hexdigest()
for name in ['validate.py','abi.py','common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','logger-confirm.sh','health.sh','create-deployment.py']:
 text=(sess/('probe07-'+name)).read_text()
 text=text.replace('tbx505x-display-probe-07-native-06','tbx505x-display-probe-08-native-07')
 text=text.replace('dsi-video-build-07','dsi-video-build-08').replace('display-probe-07','display-probe-08').replace('native-stage-b-06','native-stage-b-07')
 text=text.replace('probe07-','probe08-').replace('PROBE07','PROBE08').replace('PROBE_07','PROBE_08').replace('STAGE_B_06','STAGE_B_07')
 text=text.replace('d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd',digest)
 if name=='baseline.sh':
  text=text.replace('<UUID>','<UUID>').replace('Probe06 boot reused','Probe07 boot reused')
 with (sess/('probe08-'+name)).open('x',newline='\n') as f:f.write(text)
print('PROBE08_WORKFLOW_CREATED; MSM_SHA256='+digest)

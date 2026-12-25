"""Mechanical adaptation of the reviewed one-shot Probe-10 workflow."""
from pathlib import Path
import hashlib
s=Path('session-files'); out=Path('outputs/stock-phy-build-12')
module=Path('/home/user/tbx505x/session-2026-09-27/stock-phy-build-12/objects-probe12/msm.ko')
digest=hashlib.sha256(module.read_bytes()).hexdigest()
names=['validate.py','abi.py','common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','logger-confirm.sh','health.sh','create-deployment.py','final-preserve.sh']
for name in names:
    t=(s/('probe10-'+name)).read_text()
    for a,b in [('tbx505x-display-probe-10-native-09','tbx505x-display-probe-12-stock-phy'),('dsi-video-build-10','stock-phy-build-12'),('objects-probe10','objects-probe12'),('display-probe-10','display-probe-12-stock-phy'),('native-stage-b-09','native-probe12-stock-phy'),('probe10-native09','probe12-stock-phy'),('probe10-','probe12-'),('PROBE10','PROBE12'),('PROBE_10','PROBE_12'),('STAGE_B_09','STAGE_B_PROBE12'),('af9ab17a5b926031b51de637747c9b7b559c729cfda0fb28b0cb747bbe4832a7',digest)]:
        t=t.replace(a,b)
    if name=='package-tablet.py':
        t=t.replace('len(expected) == 16','len(expected) == 11').replace('PACKAGE_PATH_COUNT=17; PAYLOAD_CHECKSUMS=16/16','PACKAGE_PATH_COUNT=12; PAYLOAD_CHECKSUMS=11/11')
    with (s/('probe12-'+name)).open('x',newline='\n') as f:f.write(t)
print('REVIEWED_WORKFLOW_ADAPTED; MSM_SHA256='+digest)

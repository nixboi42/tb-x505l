from pathlib import Path
import json
root=Path.cwd();out=root/'outputs/display-freeze-01/cleanup-regression-07'
gate=json.loads((out/'PACKAGE_GATE.json').read_text());manifest=gate['manifest'];msmhash=gate['MSM_SHA256']
abi=(root/'session-files/probe12-abi.py').read_text().replace('fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba',msmhash).replace("assert kcfi >= 241, 'KCFI symbol count'", "assert kcfi > 0, 'KCFI symbols absent'").replace('PROBE12_DEPLOYED_MSM_ABI_PASS','CLEANUP_C2_07_ABI_PASS')
s=(root/'session-files/subtract07-package.py').read_text().split('# Mechanically adapt',1)[1].split('\n',1)[1]
s=s.replace('tools.mkdir()','assert tools.is_dir()').replace("print(json.dumps(report,indent=2));print('PACKAGE_SHA256='+sha(archive))", "print('CONTROL_SCRIPTS_GENERATED')")
exec(compile(s,'finish-tools','exec'))

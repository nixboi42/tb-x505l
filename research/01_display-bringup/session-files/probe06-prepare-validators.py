from pathlib import Path

session = Path('session-files')
digest = '6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853'
for name in ['validate.py', 'abi.py', 'common.sh', 'support.sh', 'companion.sh', 'preflight.sh', 'package-tablet.py', 'package.py', 'logger-confirm.sh']:
    target = session / ('probe06-' + name)
    assert not target.exists()
    text = (session / ('probe05-' + name)).read_text()
    text = text.replace('probe-05-native-04', 'probe-06-native-05').replace('native-stage-b-04', 'native-stage-b-05')
    text = text.replace('PROBE05', 'PROBE06').replace('PROBE_05', 'PROBE_06').replace('STAGE_B_04', 'STAGE_B_05')
    text = text.replace('4dcaf1372f4a61b536324534298b1691e9c3a0af03df911f4b07a0ab7bfeeb24', digest)
    text = text.replace('clock-fix-build-05/build', 'scanout-build-06/build')
    text = text.replace('assert len(expected) == 15', 'assert len(expected) == 10')
    text = text.replace('PACKAGE_PATH_COUNT=16; CHECKSUMS=15/15', 'PACKAGE_PATH_COUNT=11; CHECKSUMS=10/10')
    text = text.replace('PACKAGE_PATH_COUNT=16; PAYLOAD_CHECKSUMS=15/15', 'PACKAGE_PATH_COUNT=11; PAYLOAD_CHECKSUMS=10/10')
    with target.open('x', newline='\n') as handle:
        handle.write(text)

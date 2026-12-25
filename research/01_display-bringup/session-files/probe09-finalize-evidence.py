"""Bundle closed local Probe-09 evidence. No tablet access, build or source edits.

Adapted from probe08-finalize-evidence.py. Run from the Windows workspace's
mounted WSL path only after the result report and LOGGER_CLOSURE.md are saved.
All output names are one-shot/non-overwriting. No measured outcome is assumed.
"""
from pathlib import Path, PurePosixPath
import csv
import hashlib
import json
import re
import subprocess
import tarfile


root = Path.cwd()
run = root / 'outputs/native-stage-b-08'
build = root / 'outputs/dsi-video-build-09'
analysis = root / 'outputs/probe09-analysis'
package = root / 'outputs/display-probe-09'
package_archive = root / 'outputs/display-probe-09.tar.gz'
deployment_archive = run / 'probe09-deployment.tar.gz'
archive = root / 'outputs/native-stage-b-08-evidence.tar.gz'
inventory = run / 'EVIDENCE_SHA256SUMS'
source_receipt = run / 'PARENT_AND_FINAL_SOURCE_VERIFICATION.json'
archive_receipt = run / 'FINAL_ARCHIVE_VERIFICATION.json'
sidecar = Path(str(archive) + '.sha256')


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def sha_stream(stream):
    digest = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        digest.update(block)
    return digest.hexdigest()


def safe_relative(name):
    path = PurePosixPath(name)
    assert name and not path.is_absolute() and '..' not in path.parts, name
    assert '\\' not in name and ':' not in name, name
    return path


def checksum_manifest(path, base):
    checked = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split('  ', 1)
        assert re.fullmatch(r'[0-9a-f]{64}', digest), path
        safe_relative(name)
        assert name not in checked, name
        assert sha(base / name) == digest, name
        checked[name] = digest
    assert checked, path
    return checked


# Check every one-shot output before creating even the first receipt.
for target in (source_receipt, inventory, archive, sidecar, archive_receipt):
    assert not target.exists(), f'Non-overwriting output already exists: {target}'
for required in (
    run / 'LOGGER_CLOSURE.md', run / 'NATIVE_STAGE_B_08_RESULT.md',
    run / 'metrics-final.json', run / 'SCREEN_OBSERVATION.md',
    build / 'package-identities.json', build / 'INDEPENDENT_REVIEW.md',
    build / 'instrumented-source.sha256', build / 'STATIC_SAFETY_REVIEW.md',
    package_archive, deployment_archive, run / 'deployment/TOOLS.sha256',
):
    assert required.is_file(), f'Missing final evidence: {required}'
closure = (run / 'LOGGER_CLOSURE.md').read_text()
assert re.search(r'\bclosed\b', closure, re.I), 'Logger closure must explicitly record closed files'

parents = {
    'outputs/display-probe-08/payload/modules/msm.ko': '8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17',
    'outputs/display-probe-08.tar.gz': '47cc9c8cf811f68a5649f8d69d5dde1ca3a313304acbaa3f1122a142cb57d1bb',
    'outputs/native-stage-b-07-evidence.tar.gz': 'f941acf2164fe7d61882f94a378810539ab8390f24a617d76445696f81819eb7',
    'outputs/display-probe-07/payload/modules/msm.ko': 'd0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd',
    'outputs/display-probe-07.tar.gz': '7ba23c76da712496b03c538b63cdf3e99f44293082725394ecceb82ac91bedd6',
    'outputs/native-stage-b-06-evidence.tar.gz': 'ddd1859b726a73e38520f57aa9ea0f5368a1a8fabaabd1f913c3b59bfe171c23',
    'outputs/display-probe-06/payload/modules/msm.ko': '6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853',
    'outputs/native-stage-b-05-evidence-reviewed.tar.gz': 'bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669',
    'outputs/native-stage-b-04-evidence.tar.gz': '12ae6d22008847239f3a65294af0d2ec3634529be52ce29004f92237255fd9fc',
    'outputs/native-stage-b-03-evidence.tar.gz': '3374baed7f19b23d7c1d2f5af66ecce700cdea36e5f06df4c0945247c1c7e8e3',
}
for name, expected in parents.items():
    assert sha(root / name) == expected, name

base = Path('/home/user/tbx505x/session-2026-09-27')
branch = base / 'dsi-video-build-09'
source = branch / 'source'
config = branch / 'build/.config'
parent = base / 'dsi-video-build-08'
config_sha = '64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
assert sha(config) == sha(parent / 'build/.config') == config_sha
assert sha(parent / 'objects-probe08/msm.ko') == parents['outputs/display-probe-08/payload/modules/msm.ko']
parent_patch = subprocess.check_output(['git', 'diff', '--binary'], cwd=parent / 'source')
parent_patch_sha = hashlib.sha256(parent_patch).hexdigest()
assert parent_patch_sha == '298e59289ac3df8081a1d4cf931fc36d76198067813299f5819ecf35be884ce3'
source_head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=source).decode().strip()
assert source_head == '57ea9b913b941efb86215f9997e13c8ad7172986'
actual_patch = subprocess.check_output(['git', 'diff', '--binary'], cwd=source)
assert hashlib.sha256(actual_patch).hexdigest() == sha(build / 'full-tracked.patch')
checked_source = checksum_manifest(build / 'instrumented-source.sha256', source)

# Independent review covers exact staged bytes, not just a verbal verdict.
review_text = (build / 'INDEPENDENT_REVIEW.md').read_text()
assert 'PASS' in review_text and 'TRACE_ONLY' in review_text
reviewed = dict(re.findall(r'\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`\s*\|', review_text))
assert reviewed, 'Independent review has no exact reviewed-file checksum table'
reviewed_source = {}
for name, digest in reviewed.items():
    safe_relative(name)
    source_name = 'drivers/gpu/drm/msm/' + name
    assert checked_source.get(source_name) == digest, name
    assert sha(build / 'source-files' / name) == digest, name
    assert sha(source / source_name) == digest, name
    reviewed_source[name] = digest
assert set(checked_source) == {'drivers/gpu/drm/msm/' + name for name in reviewed_source}
audit_text = (build / 'STATIC_SAFETY_REVIEW.md').read_text()
assert 'STATIC_TRACE_ONLY_PASS' in audit_text
assert sha(build / 'probe09-only.patch') in audit_text, 'Patch no longer matches side-effect audit'

# New identities come only from the finished package's recorded exact hashes.
identities = json.loads((build / 'package-identities.json').read_text())
for key in ('MSM_SHA256', 'PACKAGE_SHA256', 'MANIFEST_SHA256'):
    assert re.fullmatch(r'[0-9a-f]{64}', identities[key]), key
assert sha(package_archive) == identities['PACKAGE_SHA256']
assert sha(package / 'payload/modules/msm.ko') == identities['MSM_SHA256']
assert sha(branch / 'objects-probe09/msm.ko') == identities['MSM_SHA256']
assert sha(package / 'SHA256SUMS') == identities['MANIFEST_SHA256']
package_checked = checksum_manifest(package / 'SHA256SUMS', package)
assert len(package_checked) == identities['MANIFEST_ENTRIES']
assert len([p for p in package.rglob('*') if p.is_file()]) == identities['PACKAGE_FILES']
with (package / 'PAYLOAD_MANIFEST.tsv').open(newline='') as stream:
    payload = list(csv.DictReader(stream, delimiter='\t'))
assert len(payload) == 4
for row in payload:
    safe_relative(row['path'])
    path = package / row['path']
    assert sha(path) == row['sha256'] and path.stat().st_size == int(row['bytes']), row['path']
    assert row['mode'] == '0644', row['path']
companions = {
    'payload/dtb/sdm429-lenovo-tbx505x.dtb': '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d',
    'payload/modules/ubwc_config.ko': '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953',
    'payload/modules/panel-inx-ili9881c-800p.ko': '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6',
}
for name, digest in companions.items():
    assert sha(package / name) == digest, name
    assert sha(root / 'outputs/display-probe-08' / name) == digest, name
assert not any(p.name in ('Image', 'boot.img') for p in package.rglob('*'))
checksum_manifest(run / 'deployment/TOOLS.sha256', run / 'deployment')

# Outcomes and sample counts are dynamic. Rejection/failure is valid evidence.
metrics = json.loads((run / 'metrics-final.json').read_text())
assert isinstance(metrics, dict)
if 'msm_sha256' in metrics:
    assert metrics['msm_sha256'] == identities['MSM_SHA256']
attempts = None
attempt_receipt = run / 'msm-once.txt'
if attempt_receipt.is_file():
    text = attempt_receipt.read_text()
    starts = re.findall(r'^.*START ONE exact-path insmod .*msm\.ko.*$', text, re.M)
    ends = re.findall(r'^.*END ONE exact-path insmod msm rc=([0-9]+).*$', text, re.M)
    if starts or ends:
        assert len(starts) == len(ends) == 1, 'Not exactly one recorded native MSM insertion'
        attempts = {'start_events': len(starts), 'end_events': len(ends), 'rc': ends[0]}

with source_receipt.open('x', newline='\n') as stream:
    json.dump({
        'parent_artifacts': parents,
        'probe08_source_patch_sha256': parent_patch_sha,
        'probe09_source_files_verified': checked_source,
        'independent_review_source_sha256': reviewed_source,
        'probe09_tracked_patch_sha256': hashlib.sha256(actual_patch).hexdigest(),
        'config_sha256': config_sha, 'source_head': source_head,
        'package_identities': identities, 'companions': companions,
        'native_msm_attempt_receipt': attempts,
        'source_identity': 'RELATED_SOURCE', 'verdict': 'PASS',
    }, stream, indent=2)
    stream.write('\n')

entries = []
for path in sorted(run.rglob('*')):
    assert not path.is_symlink(), path
    if not path.is_file():
        continue
    relative = path.relative_to(run)
    # Deployment payload is preserved inside the exact deployment archive;
    # separately preserve actual deployed tools/manifest below, avoiding copies.
    if relative.parts[0] == 'deployment' or path == deployment_archive:
        continue
    if path.name.startswith('EVIDENCE_SHA256SUMS') or path == archive_receipt:
        continue
    entries.append((path, 'native-stage-b-08/' + relative.as_posix()))
for directory, prefix in ((build, 'dsi-video-build-09'), (analysis, 'probe09-analysis')):
    for path in sorted(directory.rglob('*')):
        assert not path.is_symlink(), path
        if path.is_file():
            entries.append((path, prefix + '/' + path.relative_to(directory).as_posix()))
entries.extend(((package_archive, 'display-probe-09.tar.gz'),
                (deployment_archive, 'probe09-deployment.tar.gz')))
for path in sorted((run / 'deployment/tools').iterdir()):
    assert path.is_file() and not path.is_symlink(), path
    entries.append((path, 'deployment-tools/' + path.name))
entries.append((run / 'deployment/TOOLS.sha256', 'deployment-tools/TOOLS.sha256'))
for path in sorted((root / 'session-files').glob('probe09-*')):
    assert not path.is_symlink(), path
    if path.is_file():
        entries.append((path, 'session-files/' + path.name))
entries.append((root / 'session-files/host-probe03.py', 'session-files/host-probe03.py'))
entries.append((config, 'dsi-video-build-09/build-config.config'))
symvers = branch / 'build/Module.symvers'
assert symvers.is_file(), 'Actual build Module.symvers must be preserved'
entries.append((symvers, 'dsi-video-build-09/Module.symvers'))
assert len({name for _, name in entries}) == len(entries)
for _, name in entries:
    safe_relative(name)
digests = {name: sha(path) for path, name in entries}
with inventory.open('x', newline='\n') as stream:
    stream.write('\n'.join(digests[name] + '  ' + name for _, name in entries) + '\n')
entries.append((inventory, 'EVIDENCE_SHA256SUMS'))
digests['EVIDENCE_SHA256SUMS'] = sha(inventory)


def norm(info):
    info.uid = info.gid = 0
    info.uname = info.gname = 'root'
    info.mode = 0o644
    return info


# Exclusive file creation prevents silently replacing an existing archive.
with archive.open('xb') as output:
    with tarfile.open(fileobj=output, mode='w:gz') as bundle:
        for path, name in entries:
            assert sha(path) == digests[name], f'Evidence changed before bundling: {name}'
            bundle.add(path, arcname=name, recursive=False, filter=norm)
digest = sha(archive)
with sidecar.open('x', newline='\n') as stream:
    stream.write(digest + '  ' + archive.name + '\n')
with tarfile.open(archive) as bundle:
    members = bundle.getmembers()
    assert len(members) == len(digests)
    actual = {member.name: member for member in members}
    assert set(actual) == set(digests)
    for name, expected in digests.items():
        member = actual[name]
        assert member.isfile() and not member.issym() and not member.islnk(), name
        with bundle.extractfile(member) as stream:
            assert sha_stream(stream) == expected, name
for path, name in entries:
    assert sha(path) == digests[name], f'Evidence changed while bundling: {name}'
receipt = {
    'evidence_sha256': digest, 'evidence_files': len(entries),
    'all_embedded_checksums': 'PASS', 'input_files_unchanged_during_bundle': 'PASS',
    'parent_artifacts_unchanged': 'PASS', 'probe09_source_unchanged_after_build': 'PASS',
    'independent_review_exact_bytes': 'PASS', 'package_identities': identities,
    'native_msm_attempt_receipt': attempts,
    'metrics_sha256': sha(run / 'metrics-final.json'),
    'result_report_sha256': sha(run / 'NATIVE_STAGE_B_08_RESULT.md'),
    'logger_closure_sha256': sha(run / 'LOGGER_CLOSURE.md'),
    'verdict': 'EVIDENCE_ARCHIVE_VERIFY_PASS',
}
with archive_receipt.open('x', newline='\n') as stream:
    json.dump(receipt, stream, indent=2)
    stream.write('\n')
print(json.dumps(receipt, indent=2))

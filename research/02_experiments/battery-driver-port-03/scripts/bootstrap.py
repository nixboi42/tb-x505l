import hashlib, json, pathlib, shutil, subprocess

R = pathlib.Path(__file__).resolve().parents[1]
A = R.parent / 'battery-driver-port-02'
W_A = pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
W = W_A.parent / 'battery-phase-b-smb5-src'
B = W_A.parent / 'battery-phase-b-smb5-build'
BASE = '01f7dc33ca2bf17ac10bcff47a21b64ee50a8d41'

def git(p, *args):
    return subprocess.check_output(['git', '-C', str(p), *args])

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

for name in ('raw', 'build', 'patches', 'source', 'staging', 'tests'):
    (R / name).mkdir(parents=True, exist_ok=True)
assert not W.exists(), 'Refusing to overwrite existing worktree'
assert not B.exists(), 'Refusing to overwrite existing build'
assert git(W_A, 'rev-parse', 'HEAD').decode().strip() == BASE
before = git(W_A, 'status', '--porcelain=v1')
delta = git(W_A, 'diff', '--binary', 'HEAD')
for line in (A / 'SOURCE_SHA256SUMS').read_text().splitlines():
    digest, rel = line.split('  ', 1)
    assert sha(W_A / rel) == digest, rel
assert sha(A / 'SOURCE_SHA256SUMS') == '18c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84'
patch = A / 'patches/0001-qcom-battery-phase-a-common.patch'
assert sha(patch) == '3a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5'
subprocess.run(['git', '-C', str(W_A), 'worktree', 'add', '-b', 'codex/battery-phase-b-smb5', str(W), BASE], check=True)
assert git(W, 'status', '--porcelain=v1') == b''
subprocess.run(['git', '-C', str(W), 'apply', '--check', str(patch)], check=True)
subprocess.run(['git', '-C', str(W), 'apply', str(patch)], check=True)
for line in (A / 'SOURCE_SHA256SUMS').read_text().splitlines():
    digest, rel = line.split('  ', 1)
    assert sha(W / rel) == digest, rel
git(W, 'add', 'drivers/power/supply', 'include/linux/qcom-battery-data.h',
    'include/linux/qcom-battery-pm.h', 'include/linux/qcom-battery-sdam.h', 'include/linux/qcom-battery-voter.h')
git(W, '-c', 'user.name=Codex', '-c', 'user.email=codex@local', 'commit', '-m', 'Preserve verified completed Phase-A battery framework baseline')
assert git(W, 'status', '--porcelain=v1') == b''
assert git(W_A, 'status', '--porcelain=v1') == before
assert git(W_A, 'diff', '--binary', 'HEAD') == delta
shutil.copyfile(patch, R / 'patches' / patch.name)
B.mkdir()
for name in ('.config', 'Module.symvers', 'vmlinux'):
    shutil.copyfile(W_A.parent / 'battery-phase-a-build' / name, B / name)
shutil.copyfile(B / '.config', R / 'build/phase-a-baseline.config')
record = dict(worktree=str(W), build=str(B), branch='codex/battery-phase-b-smb5',
              accepted_baseline=BASE, phase_a_baseline_commit=git(W, 'rev-parse', 'HEAD').decode().strip(),
              phase_a_baseline_tree=git(W, 'rev-parse', 'HEAD^{tree}').decode().strip(),
              phase_a_manifest_sha256=sha(A / 'SOURCE_SHA256SUMS'), phase_a_patch_sha256=sha(patch),
              initial_status='', before_phase_b_status='', phase_a_unchanged=True,
              phase_a_status=before.decode(), phase_a_diff_sha256=hashlib.sha256(delta).hexdigest(),
              copied_build_inputs={n:sha(B / n) for n in ('.config','Module.symvers','vmlinux')})
(R / 'raw/worktree-identity.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))

import hashlib, json, pathlib, subprocess, shutil
R = pathlib.Path('/mnt/c/Users/user/Documents/ChatGPT/tablet/outputs/battery-driver-port-02')
S = pathlib.Path('/home/user/tbx505x/src/msm89x7-linux')
W = pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
def git(p, *args):
    return subprocess.check_output(['git', '-C', str(p), *args])
head = git(S, 'rev-parse', 'HEAD').decode().strip()
assert head == '57ea9b913b941efb86215f9997e13c8ad7172986'
status = git(S, 'status', '--porcelain=v1').decode()
diff = git(S, 'diff', '--binary', 'HEAD')
(R/'raw/permanent-initial-status.txt').write_text(status)
(R/'raw/accepted-working-tree.patch').write_bytes(diff)
untracked = git(S, 'ls-files', '--others', '--exclude-standard').decode().splitlines()
assert untracked == ['drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c'], untracked
if W.exists():
    raise RuntimeError('Refusing to overwrite existing worktree')
W.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(['git', '-C', str(S), 'worktree', 'add', '-b', 'codex/battery-phase-a', str(W), head], check=True)
(R/'raw/worktree-initial-status.txt').write_bytes(git(W, 'status', '--porcelain=v1'))
subprocess.run(['git', '-C', str(W), 'apply', str(R/'raw/accepted-working-tree.patch')], check=True)
for rel in untracked:
    shutil.copyfile(S/rel, W/rel)
git(W, 'add', '--all')
git(W, '-c', 'user.name=Codex', '-c', 'user.email=codex@local', 'commit', '-m', 'Preserve accepted current kernel source baseline for isolated battery Phase A')
record = dict(original_head=head, original_tree=git(S, 'rev-parse', 'HEAD^{tree}').decode().strip(),
              accepted_baseline_commit=git(W, 'rev-parse', 'HEAD').decode().strip(),
              accepted_baseline_tree=git(W, 'rev-parse', 'HEAD^{tree}').decode().strip(),
              permanent_initial_status=status, permanent_diff_sha256=hashlib.sha256(diff).hexdigest(),
              worktree=str(W), initial_worktree_status='', branch='codex/battery-phase-a',
              untracked_sha256={p:hashlib.sha256((S/p).read_bytes()).hexdigest() for p in untracked})
(R/'raw/base-identity.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))

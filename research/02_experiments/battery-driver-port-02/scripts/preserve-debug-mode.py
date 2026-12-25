import pathlib
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src/drivers/power/supply/qcom-battery-common/voter.c')
t=W.read_text();old='debugfs_create_file("force_active",\n\t\t\t\t0644'
if old in t:
    W.write_text(t.replace(old,'debugfs_create_file("force_active",\n\t\t\t\t0444'))
else:
    assert 'debugfs_create_file("force_active",\n\t\t\t\t0444' in t
print('Retained original donor force_active file mode 0444.')

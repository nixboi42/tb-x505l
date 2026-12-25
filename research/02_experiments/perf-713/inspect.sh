set -eu
src=$(readlink -f ~/perf713.DF5mFx/control/source)
cd "$src"
ls -al .git; ls -l drivers/gpu/drm/msm/dsi/phy/*12*; grep -i 'inx\|tbx' drivers/gpu/drm/panel/{Makefile,Kconfig} | tail -15
find /home/user /usr /opt -type f \( -name pahole -o -name 'tbx505x_qg_ro.c' \) 2>/dev/null | head -20
cat /etc/os-release | head -3
apt-cache policy pahole libbpf-dev
df -h /; nproc; cat /proc/meminfo | head -2; command -v ccache || :; ls /usr/bin/*pahole*; ls -la ~/tbx505x/worktrees/battery-telemetry-src

cd ~/perf713-series
printf 'control output\n'
ls -lh control 2>/dev/null | tail -20
printf 'images\n'
ls -lh build-control/arch/arm64/boot/Image build-control/vmlinux build-control/Module.symvers build-control/System.map 2>/dev/null || :
printf 'module count\n'
find build-control -name '*.ko' | wc -l
printf 'last log\n'
tail -18 /mnt/c/Users/user/Documents/Codex/tablet/outputs/perf-713/control-build.log
printf 'disk\n'
df -h /mnt/c

cd ~/perf713-series
du -h --max-depth=1 src | sort -rh | head -18
find src -size +100M -printf '%s %p\n' | head -12
ls -l src/scripts/Makefile.modinst; ls -la src | tail -12

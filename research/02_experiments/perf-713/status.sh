cd ~/perf713-series
date; ls; ls -l */live.diff; cat control/live.diff; du -sh build-*; df -h /mnt/c; ps -eo etime,comm | grep -E 'clang|tar|make|ld.lld|pahole' | tail -10; ls -lad src/.git || :

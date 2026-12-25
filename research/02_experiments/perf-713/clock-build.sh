date
ps -eo pid,ppid,pgid,etime,pcpu,comm,args | grep -E 'bash build-one|clang-22 |make -C /home/user/perf713-series/src' | cut -c1-175 | head -12
df -h /mnt/c; du -sh ~/perf713-series/build-control; cat /proc/loadavg; cat /proc/meminfo | head -3; grep -m1 'model name' /proc/cpuinfo; ls /home/user/perf713-series/src/scripts/*depmod*

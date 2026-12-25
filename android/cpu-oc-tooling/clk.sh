C=/sys/devices/system/cpu/cpu0/cpufreq; O=$(cat $C/scaling_governor); echo userspace > $C/scaling_governor
for f in 1958400 2304000 1958400 2304000; do echo $f > $C/scaling_setspeed; sleep 0.3
 simpleperf stat -e cpu-cycles:u,task-clock taskset 8 sh -c 'i=0; while [ $i -lt 1500000 ]; do i=$((i+1)); done' 2>&1 | grep -E "cycles|task-clock" | tr -s ' ' | tr '\n' ' '; echo " set $f"; done
echo $O > $C/scaling_governor
cd /sys/kernel/debug/clk; ls gpll3_clk_src gfx3d_clk_src gcc_oxili_gfx3d_clk | tr '\n' ' '; echo; cat gpll3_clk_src/print 2>/dev/null; cat gcc_oxili_gfx3d_clk/measure
cat /sys/class/kgsl/kgsl-3d0/gpu_available_frequencies

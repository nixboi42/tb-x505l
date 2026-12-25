uname -r; uptime; cat /proc/device-tree/model; echo
cd /sys/devices/system/cpu/cpu0/cpufreq; echo avail $(cat scaling_available_frequencies) max $(cat scaling_max_freq) gov $(cat scaling_governor); cat stats/time_in_state | tr '\n' ';'; echo
dmesg | grep -iE "cpr|apc_corner|speed.?bin|a53ss|clock-cpu|cpu-clock|mem_acc" | cut -c1-260 | head -70
ls /sys/kernel/debug/clk | grep -iE "a53|cci|cpu"; for c in a53ssmux_c1 a53ssmux_pwr a53ss_c1_pll a53_c1_clk; do [ -d /sys/kernel/debug/clk/$c ] && echo $c $(cat /sys/kernel/debug/clk/$c/rate) meas $(cat /sys/kernel/debug/clk/$c/measure 2>/dev/null); done
for r in /sys/kernel/debug/regulator/*apc_corner /sys/kernel/debug/regulator/*s5; do echo $r $(ls $r); echo V $(cat $r/voltage); done; ls /sys/kernel/debug | grep -i cpr; ls /sys/kernel/debug/*cpr* 2>/dev/null
ls /sys/module/msm_thermal/parameters 2>/dev/null; for z in /sys/class/thermal/thermal_zone*; do case $(cat $z/type) in *step*|*max*) echo $(cat $z/type): $(for t in $z/trip_point_*_temp; do cat $t; done);; esac; done

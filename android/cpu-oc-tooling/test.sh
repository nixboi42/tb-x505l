# runs on the tablet as root: test.sh SECONDS
S=${1:-45}; C=/sys/devices/system/cpu/cpu0/cpufreq; R=/sys/kernel/debug/cpr-regulator/apc_corner
echo "$(uname -r) up $(cut -d' ' -f1 /proc/uptime)s levels $(cat $C/scaling_available_frequencies)"
T=$(cat $C/cpuinfo_max_freq); echo $T > $C/scaling_max_freq; OLD=$(cat $C/scaling_min_freq); echo $T > $C/scaling_min_freq
echo "asked $T reported $(cat $C/scaling_cur_freq)"
simpleperf stat --cpu 2 -e cpu-cycles --duration 2 taskset 4 sh -c 'while :; do :; done' 2>&1 | grep -E "cycles|time" &
sleep 3; kill %1 2>/dev/null; pkill -f 'while :; do :; done'
D=/data/local/tmp/oc; mkdir -p $D; head -c 12000000 /dev/urandom > $D/r; cat /system/lib64/libhwui.so /system/lib64/libart*.so /system/framework/framework.jar 2>/dev/null | head -c 12000000 >> $D/r
cp $D/r /dev/ocr 2>/dev/null; F=/dev/ocr; [ -s $F ] || F=$D/r; H=$(sha256sum < $F); G=$(gzip -1 < $F | sha256sum)
END=$(($(date +%s)+S)); echo 0 > $D/bad; : > $D/n
for c in 1 2 4 8; do (n=0; while [ $(date +%s) -lt $END ]; do
 [ "$(taskset $c sha256sum < $F)" = "$H" ] || echo "BAD sha cpu $c" >> $D/bad
 [ "$(taskset $c gzip -1 < $F | sha256sum)" = "$G" ] || echo "BAD gzip cpu $c" >> $D/bad
 n=$((n+1)); done; echo $n >> $D/n) & done
while [ $(date +%s) -lt $END ]; do sleep 8; m=0; for z in /sys/class/thermal/thermal_zone*; do case $(cat $z/type) in *cpu*usr) t=$(cat $z/temp); [ $t -gt $m ] && m=$t;; esac; done
 echo "t-$((END-$(date +%s))) cpu ${m} now $(cat $C/scaling_cur_freq) max $(cat $C/scaling_max_freq) $(head -1 $R/debug_info) ceil $(cat $R/cpr_ceiling) online $(cat /sys/devices/system/cpu/online)"; done
wait; echo "rounds $(cat $D/n | tr '\n' ' ') errors: $(cat $D/bad | tr '\n' ' ')"
echo $OLD > $C/scaling_min_freq; rm -rf $D /dev/ocr
dmesg | grep -iE "corner=6|ceiling|floor override|adjusted quotient\[|speed bin|Oops|BUG:|panic|SError|a53ss|mdss.*(err|fail|underrun|underflow)" | cut -c1-200 | tail -30
dumpsys SurfaceFlinger | grep -iE "VSYNC period|refresh-rate|fps" | head -4; cat /sys/class/graphics/fb0/modes; echo "pclk $(cat /sys/kernel/debug/clk/pclk0_clk_src/rate)"

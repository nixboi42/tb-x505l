# random speed changes under load with checksum verification: hop.sh SECONDS
C=/sys/devices/system/cpu/cpu0/cpufreq; F=/dev/ocr; head -c 3000000 /dev/urandom > $F; H=$(sha256sum < $F); T=$(cat $C/cpuinfo_max_freq); END=$(($(date +%s)+$1)); : > /data/local/tmp/hb
for c in 1 2 4 8; do (n=0; while [ $(date +%s) -lt $END ]; do [ "$(taskset $c sha256sum < $F)" = "$H" ] || echo BAD >> /data/local/tmp/hb; n=$((n+1)); done; echo "cpu$c $n") & done
O=$(cat $C/scaling_governor); echo userspace > $C/scaling_governor; k=0; while [ $(date +%s) -lt $END ]; do for f in $T 1305600 $T 1708800 $T 1958400 1497600 $T; do echo $f > $C/scaling_setspeed; sleep 0.0$((RANDOM%4)); k=$((k+1)); done; done
echo $O > $C/scaling_governor; wait; echo "speed changes $k, errors $(wc -l < /data/local/tmp/hb), governor $(cat $C/scaling_governor)"; rm $F; dmesg | grep -iE "Oops|BUG:|SError|Internal error|cpr.*(fail|error)|segfault|tombstone" | tail -5; ls -t /data/tombstones | head -3

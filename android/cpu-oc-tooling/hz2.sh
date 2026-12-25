input keyevent 223; sleep 2; input keyevent 224; sleep 1; wm dismiss-keyguard; sleep 1
(for i in 1 2 3 4 5 6 7 8; do input swipe 400 900 400 300 300; input swipe 400 300 400 900 300; done) & sleep 1
V=/sys/class/graphics/fb0/vsync_event; i=0; while [ $i -lt 1500 ]; do i=$((i+1)); read x < $V; echo $x; done | uniq > /data/local/tmp/v; wait
awk -F= '{t=$2; if(p&&t>p){d=(t-p)/1e6; if(d>5&&d<25){s+=d;n++}} p=t} END{if(n)printf "hardware vsync: %d intervals, mean %.3f ms = %.2f Hz\n",n,s/n,1000*n/s; else print "no intervals",NR}' /data/local/tmp/v
echo "pclk $(cat /sys/kernel/debug/clk/pclk0_clk_src/rate) modes $(cat /sys/class/graphics/fb0/modes)"; dmesg | grep -iE "underrun|underflow|ack_err" | tail -4

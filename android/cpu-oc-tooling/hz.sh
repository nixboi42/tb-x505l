# real refresh from the display hardware's own vsync timestamps (screen must be busy)
V=/sys/class/graphics/fb0/vsync_event
m(){ (for i in 1 2 3 4 5 6; do input swipe 400 900 400 300 250; input swipe 400 300 400 900 250; done) & sleep 1
 a=$(cat $V); I0=$(grep -iE "mdss|MDSS" /proc/interrupts | head -1); sleep 3; b=$(cat $V); echo "$1 vsync_event $a -> $b"; 
 dumpsys SurfaceFlinger --latency 2>/dev/null | head -1; wait
 echo "pclk $(cat /sys/kernel/debug/clk/pclk0_clk_src/rate) byte $(cat /sys/kernel/debug/clk/byte0_clk_src/rate) vco $(cat /sys/kernel/debug/clk/dsi0pll_vco_clk_12nm/rate)"; }
input keyevent 224; wm dismiss-keyguard; sleep 1; m before
input keyevent 223; sleep 3; input keyevent 224; sleep 2; wm dismiss-keyguard; m after-screen-off-on
dmesg | grep -iE "mdss|dsi" | tail -8 | cut -c1-160

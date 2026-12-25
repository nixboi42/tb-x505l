cd /data/tombstones; for t in tombstone_0[3-9]; do echo "$t $(stat -c %y $t | cut -c1-19) $(grep -m1 '^pid' $t | grep -oE 'name.*') $(grep -m1 '^signal' $t | cut -c1-80) $(grep -A2 -m1 '^backtrace' $t | grep -oE 'pc [0-9a-f]+ .{0,70}' | head -1)"; done; date
K=/sys/class/kgsl/kgsl-3d0; C=/sys/kernel/debug/clk; input keyevent 224
for x in force_clk_on force_bus_on force_rail_on force_no_nap; do eval o_$x=$(cat $K/$x); echo 1 > $K/$x; done; sleep 1
m(){ echo "$1: rate $(cat $C/gfx3d_clk_src/rate) parent $(cat $C/gfx3d_clk_src/parent) measured $(cat $C/gcc_oxili_gfx3d_clk/measure) $(cat $C/gpll3_clk_src/print | grep -E 'MODE|L_VAL|ALPHA_VAL_U|USER' | tr -s ' ' | tr '\n' ' ')"; cat $C/gfx3d_clk_src/print | tr -s ' ' | tr '\n' ' '; echo; }
R=$(cat $C/gfx3d_clk_src/rate); m start; for f in 375000000 450000000; do echo $f > $C/gfx3d_clk_src/rate; sleep 1; m "asked $f"; done
echo $R > $C/gfx3d_clk_src/rate; sleep 1; m restored
for x in force_clk_on force_bus_on force_rail_on force_no_nap; do eval echo \$o_$x \> $K/$x | sh; done
dmesg | grep -iE "kgsl|adreno|oxili|clk.*(stuck|fail)" | tail -4

# Per-command OPP transition and hidden rate excursion

## Actual source operations versus measured effects

Deployed 6G cleanup calls dev_pm_opp_set_rate(dev,0) before releasing esc/pixel/byte clock references and PM. It ignores the int result. This happens after packet1 completion before packet2 entry by the synchronous manager source flow; no restore trace timestamps it or proves the vote removal succeeded.

RELATED_SOURCE `_disable_opp_table`: if enabled and nonempty table, remove bandwidth vote if configured, disable OPP regulator if present, drop local performance level and required-opps; mark enabled=false. It **does not set a zero clock rate, change parent, or disable a clock**. Reviewed DSI DT has125/187.5MHz OPP ceilings requiring RPM performance levels0x80/0x100 (SVS/NOM), no bandwidth entries. DSI power domain uses SDM439 VDDCX. Domain vote aggregation means removing the DSI vote need not collapse the actual shared rail; VCCA PM8953 L3 is a distinct regulator. No measured bandwidth, rail, or parent drop may be claimed.

Next byte request can re-enable OPP and program clocks because `_set_opp` same-OPP early return requires `enabled=true`. This boolean does not track the independently nested clock-enable references. Baseline power-on still holds refs across per-command cleanup.

## Pure source arithmetic model

Reproducible script `clock-rate-model.py`; [output](offline-rate-model.json). Not a kernel execution or physical measurement. Assumptions: inspected byte2/fixed-factor/CCF/OPP behavior matches live built-ins, expected DSI0 parents, fixed custom topology, no external competing rate request during first two commands. Exact custom PLL source is known; exact live stock implementation identity remains RELATED_SOURCE.

1. Custom VCO has19.2MHz reference and quarter multiplier steps:4.8MHz. Pixel=VCO/24, byte=VCO/32; both propagate parent rate changes.
2. Byte original target53,534,250Hz asks parent fixed-factor to round VCO1,713,096,000Hz →1,713,600,000Hz → byte parent53,550,000Hz.
3. `clk_byte2_determine_rate`: HID=ceil(2×53,550,000 /53,534,250)−1 =2, hence /1.5 and **rounded byte target35,700,000Hz**, not53.55MHz. Slight upward parent quantization crosses the ceil boundary.
4. OPP picks125MHz ceiling (SVS vote) but deliberately passes the finer rounded35.7MHz to clk_set_rate, not125MHz. Re-rounding35.7MHz requests VCO1,142,400,000Hz and HID1 (/1). Pixel sibling parent becomes47,600,000Hz.
5. Subsequent explicit pixel request71,379,000Hz selects viable1:1 ratio, rounds VCO to1,713,600,000Hz, pixel71,400,000Hz; byte sibling then recalculates53,550,000Hz with HID1.
6. OPP `current_rate_single_clk` nevertheless stores **35.7MHz requested to its clock**, not actual byte after sibling pixel retune. Power-on leaves that OPP enabled; packet1 can see same rounded35.7MHz/stored rate/same OPP and early-return. Pixel71.4 already matches its rounded target, so CCF can skip its provider. Fits packet1 no warnings.
7. Packet1 restore OPP0 can set enabled=false. Packet2 then cannot take same-OPP early return. Byte set35.7 forces the shared parent down, invokes sibling pixel RCG, then direct pixel restores parent up and invokes pixel RCG again. **Exactly the two recorded warning stack origins.**

Warning register dumps contain x22=0x2d65180 then0x4417a40, numerically47,600,000 then71,400,000. This corroborates the model but variable binding to rate in exact live provider disassembly was not proven; register dumps are not measured clock rates. Do not promote this to a captured transient or exact live OPP bookkeeping value.

An additional concern: custom VCO set_rate writes PLL programming and stores cached rate, but does not poll lock afterward. Its prepare polls only when not already pll_on. If baseline refs remain, per-command enable need not call prepare; thus no fresh lock guarantee after a running PLL retune. That connects CLOCK and PHY_STATE hypotheses without changing PHY constants.

## Rate-already-correct and keep-enabled proposals

Driver does call the same rate APIs again. CCF already skips if **rounded target** equals current rate. Pixel current71.4 may be skipped at packet1; at packet2 byte OPP can first change its shared parent, requiring pixel restoration. Byte original53.53425 is not rounded53.55 by this algorithm: predicted35.7. Comparing only final reported rates misses this.

Blind `if clk_get_rate()==requested` fails nominal-versus-effective rounding; blind rounded comparison may still retune byte to35.7; skipping dev_pm_opp_set_rate altogether can omit a required voltage/performance vote. Stable two-clock parent configuration must be considered jointly, with actual RCG ack and OPP vote verified. No skip patch justified yet.

Source already retains baseline clock refs. Adding extra enable refs without matching releases could leak power and would not necessarily prevent OPP disable or rate requests. Keeping an OPP/performance vote across panel command batching may avoid the asymmetric path, but needs explicit ownership/unwind, runtime PM, mode changes, shutdown, and non-panel clients. [Related Qualcomm command-list code](https://android.googlesource.com/kernel/msm/+/ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8/drivers/video/fbdev/msm/mdss_dsi_host.c) brackets a command-list operation with clock votes. That design comparison is not proof this TB-X505X driver should suppress all per-message operations throughout panel prepare.

Verdict: OPP transition is a coherent, testable explanation for why packet2 exercises failing rate paths while packet1 does not. Actual interpacket vote/result, PLL transients and hardware causal link still require instrumentation. Do not patch vote retention, rounding and PLL order together.

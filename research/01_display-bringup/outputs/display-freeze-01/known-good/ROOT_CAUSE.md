# Two distinct causally tested failures

1. Command transfers: dropping the per-command OPP vote on the active TB-X505X host made the following byte-rate operation retune the shared PLL/pixel RCG. Pixel UPDATE stayed stuck and packet2 command DMA timed out. Probe-05 retained the vote only across active-host command cleanup, leaving normal power-off vote removal intact. Packet2 and subsequent commands then completed. Evidence: preserved native-stage-b-04 Probe-05 result.

2. Video: data-lane PHY timing bytes were erroneous50/90/70 rather than stock05/09/07. Qualcomm copies these raw bytes with only explicit OR masks, so mapped writes must be85/49/07. All63 Lenovo INX candidates agree. Probe-12 corrected only these three values, confirmed readback, eliminated the early frame1/line17 overflow and produced a fully usable LCD with brightness control. Stock nominal link rates otherwise agree; no link-rate change needed.

HS timeout later asserted despite working video. It is unresolved, non-blocking for current display function, and explicitly outside this cleanup task.

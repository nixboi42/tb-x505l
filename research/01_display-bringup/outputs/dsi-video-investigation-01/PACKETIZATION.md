# Uncompressed video packetization audit

Exact software path: panel attach (4 lanes/RGB888/video-burst) -> `dsi_get_traffic_mode()` -> `dsi_ctrl_enable()` -> `dsi_timing_setup()` -> MDP video timing enable. Source under the accepted disposable Probe-06 tree, not another host implementation.

The uncompressed video branch programs VID_CFG0/1 and pixel-coordinate active/sync/total registers. It does **not** calculate/program explicit uncompressed video packet-size, blanking packet-size, null packet-size or chunk-count registers. Those details are automatic controller behavior, not a hidden 800/4 software chunk loop. The command-mode `wc=hdisplay*bpp/8+1`, CMD_MDP_STREAM registers and DSC compressed-packet calculations are separate branches and cannot be reused as the live video word count. No DSC or bonded-width halving is active.

Software arithmetic: RGB888 bpp24;800*24/8=2400payloadbytes; width800 and payload2400 both divide exactly by4lanes. Requested byte=71,379,000*24/(8*4)=53,534,250 without truncation. Timing units in this branch are pixel clocks and lines, not aggregate lane bytes; readbacks match those units. No bad bpp, lane divide, or timing off-by-one found in the executed software path.

Expected packed RGB888 long-packet data type is0x3e, with nominal WC2400 (0x0960) if one active-line packet is produced. Four-byte protocol header plus two-byte CRC gives2406wirebytes before sync/EoT/alignment. **Neither WC nor packet type was measured on the video wire.** Successful command-DMA packets are not these automatically generated video packets.

Actual null/blank payloads, number of RGB chunks, sync schedule, lane tail alignment, burst start/end and transition count per line remain UNKNOWN. There are vendor-named sync/pixel/blank datatype registers in the primary controller layout, but the local ordinary-video path does not program them, and Probe-06 did not capture them. Do not invent values or read undocumented debug windows to close the gap.

Result: software packetization setup is internally consistent; on-wire packetization correctness is INCONCLUSIVE. A positive full-line byte envelope is not proof the hardware permits spending all that time on active packets. A packet constrained to exactly800pixel clocks has room for payload alone and not header/CRC; borrowing horizontal blanking or equivalent controller buffering must be verified.

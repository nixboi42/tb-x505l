# 32-bit memory pixels versus 24-bit panel pixels

Local accepted anchors: `disp/mdp_format.c` XRGB8888/RGB888 format table; `dpu_hw_sspp.c:setup_format()`, `dpu_hw_intf.c:setup_timing_gen()`, `dsi.xml` and panel attach. Probe-06 plane/SSPP/interface/DSI traces are the raw observations.

XRGB8888 memory is4bytes/pixel, little-endian B,G,R,X. Width800 therefore needs3200byte stride, matching captured pitch/ystride0xc80. Source geometry0x05000320 gives800x1280; source address matches GEM IOVA0x2000. Linear modifier0 and source format0x236ff agree with non-UBWC interleaved RGBX memory.

Source format bits G/B/R each3=BPC8, alpha component field3, bpp-minus1=3 (four memory bytes), unpack-count-minus1=3 (four elements), tight-unpack bit17 set; source-alpha-enable bit8 clear. Unpack0x03020001 maps element order1,0,2,3: B,G,R,X in this format table. This is not800*3 memory stride, RGB565, or compressed surface handling.

Interface panel_fmt0x213f decodes green bits1:0=3, blue3:2=3, red5:4=3: **8bits per R/G/B**. The upper0x21<<8 is the RGB interface component mapping written by the exact source; it is not a21-bit or32-bit wire format. Host VID_CFG0 format3 selects RGB888,24wire bits/pixel, width800. VID_CFG1 RGB swap0 agrees with normal order.

SSPP unpacks four-byte memory pixels into components; mixer/interface output uses RGB components without the unused X byte; DSI serializes24bits/pixel. This supported conversion explains why XRGB8888 memory and RGB888 wire need not have identical bpp. No register-level width, stride, packing or channel-order contradiction found (HIGH confidence configuration consistency).

Actual memory values and actual emitted bytes are still unverified. Correct configuration alone does not prove DMA read transactions, nonblack content, analog lane delivery, or panel acceptance. Do not mistake the absence of an MDP underrun sample for a content checksum.

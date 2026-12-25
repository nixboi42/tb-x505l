# Small read-only content control for a future run

Probe-06 establishes GEM identity, mapped CPU address, IOVA, allocation size and plane association, not the actual bytes. No imageblit trace was seen; absence of that callback does not exclude other render/write paths. The old kernel pointer must not be dereferenced in another boot, and neither IOVA0x2000 nor a physical-memory mapping is a substitute for the live GEM object.

A uniformly black FB can explain a black lit screen with a correctly running display pipeline. It can coexist with the observed FIFO/timeout latches: ordinary uncompressed RGB black still produces packets/pixels; zero RGB values do not remove the packet budget. It does not by itself explain lane-overflow/HS-timeout generation. A green point could be content, a stuck subpixel or residual panel state; sampling does not prove panel correspondence.

Verification is required **before attributing lack of image specifically to DSI or selecting a behavioral display fix**; it is not a reason to delay the chosen DSI instrumentation experiment. Include it as a small control in that one future run, not a second experiment or a test pattern.

Design only, not implemented:

- Revalidate the live committed FB/GEM identity, XR24 linear format, offset, pitch3200,800x1280, size4,096,000 and valid driver-managed map/lifetime. Use the existing GEM mapping contract; do not create a /dev/mem read or access unowned memory.
- Outside hard IRQ, once after final FB setup/first commit, copy at most**nine64-byte windows** into preallocated private trace storage. Positions: three x offsets0,384,768 and y rows0,640,1279; offset=y*3200+x*4. All windows stay within the active buffer. Optionally repeat the same bounded sample once at frame2 in safe deferred context while the object remains referenced.
- Record FB/GEM identity, offset/time, a checksum of the sampled bytes, nonzero-RGB count (ignore X), and a few representative 0x00RRGGBB values. Do not dump a screen or unrelated memory. Hold necessary lifetime protection; no clock/refcount changes, no new DMA, and no invented cache maintenance. If the existing mapping's coherency/lifetime contract cannot be proven, skip with explicit reason.
- Nine windows can show nonblack sampled pixels; nine black windows **cannot prove the entire frame is uniformly black**. A full-buffer checksum/zero scan is a separate higher-cost option, not needed for the minimal control. CPU content read does not prove SSPP actually fetched those bytes.

No framebuffer access, sample, test pattern, brightness write or rendering change was performed in this task.

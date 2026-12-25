# msmdrmfb, GEM and fbcon

Observed framebuffer-console registration100x80 characters and fb0 msmdrmfb. No post-panel fb_info/DRM framebuffer snapshot exists locally. Console character dimensions are not an exact pixel-format/pitch report.

## Exact matching custom setup

msm_fbdev.c:94–169:

1. Format is drm_mode_legacy_fb_format(surface_bpp,surface_depth).
2. Pitch uses align_pitch(width,bpp): bytespp*ALIGN(width,32), msm_drv.h:503–508.
3. msm_alloc_stolen_fb creates a GEM object with SCANOUT|WC|STOLEN, falling back to SCANOUT|WC if needed; framebuffer width/height/pitch use negotiated surface sizes. Size is page-aligned pitch*height. No local copy-back shadow framebuffer is created by this routine.
4. msm_gem_get_and_pin_iova obtains/pins display-VM IOVA and returns error if unsuccessful.
5. Helper fills geometry/pixel format; screen_buffer=msm_gem_get_vaddr(BO), checked for IS_ERR; screen_size=BO size; smem_start=IOVA, smem_len=BO size.
6. msm_gem vmap uses write-combined page protection for WC buffers. fbops uses generated deferred **SYSMEM** drawing/read/write wrappers; fbdev mmap uses drm_gem_prime_mmap.

The name stolenfb is not proof that firmware's simple-framebuffer was reused, nor that a physical carveout was actually allocated. Fallback exists. smem_start here is display IOVA and must not be treated as a CPU physical pointer.

For an800-wide32bpp surface the source-derived pitch would be3200 bytes. This is **conditional**, not a recovered Probe-05 value. Format likely follows the negotiated truecolor mode, but exact XRGB/ARGB layout, depth, height/overalloc, modifier, ID and pitch remain unknown. Do not confuse24-bit DSI wire format with32-bit framebuffer storage.

## Rendering contract

sys_imageblit is expected for this vmap-backed implementation. sysmem.h addresses screen_buffer and performs CPU memory stores; fb_imageblit.h uses line_length and bits_per_pixel to select stride/packing. The warning checks a flag only and still executes these stores. Deferred damage wrappers report changed areas/ranges; msm_fbdev_fb_dirty calls framebuffer dirty handler only if supplied. This is not evidence of a mandatory shadow-copy that failed.

CPU writes should reach the same BO pages whose IOVA is used by the plane, assuming correct selected BO/offset, WC mapping and normal visibility. Allocation/pin/vmap returning success is source-supported by registration. **Runtime content validity, write visibility and matching scanout address are not verified**. No fault or bad-vmap return appears in the stream.

Warning neither blocks fbcon only nor stops all rendering. A missing VIRTFB flag explains it but does not by itself change imageblit's write target/format. Silencing it is not a proven black-screen fix.

## Next distinction

Capture fb_info flags/state, geometry, bpp/depth/channel layout, stride, screen_size, mapping kind, BO ID/size/flags/IOVA; compare the current plane's FB and programmed SSPP address. At existing glyph render/damage boundaries, record rectangle/foreground/background/depth and a tiny bounded sample of valid mapped BO bytes before/after. Do not dereference unmapped addresses, read beyond BO size, dump the whole buffer or write a diagnostic pattern in an instrumentation-only experiment.

- Changed/nonblack BO contents + matching plane address + progressing frames: supports working CPU rendering/scanout; look downstream.
- Contents do not change after rendering: inspect drawing/mapping/damage route, including whether console actually attempted visible glyphs.
- Contents change but programmed plane points elsewhere: DRM plane/FB integration.
- Correct contents/address but stationary counters: scanout/commit, not merely fbcon.

Current evidence cannot choose between black-but-scanning and failed framebuffer writes.

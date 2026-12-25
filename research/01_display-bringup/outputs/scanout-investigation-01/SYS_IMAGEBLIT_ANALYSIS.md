# sys_imageblit: complete warning decoding

Exact raw record:

```text
[  507.127054] goon kernel: fb0: sys_imageblit: framebuffer is not in virtual address space.
```

Immediate preceding record is brightness transfer211 success at506.090602 (embedded506.088123006); immediate following record is GPU devfreq statistics warning508.706982. No intervening call trace, CPU/PID, PC/LR, register dump, fault address or panic is emitted in this stream. These fields are **absent**, not recoverable from packet-trace CPU/PIDs. Do not assign a command IRQ's CPU/PID to this warning.

## Exact local source site

`source-snapshot/drivers/video/fbdev/core/sysimgblt.c:19–25`:

```c
void sys_imageblit(struct fb_info *p, const struct fb_image *image)
{
    if (!(p->flags & FBINFO_VIRTFB))
        fb_warn_once(p, "%s: framebuffer is not in virtual address space.\n", __func__);
    fb_imageblit(p, image);
}
```

`include/linux/fb.h:393`: FBINFO_VIRTFB is0x0004, described as system RAM rather than device memory. At900–901, fb_warn_once expands to **pr_warn_once**, not WARN_ON/WARN_ONCE. The separately named fb_WARN_ONCE macro is not used here. There is no exception, stack trace, return, rendering suppression, address-validation operation or buffer change in this warning branch.

Exact meaning: **the framebuffer flags do not advertise the system-memory drawing contract**. The warning's wording is stronger than the test it performs. It does not prove the pointer is non-virtual, invalid, unmapped or out of bounds; it does not inspect format, pitch, GEM validity or dirty/copy completion.

Matching custom MSM code chooses deferred SYSMEM drawing in msm_fbdev.c:29, uses msm_gem_get_vaddr at147, checks IS_ERR and returns failure if mapping fails. msm_gem.c:713–747 obtains pages, pins and vmaps them; write-combined protection is selected for MSM_BO_WC. Neither MSM setup nor drm_fb_helper_fill_info sets FBINFO_VIRTFB. This is a concrete **metadata omission in the inspected code path**, explaining the warning despite a vmap. Built-in helper identity remains RELATED_SOURCE; a live flag/mapping snapshot is still required.

Expected source route for console glyphs: fbcon -> bitblit -> fbops imageblit -> generated msm_fbdev deferred sysmem wrapper -> sys_imageblit -> fb_imageblit. No call trace was logged, so this is a source-derived route, not a recovered runtime stack.

## Separate causal assessments

**Backlight-only:** warning itself does not prevent rendering. A genuinely wrong buffer mapping/stride, unwritten framebuffer or scanout address can cause black output, but is not demonstrated by this flag test. Successful fbdev registration strongly supports allocation/pin/vmap returning success; it does not prove contents, hardware IOVA use or sustained fetch. Confidence high in warning semantics, low in it being the display cause.

**SSH loss:** pr_warn_once neither panics nor intentionally blocks networking. A bad underlying mapping could theoretically corrupt memory independently, but there is no fault/corruption evidence or invalid-pointer observation here. Causation is unproven and the warning is not evidence of a hang.

Do not choose B (framebuffer fix) merely to silence this warning. First capture flags, mapping kind, screen_size, pitch, format, GEM/IOVA identity, bounded glyph-region contents before/after existing rendering and the plane's programmed address. No patch is made in this investigation.

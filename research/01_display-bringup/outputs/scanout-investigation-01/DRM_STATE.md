# DRM object state: known versus missing

MSM minor1 registered at505.844187; msmdrmfb fb0 at505.864649. Dummy-console and framebuffer-console handover are logged. Native DRM initialization was reached; registration is not proof of a completed scanout commit. Baseline had simpledrm/card0. Do not infer exact final DRM node inventory from minor numbers alone.

The one-shot command reports immediate-post-msm capture complete on tablet, but its state files were not retrieved. No host-side Probe-05 post-panel connector/CRTC/plane debugfs state is available. Older Probe-04 snapshots are not substitutes.

| Required state | Probe-05 conclusion |
|---|---|
| Connector name, ID, status | Missing; source predicts DSI connector |
| Selected/adjusted mode and encoder association | Missing; preferred source mode and clock request corroborate candidate only |
| Encoder ID, physical INTF/CTL/PP/LM assignments | Missing; catalog routes DSI0 through INTF1 |
| CRTC ID/index, enable, active, mode_changed | Missing |
| Plane ID/type, CRTC, visibility, src/dst rectangles, zpos, alpha | Missing |
| FB ID, format/modifier, pitch, offset, dimensions | Missing |
| GEM object identity, backing/pin/vmap, display IOVA | Allocation/pin/vmap success source-supported; actual fields missing |
| Commit-tail/flush/wait return, hardware-done and frame events | Missing |
| Final /dev/dri, /sys/class/drm, simpledrm removal state | Not retrieved; fbcon takeover observed, precise retained nodes unknown |

## Next capture requirements

Stream compact **in-driver old/new atomic state** immediately at commit-tail entry and after modeset enables/flush: connector/encoder/CRTC/plane/FB IDs, active/enable/mode_changed, both modes, routing assignments, src/dst, zpos/alpha, fourcc/modifier/pitches/offsets, BO size/IOVA and program-address comparison. Snapshot within existing protected object lifetimes; no extra state changes or unsafe arbitrary pointer reads.

Before/after stream /sys/class/drm connector status/modes/enabled where exposed, node listings, /proc/fb, fb0 geometry/stride/bpp and safe debugfs `state`/framebuffer entries if available. Sysfs modes are advertised modes, not automatically selected mode. Capture outputs and read errors explicitly. Do not depend on an after-the-fact SSH archive for the decisive state.

An active CRTC, correct framebuffer and advancing INTF frame count would support scanout. A completed software registration, connector connected status, or successful command DMA alone would not.

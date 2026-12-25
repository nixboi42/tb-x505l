# Exact available Probe-05 timeline

Only boot `<UUID>` is used for current-run conclusions. Source: `../native-stage-b-04/kernel-live.log` and `msm-once.txt`.

The bracketed journal monotonic time and embedded `ns=` must be distinguished: buffered/delayed records have different timestamps. Use embedded nanoseconds for traced driver-event ordering; do not invent embedded times for ordinary kernel messages. The table preserves both where decisive. Registration precedes completion of panel initialization; the requested event list is not itself chronological.

| Journal uptime, seconds | Embedded driver time, seconds | Event / strength |
|---:|---:|---|
| 25.804334 | — | wlan0 associated; startup association, not last traffic |
| 505.667332 | — | Host-controlled MSM insertion marker |
| 505.710169 | — | Custom MSM module loading |
| 505.750072 | — | Display device added to IOMMU group 2 |
| 505.770304 | — | msm_dpu bound 1a94000.dsi |
| 505.771530 / 505.772676 | — | GPU vdd/vddcx dummy-regulator messages |
| 505.777246 | — | msm_dpu bound GPU component |
| 505.806719 | — | Console switched to dummy device |
| 505.821795 | — | DPU KMS reads hardware revision 0x100e0000 |
| 505.844187 | — | MSM DRM registration, minor 1 |
| 505.851160 / 505.852569 | — | A5xx PM4/PFP firmware loaded |
| 505.860023 | — | Console framebuffer 100x80 characters |
| 505.864649 | — | fb0 msmdrmfb registered; exact allocation time unlogged |
| 505.868319 | — | VCCA enable ret0, 1.14 V |
| 505.879133 | 505.860562098 | DSI runtime resume/get ret0 |
| 505.879295 | 505.861099349 | Pixel request71.379 MHz, actual71.4; byte request53.53425, actual53.55 |
| 505.879412 | — | PLL locks at VCO1.7136 GHz |
| 505.880635 | 505.861500906 | Link clock enable ret0 |
| 505.881664 | 505.877154513 | Packet1 DMA success |
| 505.882547 | 505.877850688 | Packet2 DMA success |
| 506.033412 | — | First GPU devfreq transition-information warning |
| 506.034789 | 505.954540568 | Interleaved brightness transfer202 success |
| 506.036219 | 506.013709852 | Sleep-out transfer208, bytes11 00, success |
| 506.080276 | 506.076833713 | Transfer209, bytes36 00, success |
| 506.080447 | 506.076887053 | Display-on transfer210, bytes29 00, success; final panel-init command |
| 506.090602 | 506.088123006 | Brightness transfer211, bytes51 0f ff, success |
| 507.127054 | — | fb0 sys_imageblit metadata warning |
| 508.706982 | — | GPU devfreq statistics warning |
| 508.853359 | — | GPU devfreq statistics warning |
| 509.436657 | — | GPU devfreq statistics warning; last preserved kernel record |

Insertion command reports start uptime505.67, end505.76, rc0, both at wall time `2026-10-01T20:24:35+03:00`. It subsequently reports immediate-post-msm capture complete. That marker has no recorded timestamp, and does not mean panel preparation had finished when insmod returned.

## Unlogged stages

Connector creation/get_modes, selected/adjusted mode, exact framebuffer allocation, first atomic-commit start/end, CRTC/plane activation, encoder configuration, CTL flush, INTF timing start, vblank enable/wait and first frame all lack direct Probe-05 event records. Source predicts panel preparation occurs inside bridge pre-enable during a modeset, but its exact commit/object IDs and completion cannot be reconstructed from command traces. Do not equate DRM registration or fbcon registration with scanout completion.

No current-run DPU/MDP/vblank timeout is present. Records in `build-provenance/pre-reboot-tablet-02.txt` begin with OLD boot ID `<UUID>`; e.g. frame timeout467.403014 and vblank timeout467.369702 are not later Probe-05 events.

Operator observations: unchanged at insertion, then backlight only; no exact device/host time recorded for the second observation. No image was reported.

## SSH/network end

The logger demonstrably delivered records locally through kernel uptime509.436657. This is evidence of a working logging connection through receipt of that record, not an exact timestamp of network failure. The one-shot command and logger eventually exited255 with server-not-responding. Later retrieval/status commands failed with no route to host; Windows found unreachable <LAN-IP>, no prior ARP entry and no attached USB network adapter. Those checks have no kernel-correlated failure timestamp in the preserved outputs. No last-successful Wi-Fi packet counter or precise SSH-loss onset was saved. Cause and duration remain unknown.

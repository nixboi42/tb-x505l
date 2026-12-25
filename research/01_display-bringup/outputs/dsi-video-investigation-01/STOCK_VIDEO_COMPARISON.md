# Device-specific stock evidence and comparison limits

Existing project evidence was searched first: preserved scanout reports/snapshots, session output manifests, portable Desktop handoff's module-audit and ARTIFACT_MANIFEST/RECOVERY records, local WSL project trees, and targeted Downloads filenames. No new tablet access or stock boot was attempted. No matching stock image/DTS was found in the searched available local files.

Device-specific reference provenance: `C:/Users/user/Desktop/tbx505x-x86-handoff-2026-09-27/project/module-audit-01/PANEL_AUDIT.md` records independently decoded209/209 matching commands from `/work/tbx505x/reference/tb-x505l-dtbo0.dts:1765-1816`, node `qcom,mdss_dsi_inx_ili9881c_800p_video`. The decoder and TSV survive, **the full extracted Android DTS and stock images do not survive in that portable handoff**. ARTIFACT_MANIFEST points to original VM paths, not accessible local image payloads. An existing postmarketOS reference DTB is not an Android video configuration dump.

The reference is TB-X505L-family evidence; exact applicability to this TB-X505X's video configuration is not independently proven. Likewise custom versus running stock kernel source identity remains RELATED_SOURCE. Matching initialization commands does not establish matching video porches or host programming.

| Setting | Probe-06 current source/readback | Independently preserved device-specific stock evidence |
|---|---|---|
| Panel identity / init | INX ILI9881C;209table preserved | Same named vendor video node;209/209 commands match |
| Lane count | 4;CTRL four lanes enabled | Full lane properties unavailable |
| Wire format | RGB888;VID_CFG0 dst3 | Full vendor bpp/packing properties unavailable |
| Mode / traffic | Video burst;VID_CFG0 traffic2 | Node says video; exact traffic property unavailable |
| HSA/HBP/HFP | 12/46/46 | Not independently preserved |
| VSA/VBP/VFP | 2/14/20 | Not independently preserved |
| EoT | TX append enabled by source; readback absent | Vendor per-panel setting unavailable |
| BLLP / EOF_BLLP | Both stop bits set;readback | Vendor per-panel settings unavailable |
| Noncontinuous clock | Flag set;LANE_CTRL0 | Vendor per-panel setting unavailable |
| Lane swap | 0/0123 readback | Vendor per-panel lane map unavailable |
| Trigger | Existing command traces0x80001004: TE,SW DMA, no MDP trigger, block DMA within frame | Vendor per-panel triggers unavailable |
| Timeout | HS/LP timers not initialized by current host;readbacks absent | Exact stock values unavailable; generic vendor host explicitly initializes HS timer |
| Byte / bit clock | Nominal hardware model53.55MHz /428.4Mbps per lane | No exact device-specific stock clock value preserved |
| Brightness command transport | Current callbacks use HS then restore LPM | Audit records stock `dsi_lp_mode`: confirmed difference |
| PHY timing | Custom source comment claims stock bytes1b0b0c075090700b | Claim preserved in source, not newly independently verified against full DTS |

Important generic vendor comparison, not TB-X505X confirmation: the [Qualcomm host](https://android.googlesource.com/kernel/msm/%2B/ddc71b24ab0b8cb5bc73f6e9a89bdb48da052cd8/drivers/video/fbdev/msm/mdss_dsi_host.c) takes traffic/BLLP/EoT/lane swap from panel properties, explicitly initializes the HS timer, and has recovery handling for HS FIFO events. It also documents possible false overflow after BTA in a particular status-check path. Our overflow is first seen after a clean running-video sample; that warning does not establish a false event here. No known device-specific higher clock can be responsibly quoted.

Result: one confirmed backlight LP/HS difference, a generic host timer-initialization difference worth observing, and a material gap in independent stock transport parameters. Do not claim all stock timing/flags match, nor implement brightness, timeout, rate or recovery changes from this offline comparison.

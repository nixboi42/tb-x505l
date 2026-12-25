# Actual hardware and running driver

Reviewed DT decompilation `../clock-rcg-investigation-01/reviewed-dtb-decompiled.dts:1556`:

```text
display-controller@1a01000
compatible = qcom,msm8937-mdp5; qcom,mdp5
mdp_phys = 0x01a01000, length0x89000
MDSS interrupt-domain child0
```

Do not substitute base msm8917.dtsi's earlier compatible for the final reviewed DT. Hardware-version log is0x100e0000: major1, minor14. The legacy mdp5_cfg.c table independently maps revision14 to msm8937_config. Thus MDP5-family hardware remains the accurate generation description.

**Actual implementation:** msm_drv.c:965–1000 defaults prefer_mdp5=false, lists msm8937 among platforms supported by both drivers, and returns dpu_driver for that compatible. dpu_kms.c:1487 matches it to dpu_msm8937_cfg;1323–1351 maps the legacy mdp_phys resource. Raw Probe-05 confirms msm_dpu binds DSI and GPU and dpu_kms_hw_init runs. There is no contradiction: the **DPU driver operates this MDP5-family block**. No new driver-selection experiment is recommended.

## Pixel route

```text
CPU/fbcon or DRM producer
  -> GEM backing pages / write-combined vmap / display IOVA
  -> DRM framebuffer and plane
  -> selected SSPP (VIG/RGB/DMA; actual assignment missing)
  -> layer mixer / CTL / CRTC in DPU implementation
  -> DPU video physical encoder / INTF1 for DSI controller0
  -> 1a94000 DSI host video FIFO/packetizer
  -> 12nm PHY, four data lanes
  -> INX ILI9881C 800x1280 panel
```

Adreno505 is a separate GPU component: acceleration can produce framebuffer content, but fbcon sysmem rendering and display scanout do not require a successful GPU-rendered frame. Shared power/bus interactions are possible, not proven.

| Stage | Positive evidence | Not established |
|---|---|---|
| Display platform/IOMMU | Group2; KMS hardware init and DRM minor1 | Active IOMMU translation for chosen scanout address |
| GEM/fbdev | fb0 registered, console100x80; setup checks allocation/pin/vmap | Contents, exact BO/IOVA/pitch/format |
| Connector/bridge/panel | DSI component bound; panel commands succeeded | Object IDs, live status and adjusted mode |
| Plane/CRTC/CTL/mixer | Objects required by successful KMS initialization; source routes defined | Actual active assignment, flush acknowledgment, source fetch |
| Video encoder/INTF1 | Catalog identifies DSI0 route | Timing enable, frame/line count progression |
| DSI control/command path | CTRL1f7;211 DMA/DONE successes | Sustained video packets/FIFO delivery after panel prepare |
| PHY/panel power | VCCA success, PLL lock, initialization and brightness | Physical pixel traffic, correct visible panel sampling |

Instrument dpu_plane, dpu_crtc, dpu_encoder and dpu_encoder_phys_vid. Naming the report MDP5_SCANOUT does not authorize invoking inactive mdp5_* callbacks or using a modern SoC's DPU catalog.

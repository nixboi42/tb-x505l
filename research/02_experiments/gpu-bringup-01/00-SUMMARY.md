# GPU_ALREADY_WORKING

First pass stopped after proving existing hardware GLES and accelerated native MSM composition. No reboot, rebuild, kernel/DT/display edit, firmware copy, tablet package installation, performance tuning, or compositor restart occurred.

- Boot: <UUID>; initial uptime 938.05 s, post-render 1076.23 s.
- Deployed MSM SHA256 verified: cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74.
- Package verified: 81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1.
- Native KMS /dev/dri/card1 and rendering /dev/dri/renderD128 belong to one MSM DRM device. No current card0/simpledrm.
- Configured/runtime GPU: Adreno 505, A5xx; chip ID 0x05000500; revision 505, patch 0; reported GMEM 139264 bytes (136 KiB). Physical silicon identity is not independently measured: the chip ID comes from DT. Extracted stock DT collection contains 504 and 505 variants; selection remains unresolved.
- Probe and firmware PASS; qcom/a530_pm4.fw and qcom/a530_pfp.fw loaded; supported SECVID_TRUST fallback used for disabled Zap shader.
- IOMMU attachment/group 1 and working GPU mappings supported by completed GPU readback; no logged translation faults. Exact context-bank/SID mapping not fully resolved.
- Ring 0 last/retired fence 4767/4767 before test; 16 triangle draws completed with glFinish/readback and GL_NO_ERROR.
- Devfreq registered, simple_ondemand, 19.2–450 MHz, 569 transitions at inventory; startup statistics warnings remain secondary.
- EGL vendor Mesa Project; GL vendor freedreno; renderer FD505; GLES 3.1 Mesa 26.2.3. Hardware, no llvmpipe/softpipe. FD505 is Mesa's literal renderer string, so Freedreno is established by vendor/driver and execution rather than requiring the renderer string to spell Adreno.
- Off-screen GBM render-node test PASS: red triangle center [255,0,0,255], blue background corner [0,0,255,255], 16 frames, GL error 0.
- Existing Phoc/Phosh native KMS equivalent PASS: Phoc logs MSM card1, Freedreno GLES, and 800x1280 at 59.999 Hz; active native framebuffer remains allocated by phoc. Standalone kmscube not installed/run, no fullscreen takeover.
- Display and brightness/backlight: user confirmed normal after test; brightness 735 and bl_power 0 unchanged across test. No new dmesg messages during observation; SSH remained reachable.
- Concrete blocker: NONE. Recommendation: keep current baseline; optionally plan a separately scoped longer stability test. Do not change GPU/display code for this pass.

Artifacts were read from the earlier Codex project because the new tablet workspace was empty. Historical records are preserved under raw/history with provenance. Read errors/missing tools are retained in raw logs; see REMAINING_ISSUES.md.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).

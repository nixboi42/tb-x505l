# Read-only investigation provenance

The 2026-10-01 attachment defines this offline-only task. No tablet connection or command was made. Only new files under `outputs/dsi-video-investigation-01` and its new report bundle/checksum were produced. No source edits, module build or changes to prior probe results.

Accepted local source: `/home/user/tbx505x/session-2026-09-27/scanout-build-06/source`. Existing dirty state contains the accepted bring-up changes, not new changes by this task. Rechecked `git diff --binary | sha256sum` = **a1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474**, exactly the saved Probe-06 BUILD_PROVENANCE full tracked diff. No discard/reset/recreation of the eleven-file instrumentation diff.

Consulted accepted file SHA256:

| File relative to accepted source | SHA256 |
|---|---|
| drivers/gpu/drm/msm/dsi/dsi_host.c | 93fac76e941d1698381f543d5932ae921ac921b2970645427de4891f3a324b74 |
| drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c | dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113 |
| drivers/gpu/drm/msm/registers/display/dsi.xml | d6f14dccd2b12969b1b8ba8a21d67a08a55cb8224719228dd16932c9b732adcb |
| drivers/gpu/drm/msm/disp/dpu1/dpu_hw_intf.c | bfba5fb9089248f07e9e43b3dbc5a5a9c791ac24426efa1c237e053b033d8e21 |

Other consulted accepted files: drm_mipi_dsi.h/c, dpu_encoder_phys_vid.c, dpu_1_14_msm8937.h, mdp_format.c, dpu_hw_sspp.c, mdp_common.xml, gcc-msm8953.c, clk-rcg2.c and panel initializer. Previously preserved source snapshots are supporting references; current accepted source controls the interpretation.

Input receipts in INPUT_SHA256.json cover the complete Probe-06 evidence archive, authoritative log, scanout extraction, metrics, screen observation, final preservation, and saved source patches. Re-running analyze.py verifies these identities and arithmetic without contacting hardware. The review archive hash matches the completed Probe-06 report. The archive was not unpacked over or rewritten.

Supplemental online evidence is restricted to primary Qualcomm/Android-hosted driver code, linked beside the claims. It closes the local unnamed timeout-bit mapping and informs generic controller comparison. It is **not** an independently recovered TB-X505X stock register dump. No generic ILI9881C configuration or other vendor's DSI watchdog is substituted for this controller.

Known unresolved evidence: full stock video DTS unavailable locally; actual serializer traffic/HS duty cycle, timer readbacks/start-reset edges, all divider/SSC readbacks, first-error ordering and FB bytes not captured. These are reported as gaps, not fabricated values. This analysis did not restart the broad scanout investigation.

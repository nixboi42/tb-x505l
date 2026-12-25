# Display-only clean-stack recheck result

Final classification: **DISPLAY_OTHER_FAILURE**. Display freeze is NOT complete. The prior brightness errno failure was not reproduced by the immediate pre-blank setters, but visible native output did not pass either test boot. This is independent of Goodix pass/fail policy; no touch issue blocked this result.

## Unchanged identities and gates

- Clean package ZIP:f69a228edc0686b907dd7aa003996a058c22180d85760175e2535540796e98ff.
- Clean MSM:03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a.
- Clean UBWC:25b2e8dc3de6b4745f44ead0373807d36b774a817426cee3cb1c6555e810f60c.
- Clean panel:ee1dbdc2e88243afc637e152707b4cb4ed00dae50b12b9f78b46c72928023e8e.
- Reviewed DTB:4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d.
- Both fresh baseline/package/ABI gates PASS: AArch64,7.1.3-msm89x7,this_module0x500, expected vermagic/KCFI, MODVERSIONS disabled; stock/custom MSM/UBWC/panel absent before loading; simpledrm/card0 healthy; boot files and/lib/modules unchanged.

Discovery was limited to the user-authorized <LAN-IP>–29 range and only public SSH keys were queried before identification. Both runs connected at.27 after its saved tablet host key matched. No credential was sent to an unverified endpoint. No accepted source, patch series, original package, known-good freeze or Probe-04/05/12 evidence was modified/recreated. No build was performed.

## Reproducibility/validation matrix

| Criterion | Boot1:<UUID> | User-authorized retry boot2:<UUID> | Boot3 |
|---|---|---|---|
|Baseline/package/ABI|PASS|PASS|NOT RUN|
|Support /UBWC /panel /MSM rc|all0|all0|NOT RUN|
|MSM attempts|exactly1|exactly1|0|
|DRM/card1/msmdrmfb|initialized|initialized|NOT RUN|
|Correct visible native image|NOT CONFIRMED; later no image/backlight|NOT CONFIRMED; boot logo beforehand, native interval blank|NOT RUN|
|Pre-blank setter40→20→40|both3/3, errno0|both3/3, errno0|NOT RUN|
|Visible dim/restore|NOT CONFIRMED|NOT CONFIRMED|NOT RUN|
|Blank/unblank|NOT RUN after visual failure|NOT RUN after visual failure|NOT RUN|
|Post-unblank setter pair|NOT RUN|NOT RUN|NOT RUN|
|Early FIFO/MDP underrun|no logged event; raw status not sampled|same|NOT RUN|
|Historical HS timeout|not logged; raw flag UNKNOWN|same|NOT RUN|
|Clocks|expected enabled CCF rates in snapshots|same|NOT RUN|
|SSH|usable|usable|NOT RUN|
|Goodix|observational, no error in captured window; functionality not tested|same|NOT RUN|
|Outcome|DISPLAY_OTHER_FAILURE|DISPLAY_OTHER_FAILURE|NOT RUN|

Boot1 extra requested setter40 (not an automatic retry): one write,3/3 bytes, errno0; user still saw no display. All five setter writes across both boots returned success. No failed setter errno was captured in these tests. Production logs do not expose individual DMA/DONE/HS status: software return success does not independently prove panel reception or visible output.

## Screen chronology and authorization

The original failed boot/triage was preserved before the first authorized reboot. Reconnection occurred after a long gap; no claim is made about physical boot events outside agent control. On boot1, user looked later, saw no image/backlight and pressed power; onset is UNKNOWN. Do not retroactively claim it was dark throughout MSM insertion. Agent stopped planned blanking. User then explicitly authorized one original-value setter, and separately one additional reboot/retry. Those are documented exceptions to the earlier no-retry stop, not broadened authority.

On the retry, user saw a dim postmarketOS logo before custom MSM insertion, was asked to watch takeover/brightness without buttons, and reported “blank.” This narrows failure to native-output validation, but exact frame/transition timing remains UNKNOWN. No root cause, cleanup regression, panel/PHY bug or brightness failure is proven by this experiment alone.

## Stop state

Current boot:<UUID>, clean modules remain loaded. No blank/unblank, post-unblank test, third boot, module unload/reload, source patch/build, clock/rail/DT manipulation or GPU/Goodix work followed the retry's visual failure. Actual_brightness was never read in this task. Full evidence is preserved off-tablet, and continuous host loggers are sealed. No further experiment is performed here.

See BOOT1_RESULT.md/BOOT2_RESULT.md,SCREEN_OBSERVATION.md,raw syscall transcripts and tablet-state archives. Remaining Goodix issue stays separate in REMAINING_ISSUES.md. A new task/authorization is needed before any further hardware experiment or behavioral change.

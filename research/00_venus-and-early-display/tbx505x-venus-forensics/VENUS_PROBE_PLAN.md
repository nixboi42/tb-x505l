# Venus first-probe plan

This plan is for later hardware testing. No tablet access or firmware install
was performed during DT preparation.

## Build prerequisite

The eventual build must match the tablet release exactly:

```text
7.1.3-msm89x7
```

Do not use `7.1.3-msm89x7+`. Future build commands must use:

```text
LOCALVERSION=
```

No build is authorized by this plan.

## First physical test only

The first boot should verify only:

1. boot succeeds;
2. the Venus driver probes;
3. `venus.mdt` and its split files load;
4. PAS 9 authentication/reset succeeds;
5. the CB22 non-secure IOMMU domain initializes;
6. no qcom_iommu translation fault occurs;
7. HFI initializes;
8. V4L2 video nodes register.

Do not include video playback, decode stress, camera use, secure playback, or
performance testing in this first probe.

Capture the complete boot `dmesg` and the focused command output for the
Venus, firmware, SCM, clock, power-domain, IOMMU, HFI, and V4L2 subsystems.

## Failure buckets and evidence

### `FIRMWARE_NOT_FOUND`

Collect messages containing `request_firmware`, `venus.mdt`, `venus.bNN`,
`failed to load video firmware`, and firmware-class search paths. Confirm the
files are present under the intended flat `/lib/firmware` directory.

### `PAS_FAILURE`

Collect `qcom_scm_pas_auth_and_reset`, PAS ID 9, SCM return codes, and the
first Venus probe error after the firmware request succeeds.

### `VENUS_MEMORY_FAILURE`

Collect reserved-memory lookup errors, `venus_mem` placement/size, MDT size
errors, `segment outside memory range`, `failed to lookup reserved memory`,
and `unable to map memory region` messages.

### `IOMMU_CB22_FAILURE`

Collect qcom IOMMU fault lines, context-bank identifiers, CB22/`0x16000`
references, fault IRQ SPI 113, stream/SID information, and the first faulting
I/O virtual address. Do not add a new SID mapping from the log alone.

### `POWER_GDSC_FAILURE`

Collect Venus/Vcodec power-domain errors, `VENUS_GDSC`,
`VENUS_CORE0_GDSC`, regulator errors, `-EPROBE_DEFER`, and runtime-PM failure
messages.

### `CLOCK_FAILURE`

Collect clock lookup/enable errors, missing clock names, `GCC_VENUS0` messages,
and the first failing return code from runtime PM or Venus probe.

### `HFI_BOOT_TIMEOUT`

Collect Venus firmware boot messages, HFI init/response timeouts, watchdog or
fatal-error lines, and the firmware version query result if available.

### `V4L2_REGISTRATION_FAILURE`

Collect Venus probe completion, `video_register_device`, V4L2 registration,
media-device, and `/dev/video*` creation errors. Confirm whether decoder and
encoder nodes were both registered.

## Second test

Only after the first probe passes, run one tiny local H.264 decode:

- short sample;
- low resolution;
- one decode session;
- no stress or loop testing;
- no secure/protected playback.

Record only the focused dmesg and V4L2 result, then stop for review.

## Current readiness and blockers

The isolated DTS worktree is ready for a future build. The first physical
probe is still blocked by the deliberate decision not to build or access the
tablet in this task. Once a matching build is available, runtime behavior of
PAS 9, dynamic Venus memory allocation, CB22, power/clock sequencing, HFI,
and V4L2 registration remains to be verified.

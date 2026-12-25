# Venus firmware install plan

## Readiness

Overall status: `SMALL_EXTRACTION_REQUIRED`.

The DT/driver architecture is identifiable, but bring-up remains
firmware-blocked. No firmware was copied, renamed, extracted, or installed in
this pass.

## Next low-cost action

Use a read-only FAT-aware extractor on only these two files:

- `/home/parallels/TB-X505L_S001028_200718_ROW/NON-HLOS.bin`
- `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/NON-HLOS.bin`

Enumerate the `venus` PIL-split member family, extract only those members to a
temporary staging directory, and record names, sizes, file type, and SHA-256.
Do not recursively decompress or mount the large Android sparse images, and do
not copy the entire modem filesystem.

## Linux destination

After format verification, install the complete compatible set flat under:

```text
/lib/firmware/venus.mdt
/lib/firmware/venus.b00
/lib/firmware/venus.b01
...
```

The current driver requests `venus.mdt`; it does not request
`qcom/venus/venus.mdt` for this board. The stock metadata calls the artifact
`venus.mbn`, so a simple filename change is not sufficient until the payload
format is confirmed.

## DT and reserved memory

Current inherited MSM8937 state:

- `venus_mem` size: `0x400000` (4 MiB).
- Alignment: `0x100000` (1 MiB).
- Allocation window: `0x86800000 .. 0x8e800000` (128 MiB window).
- `no-map`, `status = "disabled"`.
- `venus@1d00000` references `&venus_mem` and is otherwise enabled by the
  inherited SoC DTS.

Current Venus loader limit is 6 MiB, so 4 MiB is insufficient. Stock target DT
archaeology records an enabled reusable Venus region of 8 MiB, 4 MiB aligned,
allocated from `0x80000000 .. 0x90000000`; the target DTS also has a splash
reservation beginning at `0x90000000`. No fixed-address overlap was identified
in the target DTS, but the final reservation layout must be checked after the
DT change. The safe target is an enabled 8 MiB reusable/no-map Venus region,
with an allocation policy that remains inside available RAM and does not cross
the splash reservation.

Do not add a `firmware-name` override for this target unless the driver source
is intentionally changed. With the property omitted, the current profile
falls back to `venus.mdt`.

## Protected trees

Read-only final status check:

- `~/msm89x7-display-cold` — HEAD `57ea9b913`; pre-existing display/DT dirty
  files only; unchanged by this pass.
- `~/msm89x7-linux` — HEAD `57ea9b913`; pre-existing display/DT and scratch
  files; unchanged by this pass.
- `~/msm89x7-battery` — HEAD `57ea9b913`; pre-existing battery/DT files;
  unchanged by this pass.

No build, compiler, device access, image extraction, or source-tree write was
performed.

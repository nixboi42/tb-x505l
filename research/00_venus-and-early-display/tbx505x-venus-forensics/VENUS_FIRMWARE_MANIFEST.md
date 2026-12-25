# Venus firmware manifest

## Status

`NOT_FOUND_IN_EXTRACTED_MATERIAL` — no standalone Venus firmware file was
available to hash or structurally inspect. This is a manifest of the proven
stock source containers and the required downstream names, not a claim that
the stock payload is absent.

## Proven stock payload metadata

| Release | Proven source container | Container facts | Venus artifact metadata | Blob hash |
|---|---|---|---|---|
| 2020 | `/home/parallels/TB-X505L_S001028_200718_ROW/NON-HLOS.bin` (`modem` partition) | 88,080,384 bytes, FAT16/MBR | `contents.xml`: `pil_split="venus"`, `venus.mbn` | Not available without targeted extraction |
| 2022 | `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/NON-HLOS.bin` (`modem` partition) | 88,080,384 bytes, FAT16/MBR; package MD5 `01B371CFA9444A1257CD85895AD85350` | Same package-era modem/PIL container convention; no extracted Venus name | Not available without targeted extraction |

The 2020 `contents.xml` also identifies the common release directory
`common/build/bin/asic/pil_split_bins/`, which is the source set used to build
the modem firmware container. Its video record names the stock artifact
`venus.mbn`. It does not provide the final split count in the extracted
package.

## Files required by the current kernel

The current upstream MSM8937 Venus resource profile uses firmware name
`venus.mdt`. `firmware.c` calls `request_firmware()` with that name and then
uses Qualcomm MDT loading; the loader requests the split siblings using the
same basename (`venus.b00`, `venus.b01`, and so on) until the MDT's segment
set is complete.

Required final Linux firmware set:

```text
/lib/firmware/venus.mdt
/lib/firmware/venus.b00
/lib/firmware/venus.b01
...
```

The set must contain every referenced split file; do not guess the final
`.bNN` number. The stock package record says `venus.mbn`, while the current
driver requests `venus.mdt`; these names must not be reconciled by a blind
rename. The extracted bytes must first be checked for the MDT header/segment
format and compatible PAS-9 payload.

No `qcom/` subdirectory is required by the current target as it has no
`firmware-name` override; the profile's fallback is the flat name
`venus.mdt`.

## Pending extraction-time checks

- enumerate the Venus member path inside each `NON-HLOS.bin`;
- record exact names and sizes;
- verify whether the stock payload is monolithic MBN or MDT plus split files;
- record SHA-256 for every extracted member;
- compare 2020 and 2022 bytes and split layouts;
- only then stage the compatible set under `/lib/firmware`.


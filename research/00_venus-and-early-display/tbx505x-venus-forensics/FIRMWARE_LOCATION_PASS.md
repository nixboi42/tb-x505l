# Venus firmware location pass

## Result

Classification: `SMALL_EXTRACTION_REQUIRED`.

The firmware is not present as an already-extracted file. The exact stock
container to target is the Qualcomm modem firmware partition image
`NON-HLOS.bin`, not the Android `vendor.img` filesystem.

## Evidence

The 2020 package contains:

- `/home/parallels/TB-X505L_S001028_200718_ROW/NON-HLOS.bin` — 88,080,384 bytes, FAT16/MBR image; the rawprogram metadata flashes it as partition label `modem`.
- `/home/parallels/TB-X505L_S001028_200718_ROW/modem.img` — same-size FAT16 image copy.
- `/home/parallels/TB-X505L_S001028_200718_ROW/vendor.img` — 448,803,120-byte Android sparse image, flashed as partition label `vendor`.
- `contents.xml` identifies the common payload that creates `NON-HLOS.bin`, including the wildcard `common/build/bin/asic/pil_split_bins/`.
- The same file has a `video` build record with `image_dir=venus_proc`, `pil_split="venus"`, and stock artifact name `venus.mbn`.

The 2022 package contains the corresponding files under `image/`:

- `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/NON-HLOS.bin` — 88,080,384 bytes, FAT16/MBR image.
- `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/vendor.img` — 496,730,464-byte Android sparse image.
- `CheckSum.ini` records MD5 `01B371CFA9444A1257CD85895AD85350` for `NON-HLOS.bin` and `912B391B931940964A1571269B8E9067` for `vendor.img`.

The extracted manifests do not contain a Venus blob:

- 2020 `installed-files-vendor.txt`/JSON list `/vendor/firmware` GPU/WLAN firmware but no `venus.mdt`, `venus.mbn`, or `venus.bNN`.
- 2022 `image/vendor.map` lists `/vendor/firmware` entries, including `a506_zap.*`, but no Venus entry.
- A filename search across both package trees found no extracted `venus*` file.

## Smallest safe extraction target

For each release, enumerate and extract only the Venus member(s) from the
FAT firmware container:

1. 2020: `.../TB-X505L_S001028_200718_ROW/NON-HLOS.bin`.
2. 2022: `.../TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/NON-HLOS.bin`.
3. Inspect only the `venus` PIL-split family (`venus.mbn` and any
   `venus.bNN` siblings). Do not unpack `vendor.img`, `system.img`, or
   `NON-HLOS.bin` recursively.

The exact internal directory spelling was not asserted without opening the
container. The package metadata proves the payload family and the container;
the member path and split count remain extraction-time facts.

## 2020 versus 2022

Comparison classification: `UNKNOWN` at the binary level.

Packaging-level evidence matches: both releases use the same 88 MiB modem
container and the same Venus build artifact family. The actual Venus bytes,
split count, sizes, and hashes were not compared because no extraction was
performed.

## Current source-tree state

The three protected source trees were not modified. Their pre-existing dirty
files remain as they were before this pass; see `FIRMWARE_INSTALL_PLAN.md`.

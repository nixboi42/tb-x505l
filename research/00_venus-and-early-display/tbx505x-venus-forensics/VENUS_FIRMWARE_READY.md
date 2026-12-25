# Venus firmware staging manifest

## Classification

`FIRMWARE_READY`

The two modem containers are FAT filesystem images. Listing with the already
installed `7z` tool found the complete Venus family at the exact internal path
`image/venus.mdt` and `image/venus.b00` through `image/venus.b04` in both
releases. Only those six files per release were extracted.

No source tree, boot environment, initramfs, tablet, or `/lib/firmware` was
modified.

## Source containers

| Release | Exact source | Size | SHA-256 |
|---|---|---:|---|
| 2020 | `/home/parallels/TB-X505L_S001028_200718_ROW/NON-HLOS.bin` | 88,080,384 | `7469236f2873947f74aed849d7cd404302fa684b9e7fc88c5937318e38dd83b4` |
| 2022 | `/home/parallels/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/NON-HLOS.bin` | 88,080,384 | `315a64813fe9fc5ea645954df5db5c77d26afc26411d45bceee8a9f46a1218` |

`file` identifies both as DOS/MBR FAT16 images. No full container extraction
was performed.

## Staged firmware sets

The `original/` directories preserve the extracted files. The `linux/`
directories are byte-identical copies with mode `0644`.

### 2020

| File | Size | SHA-256 |
|---|---:|---|
| `venus.mdt` | 6,812 | `26e334fbf6075725b2ce3b452bdc11d81aea90bddf1b530b00040d27a54d3bb3` |
| `venus.b00` | 212 | `6670f390ea65298987e3d1b0cf906fc8125b4c4a1a0c09de5617f2f4858dfa6a` |
| `venus.b01` | 6,600 | `3969db9bfdff4c44b7de1dc0df678274255f5e0443475b47b2d9df60beceecb8` |
| `venus.b02` | 614,056 | `08fb41dc488057b9465b95e92e93eb4459be0cfc486b76ffdfa54fef3efe441d` |
| `venus.b03` | 7,208 | `231a3b64b2dbbec5a276d34487afafa8de74341b0eba3923dd1a510cf2fd8be0` |
| `venus.b04` | 32 | `43b09596e1496809aaa964b34c146580f0566c86bc9d7218a1288fd15fb93424` |

### 2022

| File | Size | SHA-256 |
|---|---:|---|
| `venus.mdt` | 6,812 | `063fa9f9447ebd4f55453c1765896a5a35185bbdd3c922198afccf39ff0e9909` |
| `venus.b00` | 212 | `7afe3ae1fcea0abfbce7e3eda90efed066a463de91d6e5c302f24759ed17508b` |
| `venus.b01` | 6,600 | `59e69a79113e47cb2ff786a78fa0488d1023a9f4f2aed46b85efe20443c0752b` |
| `venus.b02` | 617,460 | `8b08e351bb73ff1252cfe790e9ad55c2ffe98330205c3b61e856f60061fcecae` |
| `venus.b03` | 7,208 | `7456e51558b86b5dbf71a4185f15879182ca899da7a10cc4801c83faa9f407c3` |
| `venus.b04` | 32 | `43b09596e1496809aaa964b34c146580f0566c86bc9d7218a1288fd15fb93424` |

## Format and loader verification

Both `venus.mdt` files are ELF32 little-endian ARM EABI5 executables with:

- type `ET_EXEC`, machine `EM_ARM`;
- entry point `0x0f500000`;
- five program headers and no section headers;
- one Qualcomm hash/metadata header (`p_flags & (7 << 24) == 2 << 24`);
- three loadable `PT_LOAD` segments;
- relocatable Qualcomm flags on the load segments.

The first two split members are internally represented by the MDT metadata:
`venus.mdt` is byte-for-byte equal to `venus.b00 || venus.b01`. The three
loadable headers map exactly to `venus.b02`, `venus.b03`, and `venus.b04`.
Every referenced Bxx file exists and its size equals the corresponding
program-header `p_filesz`; all `p_filesz <= p_memsz` checks pass. No truncation
or missing segment was found.

The current loader contract is:

- `msm8937_res.fwname = "venus.mdt"`;
- `request_firmware()` in `venus_load_fw()`;
- `qcom_mdt_get_size()`;
- `qcom_mdt_load()` with PAS ID 9;
- `mdt_load_split_segment()` constructs `venus.b%02d` from the program-header
  index.

For this split MDT, metadata is already packed into `venus.mdt`; the loadable
segments are `b02`–`b04`. Keeping the complete stock family `b00`–`b04` in the
staging set is byte-preserving and does not invent any files.

The target DT has no `firmware-name` property. It should remain absent, so the
MSM8937 resource fallback selects `venus.mdt`. No `qcom/` subdirectory is
expected.

## 2020 versus 2022

Comparison: `DIFFERENT_LAYOUT`.

Both releases have the same ELF identity, five headers, three loadable
segments, and the same file sizes for `venus.mdt`, `b00`, `b01`, `b03`, and
`b04`. They differ in the signed metadata and in `b02`; the large load segment
is 614,056 bytes in 2020 versus 617,460 bytes in 2022. Program-header offsets,
the second load segment address, and its memory size also differ. Therefore
the releases must not be treated as byte-equivalent merely because the family
layout is similar.

Selected first-test release: **2022**, as the newer package and complete
format-compatible staging set.

## Intended destination (not installed)

```text
/lib/firmware/venus.mdt
/lib/firmware/venus.b00
/lib/firmware/venus.b01
/lib/firmware/venus.b02
/lib/firmware/venus.b03
/lib/firmware/venus.b04
```

Intended permissions are regular firmware files mode `0644`, owned by the
system firmware-installation mechanism. Nothing was copied to this
destination.

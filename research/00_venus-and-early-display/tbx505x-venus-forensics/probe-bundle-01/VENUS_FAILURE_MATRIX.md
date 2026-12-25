# Venus failure matrix

| ID | Likely layer | Signatures to collect | Safest next diagnostic | Do not change |
|---|---|---|---|---|
| A. MDT not found | firmware path/permissions | `venus.mdt` missing, `-ENOENT`, request_firmware failure | Verify `/lib/firmware/venus.mdt` name, mode, hash, and boot log | DT bindings or memory |
| B. bNN missing | firmware payload set | MDT found then `venus.b00`..`b04` request failure | Verify all six files and hashes as one set | Add arbitrary aliases or rename blobs |
| C. MDT parse/load | loader/format | MDT parse, segment, ELF, or `-EINVAL` errors | Capture complete filtered dmesg and file hashes | Secure/PAS or DT changes |
| D. PAS9 auth | secure firmware/authentication | PAS/SCM auth, protection, or permission denial | Preserve exact error and verify source firmware provenance | Disable secure boot or add guessed DT properties |
| E. `qcom_scm_restore_sec_cfg` | SCM/security configuration | SCM restore-sec-cfg failure or `-EPERM` | Capture SCM return code and boot ordering context | Change SCM ABI or secure settings |
| F. CB22/QCOM IOMMU | IOMMU/context bank | CB22, SMMU attach/map, translation fault | Capture IOMMU fault plus SID/CB and live DT | Add guessed stream IDs or QSMMU nodes |
| G. reserved memory | DT allocator/size/overlap | allocation failure, carveout overlap, address outside window | Record live reserved-memory geometry and `/proc/iomem` | Move unrelated carveouts |
| H. CP/video protection | memory protection/CP handoff | CP, video memory protection, or secure-region errors | Correlate firmware stage with SCM and IOMMU logs | Disable protection |
| I. GDSC power | power-domain sequencing | GDSC on/off, regulator, power-domain timeout | Capture power-domain and runtime-PM errors | Bypass power domains |
| J. clock | clock/reset | clock prepare/enable, rate, or reset errors | Capture clock names and first failing transition | Add guessed clock names/rates |
| K. HFI boot timeout | Venus firmware boot | HFI init/response timeout, watchdog | Capture first timeout and preceding firmware/SCM lines | Increase timeouts blindly |
| L. HFI version/protocol | driver/firmware ABI | version, queue, packet, or protocol mismatch | Record exact driver release and firmware hashes | Mix firmware from another target |
| M. V4L2 registration | kernel media integration | no `/dev/video*`, probe defer/failure, entity errors | Inspect module/dependency load and media topology | Rebuild or alter unrelated media drivers |
| N. `/dev/video` but decode fails | userspace/format/streaming | device exists but QBUF/DQBUF, format, or bitstream errors | Run one small local H.264 baseline/main test and capture logs | Network, 4K, stress, or concurrent tests |

The matrix is diagnostic guidance only. Every branch starts with the smallest
read-only capture and preserves the known-good stock DTB/firmware rollback.

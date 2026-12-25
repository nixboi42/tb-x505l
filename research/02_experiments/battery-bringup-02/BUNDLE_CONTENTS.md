# Evidence bundle contents

The bundle contains all ten reports, raw X505X and corresponding X505L DT blobs, decoded X505X DTS/JSON, stock boot/DTBO/recovery images, product metadata, vendor thermal file, pinned related source, retrieval/search/live receipts, baseline evidence and verification scripts.

Two large redundant files remain in the local output tree but are omitted from the ZIP: `firmware/x505x/image/vendor.img` and `dt/x505x/boot-kernel-decompressed.bin`. Their hashes are included in FILE_SHA256SUMS; vendor recovery has its own transfer/CRC receipt. The bundle is an evidence package, not a flash/deployment package. The original complete firmware ZIP was not downloaded.

FILE_SHA256SUMS hashes the local evidence files, including the two excluded files. The archive cannot include its own final SHA; EVIDENCE_SHA256.txt beside it records that value.

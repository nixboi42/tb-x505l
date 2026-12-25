# Preservation and static completion

The twelve original clock-topology reports and twelve requested stock reports are complete. `stock-firmware/PHY_MAPPING_PROOF.md/json` add the focused checkpoint proof without restarting the audit. Original clock enumeration and all correct completed mode/command/rate comparisons are retained; the incorrect timing-match conclusion is explicitly corrected.

`UNAPPLIED-stock-phy-timings.patch` is a design-only artifact. Its `git apply --check` returned0, with no application. Patch SHA256 `8e03d5561de5a54f49496125252c81112974fd93a91fdec36cc0b39798faa9bf`. Accepted PHY source SHA256 remains `dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113`; tracked diff remains `cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2`. Existing dirty/untracked accepted work is preserved, not reset or cleaned.

Final verification in `PRESERVATION_VERIFICATION.json` compares the original55-file tree's names/sizes/mtimes and rechecks all originally captured content hashes, validates required reports and source identities, and records no tablet/build/source mutation. This is preservation verification, not a repeated firmware investigation.

Compact evidence archive: `../clock-topology-investigation-02-evidence.zip`, with an external SHA256 sidecar. It contains the investigation reports/tables, reference sources, DTB/DTS/raw property and mapping proof, metadata/config extracts and boot/kernel analysis artifacts. The analysis helpers are included under `_analysis-tools/`.

The roughly5.9GB expanded filesystem images (`stock-firmware/filesystem-images/*.ext4`) are omitted from the compact archive, but remain available locally. Their extraction metadata is included; original stock partition identities and local scripts permit reproducing them. All other saved analysis files are manifested. No old Probe-04/05/10/11 result files are included for rewriting or changed.

Stop condition fulfilled: final decision is COPY_STOCK_PHY_TIMING_TEST as a future design recommendation; no build, hardware-test package, tablet access, reboot, deployment, unload or actual experiment occurred.

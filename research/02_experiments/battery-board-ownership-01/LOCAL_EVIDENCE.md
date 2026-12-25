# Local evidence search

Searches began locally, before online recovery. Inventories are preserved in queries/project-files.txt (6,421 paths at initial capture) and queries/downloads-files.txt (170 paths). Project searches excluded .git and work/ssh-libs: the initial rg traversal encountered access-denied files in that unrelated dependency directory. This is a scoped search, not a claim to have read every file on the computer.

The Downloads tree contains the existing extracted TB-X505L_USR_S001149_2210181723_Q00015_ROW package, including firmware images and host flashing files. No locally named schematic, boardview, PDF, PCB CAD or BOM was found in the initial project/Downloads inventories. Existing flashing programs were not run. Existing firmware was not extracted again.

The four project ZIPs are prior evidence bundles: battery-bringup-01, battery-bringup-02, battery-driver-port-01 and battery-driver-port-02. Their central-directory entries were inspected, including document extensions and chip-level-repair/schematic/boardview/product/chip/charger/USB/pogo/dock keywords. No electrical drawing or board document was found. Matching charger names are preserved Linux sources, reports and stock artifacts. The expanded text reports were searched once for identity and repair-document references. See queries/local-archives-documents.json and queries/local-content-matches.txt.

A read-only WSL filename search under /home/user/tbx505x for PDF, BRD, BDV, RAR, schematic, boardview and chip-repair names returned no candidates (excluding .git). Kernel source bodies and firmware payloads were not re-audited. Prior artifact content already establishes software names and registers; it cannot replace circuit evidence.

Preserved exact stock image/build.prop identifies ro.build.lt.id=LLG35003 and ro.build.dock_enable=1. Prior evidence supplies lxf_p400_b01 and p400_pcb. These are search keys, not physical PCB revision proof.

scripts/local_inventory.py indexes the archives and verifies all seven prior FILE_SHA256SUMS manifests: 6,286 entries, zero missing files or mismatches. Other prior source/donor manifests use different roots and were not interpreted as output-folder manifests. Read-only git status was empty; HEAD and the accepted build .config matched Phase 05. See VERIFICATION.json.

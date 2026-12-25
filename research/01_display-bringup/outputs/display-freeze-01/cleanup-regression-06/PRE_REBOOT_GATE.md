# PASS before hardware

Corrected V2 source/static gates, resumed module build, binary absence/presence, ABI and complete package checks passed before tablet access. Only c1-only_V2.patch is deployment delta; initial failed patch/build retained as superseded evidence. Shared vco_hw retained. AArch64/release7.1.3-msm89x7/this_module0x500/vermagic/KCFI/MODVERSIONS PASS; Clang22.1.8/pahole1.31; known-good UBWC/panel/DTB unchanged.

Working boot <UUID> complete journal/dmesg/module/DRM/passive state preserved locally before reboot. Capture SHA2568416c27dd440a8903ae961d62b767612ccceb11e118e9113ac0c17062348aa99; state tar SHA256d78e97f3da354b2d06ccce767cb13a8b95db8dfa01840f0ad1c4640f6a3dc13c, tar/expected boot/previous rc0 verified. Exactly one guarded reboot issued. No unloads, boot/config/module-tree edits, actual_brightness getter or brightness writes.

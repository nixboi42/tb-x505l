# Frozen known-good Probe-12

Base HEAD: 57ea9b913b941efb86215f9997e13c8ad7172986. WSL source stock-phy-build-12/source. Exact stock-kernel source identity remains RELATED_SOURCE.

Working boot <UUID>. MSM fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba. Package d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e. Reviewed evidence 25b0553a7732d9680f786e100de071326e4a1e27e35e28bd17270f9b844f4107. DTB 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d.

Full source archive includes Git objects, tracked and untracked files. SOURCE_DIFF.patch independently contains every tracked and untracked source change; changed-source holds individual copies. CONFIG, Module.symvers and utsrelease.h preserve ABI build inputs. package, build-provenance, tablet-evidence and the two evidence archives preserve all working artifacts, captured tablet state, manifests, stock DT/PHY comparison and primary-source extracts. Stock original image tree remains read-only at C:/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image; raw multi-gigabyte filesystem extraction is an external immutable analysis input, not required to recreate the module. Tool versions and exact commands recorded separately.

User confirmed fully usable LCD and working brightness. UBWC/panel/MSM RC0, this_module0x500, KCFI compatible, MODVERSIONS disabled. Correct PHY85/49/07, no sampled early overflow, nominal pixel71.4MHz/byte53.55MHz/VCO1713.6MHz. Historical HS timeout remains separate and unresolved. Full source archive contents are independently hashed against the working tree; see FREEZE_RECEIPT.json.

# Static/build/package and prior-boot preservation: PASS

Source/static gate completed before build and tablet access. Build used Clang 22.1.8 and pahole 1.31, unchanged config, separate module-only output. New MSM SHA256 `168f8d853c4a25b01678f7965f7f135516aab6d01fd8159c32cd507d11d7b3fd`; package `994af390b2c59d098511218d07ef7cb17600c83336aa7bb06b3280c691913857`.

ABI gate: AArch64, release 7.1.3-msm89x7, this_module 0x500, expected vermagic, KCFI init 0x6fbb3035 and 241 type IDs, MODVERSIONS disabled, deployment BTF absent as in the successful baseline. Config retains BTF_MODULES for struct layout. Source relationship remains RELATED_SOURCE.

Binary gate passed: SET_A runtime symbols absent, B1 ordinary direct strings absent, B2 symbols/provider hooks/power/VCCA/PLL strings present. Standard fbdev deferred callbacks retained. Frozen UBWC/panel/DTB bytes were reused unchanged. Package manifest, file count, safe paths and 0644 modes verified; no Image/boot.img.

Before reboot, working boot <UUID> was passively captured. Full journal/dmesg and module/DRM/clock/regulator/cached brightness state are off-tablet in working-boot-preserved.txt (SHA256 e237f8fe060663fa591aa62a0c6fcdd91f493bb3c9672728c534a1da874c981e). Existing working evidence state is off-tablet in working-state.tar.gz (SHA256 f6b1c667e72d2de2950de21a187aa3305d3bc98194ac7b251bbcb17f166af691), tar contents and boot ID/RC verified. No useful existing boot journal remains tablet-only. Previous result archives were rehashed and unchanged.

Exactly one guarded reboot was issued. No modules were unloaded, no boot files edited, no actual_brightness/DCS getter read, no manual clock changes.

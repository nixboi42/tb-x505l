# Disposable build and static patch validation

**Result:** PASS for compilation of both the production pair (0001+0002) and the temporary traced variant (0001+0002+0003) as `msm.ko`. This is compile/link evidence only; no hardware execution, regulator voltage measurement, or IRQ test occurred. The only build writes were under `/work/builds/tbx505x/module-audit-01/patch-review-01`.

## Inputs and commands

- Source copied with `rsync -a --exclude='/.git'` from `/work/tbx505x/worktrees/display-clang22-src` into `.../patch-review-01/source`. The real worktree was never patched. `git apply --check` of 0001+0002 succeeded in a separate disposable `patch-check` copy; applying them there and checking 0003 succeeded. All three patches were applied only to disposable build copies.
- Copied existing clean-repro `.config`, `Module.symvers`, and `vmlinux` into `.../patch-review-01/out`. Config SHA256 after `olddefconfig`: `0c5bfe131b1a3b50b0f2132399b21e24e24c46cd9a0f147e2bfafc6733d1e8fb`. This is a targeted module compile against prior coherent symbol/BTF inputs, not a fresh full Image build.
- Make arguments for every target: `-C /work/builds/tbx505x/module-audit-01/patch-review-01/source O=/work/builds/tbx505x/module-audit-01/patch-review-01/out ARCH=arm64 LLVM=/usr/lib/llvm-22/bin/ HOSTCC=/usr/lib/llvm-22/bin/clang HOSTCXX=/usr/lib/llvm-22/bin/clang++ HOSTLD=/usr/lib/llvm-22/bin/ld.lld HOSTAR=/usr/lib/llvm-22/bin/llvm-ar HOSTNM=/usr/lib/llvm-22/bin/llvm-nm HOSTRANLIB=/usr/lib/llvm-22/bin/llvm-ranlib LOCALVERSION=`. Targets: `olddefconfig`, `kernelrelease`, `prepare modules_prepare`, then `-j8 W=1 M=drivers/gpu/drm/msm modules`. Kbuild put `msm.ko` in the disposable source's `drivers/gpu/drm/msm/` directory.
- Compiler: Debian Clang 22.1.8 (1~deb13u4); linker: Debian LLD 22.1.8; kernelrelease: `7.1.3-msm89x7`. Final module `.modinfo` has `name=msm`, `vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64`, and dependencies `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper` (read via LLVM readelf because `modinfo` is unavailable in this VM).

| Variant | Build evidence | Validation SHA256 of BTF-bearing `msm.ko` |
|---|---|---|
| 0001+0002 | `build-production.log`: CC host, PHY core, 12 nm PHY; LD, MODPOST, BTF; exit 0, no `warning:`/`error:` lines | `1dc75f45eaafb8c8fdc1c5c1b15bd54e8d88bae055feff276693df58cefdf1e2` |
| 0001+0002+0003 | `build-trace.log`: same affected objects; LD, MODPOST, BTF; exit 0, no `warning:`/`error:` lines | `fcc0f13b9590f3f37fbfd714cae0ecd34b189a74541ad96133d8bd46feaf79aa` |

An early draft of patch 0003 used unavailable `clk_is_enabled()` and failed compilation. It was changed to this tree's declared/exported `__clk_is_enabled()`, and IRQ printk was moved after `complete()` to avoid delaying the DMA waiter. The final checked patch and builds are the identities above. The production patches do not change a public struct or export; temporary patch 0003 adds a field only to private `struct msm_dsi_host`. `checkpatch.pl` found no code warnings for 0002 or 0003. The byte-identical original 0001 raw diff triggers only submission-metadata warnings (missing commit description/sign-off); it was intentionally not rewritten or signed on behalf of anyone.

The validation modules include BTF linked against the copied clean-repro `vmlinux`; their hashes are **not** package hashes. A new deployment build must confirm module CRCs/dependencies against the actual working tablet kernel and hash the exact packaged binary after any BTF stripping. Successful compilation cannot establish VCCA voltage, PLL margin, GCC RCG behavior, DMA completion, or display function.

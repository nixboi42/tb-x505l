# TB-X505X `struct module` ABI analysis

Status: source-level root cause established and directly confirmed against the running kernel's config and BTF.

The first Stage B `msm.ko` has `.gnu.linkonce.this_module` size `0x4c0` (1216 bytes). The live stock MSM module and the already accepted custom panel/UBWC modules each have `0x500` (1280 bytes). The historical reference MSM is also `0x500`, not `0x4c0`.

The rejected build used `/home/user/tbx505x/session-2026-09-27/build/display-probe-02-resume1/.config` (SHA256 `9b64d33be71f4a81af44ac061d358cd61f38e8df84886a04a3c851588f7b26e5`). Its `CONFIG_PAHOLE_VERSION=120` resulted in `CONFIG_DEBUG_INFO_BTF` and `CONFIG_DEBUG_INFO_BTF_MODULES` being absent. Direct read-only capture of the running kernel's `/proc/config.gz` decompresses to SHA256 `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`; `/boot/config` has the same hash. The live config enables both BTF options and records pahole 1.31. It is byte-identical to the preserved PMOS config. The source's `lib/Kconfig.debug` requires pahole >= 1.22 for `CONFIG_DEBUG_INFO_BTF`; `CONFIG_DEBUG_INFO_BTF_MODULES` depends on it. The old WSL `pahole` was 1.20, so `olddefconfig` dropped both options.

`include/linux/module.h` conditionally adds four members under `CONFIG_DEBUG_INFO_BTF_MODULES`:

| Member | Offset in BTF-enabled control | Size |
| --- | ---: | ---: |
| `btf_data_size` | 1040 | 4 |
| `btf_base_data_size` | 1044 | 4 |
| `btf_data` | 1048 | 8 |
| `btf_base_data` | 1056 | 8 |

These 24 bytes shift the remaining members. `pahole` 1.31 on the rejected module reports `struct module` size 1216, 62 members, 64-byte alignment. The BTF-enabled disposable control module reports size 1280, 66 members, 64-byte alignment. The last member, `dyndbg_info`, moves from offset 1184 to 1208; end-of-members moves from 1208 to 1232, crossing the 1216-byte cacheline boundary. Rounding to the next 64-byte boundary produces the observed 64-byte increase. Thus the size difference is not 64 bytes of BTF fields: it is 24 bytes of conditional fields plus changed alignment padding.

The running kernel exposes `/sys/kernel/btf/vmlinux`, captured off-tablet at SHA256 `424688ec289746487f04fc13b2f7b4014eb92c170cc99debc0845afef0d2bac1`. `pahole` 1.31 reads its `struct module` as **1280 bytes, 66 members**, with the same four BTF members and offsets as the disposable BTF-enabled control. The decoder emitted warnings about unrelated declaration-tag IDs, but decoded the full `struct module` layout and size. This is independent confirmation of the kernel's actual runtime layout.

The complete direct conditional-symbol inventory for `struct module` and its embedded `struct module_memory` in this source is:

| Live versus rejected | Conditional symbols |
| --- | --- |
| **Changed**: live `y`, rejected undefined | `CONFIG_DEBUG_INFO_BTF_MODULES` |
| Both `y` | `CONFIG_MODULES_TREE_LOOKUP`, `CONFIG_SYSFS`, `CONFIG_MODULE_SIG`, `CONFIG_GENERIC_BUG`, `CONFIG_KALLSYMS`, `CONFIG_SMP`, `CONFIG_TRACEPOINTS`, `CONFIG_TREE_SRCU`, `CONFIG_BPF_EVENTS`, `CONFIG_JUMP_LABEL`, `CONFIG_TRACING`, `CONFIG_EVENT_TRACING`, `CONFIG_DYNAMIC_FTRACE`, `CONFIG_KPROBES`, `CONFIG_MODULE_UNLOAD`, `CONFIG_DYNAMIC_DEBUG_CORE` |
| Both explicitly disabled | `CONFIG_STACKTRACE_BUILD_ID`, `CONFIG_KUNIT`, `CONFIG_PRINTK_INDEX`, `CONFIG_FUNCTION_ERROR_INJECTION` |
| Absent from both generated configs, hence not enabled | `CONFIG_LIVEPATCH`, `CONFIG_ARCH_USES_CFI_TRAPS`, `CONFIG_HAVE_STATIC_CALL_INLINE`, `CONFIG_CONSTRUCTORS` |

`arch/arm64/include/asm/module.h` defines `struct mod_arch_specific` without additional conditional fields. This inventory comes from the exact `include/linux/module.h` conditionals and both saved `.config` files; it identifies BTF modules as the sole differing source conditional affecting the struct. `CONFIG_LOCALVERSION="-msm89x7"`, `CONFIG_MODULES=y`, `CONFIG_MODULE_UNLOAD=y`, `CONFIG_CFI=y`, `CONFIG_KALLSYMS=y`, `CONFIG_SYSFS=y`, and `CONFIG_TRACEPOINTS=y` are preserved in the final config; `CONFIG_MODVERSIONS` is disabled in both.

An initial control from the preserved PMOS config and a second control beginning with the directly captured live config both produced a `0x500` header and expected vermagic, using Debian Clang 22.1.8 and isolated source-built `pahole` 1.31. `olddefconfig` preserved `CONFIG_DEBUG_INFO_BTF=y` and `CONFIG_DEBUG_INFO_BTF_MODULES=y`. The final patched/traced MSM build also began from the captured live config in a separate fresh output tree and produced `0x500`. No analysis module has been transferred or loaded.

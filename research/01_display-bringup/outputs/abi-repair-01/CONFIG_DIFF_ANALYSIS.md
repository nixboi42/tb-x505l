# Live versus rejected configuration

The exact line diff is [config-diff.txt](config-diff.txt). Live input is the directly captured `/proc/config.gz` (decompressed SHA256 `72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e`); rejected input is the original failed build's `.config` (SHA256 `9b64d33be71f4a81af44ac061d358cd61f38e8df84886a04a3c851588f7b26e5`).

| Classification | Differences | Relevance |
| --- | --- | --- |
| `ABI_RELEVANT_TO_STRUCT_MODULE` | Live `CONFIG_DEBUG_INFO_BTF_MODULES=y` versus absent in rejected build | Adds four members to `struct module`; 24 bytes plus cacheline rounding yields `0x500` versus `0x4c0`. |
| `MODULE_ABI_RELEVANT_OTHER` | Live `CONFIG_DEBUG_INFO_BTF=y`; `CONFIG_PAHOLE_HAS_BTF_TAG=y`; `CONFIG_PAHOLE_HAS_LANG_EXCLUDE=y`; `# CONFIG_MODULE_ALLOW_BTF_MISMATCH is not set` versus absent | BTF-generation and module metadata policy. The accepted custom panel/UBWC contain no BTF, establishing that an absent module BTF section is permitted here. |
| `DRIVER_FEATURE_RELEVANT` | Custom `CONFIG_DRM_MSM_DSI_12NM_PHY=y`; three Lenovo TBX304X panel selections and INX panel selection appear after `olddefconfig` | The 12 nm PHY is required in the new MSM. The panel selections are source Kconfig defaults, not core module ABI changes; no new panel binary is deployed. |
| `IRRELEVANT_TO_CURRENT_FAILURE` | Compiler text Alpine Clang 22.1.8 versus Debian Clang 22.1.8; disabled Kconfig entries for `SCHED_CLASS_EXT`, `NET_SCH_BPF`, ML-DSA/OpenSSL support, and `IO_URING_BPF_OPS` | Toolchain/source-Kconfig metadata or disabled features. None is a conditional `struct module` field in this source. The numeric Clang version is 22.1.8 in both; vendor builds are not assumed byte-identical. |
| `IRRELEVANT_TO_CURRENT_FAILURE` | `CONFIG_FUNCTION_TRACE_ARGS` and `CONFIG_PROBE_EVENTS_BTF_ARGS` absent after BTF was disabled | BTF-dependent tracing options; they do not explain the `struct module` size difference. |
| `ABI_RELEVANT_TO_STRUCT_MODULE` (unchanged controls) | `CONFIG_CFI=y`, `CONFIG_MODULES=y`, `CONFIG_MODULE_UNLOAD=y`, `CONFIG_MODULES_TREE_LOOKUP=y`, `CONFIG_KALLSYMS=y`, `CONFIG_SYSFS=y`, `CONFIG_TRACEPOINTS=y`, and `# CONFIG_MODVERSIONS is not set` | These were not the difference; final build keeps their live values. |

The immediate cause is the older local pahole 1.20. This source's `lib/Kconfig.debug` requires pahole >=1.22 for `CONFIG_DEBUG_INFO_BTF`; `CONFIG_DEBUG_INFO_BTF_MODULES` depends on BTF. The fresh build uses isolated source-built pahole 1.31. Its only required new MSM driver option is `CONFIG_DRM_MSM_DSI_12NM_PHY=y`, selected by the restored custom Kconfig. [live-to-custom-config-diff.txt](live-to-custom-config-diff.txt) records every `olddefconfig` change; no module-core option changed from live.

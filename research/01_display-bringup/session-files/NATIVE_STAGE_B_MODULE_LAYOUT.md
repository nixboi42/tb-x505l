# Native Stage B module-loader finding

The first and only patched MSM insertion began at 2026-09-30T18:45:57+03:00 and returned rc=1 in the same second. Userspace reported `Invalid module format`. The live kernel emitted:

```
[76492.367598] TBX505X_STAGE_B_01_MSM_INSERT_START
[76492.405142] module msm: .gnu.linkonce.this_module section size must match the kernel's built struct module size at run time
```

The off-tablet journal stream recorded the same kernel diagnostic at monotonic time `76492.805755`. It contains zero `TBX505X_TRACE` lines. The module never initialized or probed a device.

Read-only ELF comparison:

| Module | SHA256 | `.gnu.linkonce.this_module` size |
| --- | --- | ---: |
| Captured stock MSM | `5561d868296a04722b5a29b9c9fb916571ece6025574834a6dda522cc5888c97` | `0x500` (1280) |
| Packaged patched/traced MSM | `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3` | `0x4c0` (1216) |
| Packaged reference INX panel | `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6` | `0x500` (1280) |
| Packaged reference UBWC | `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953` | `0x500` (1280) |

The local kernel source at `kernel/module/main.c:2155-2159` checks `shdr->sh_size != sizeof(struct module)` and returns `-ENOEXEC` with the exact observed diagnostic. Thus the patched MSM's module-header ABI is 64 bytes shorter than the accepted reference modules. The run proves the earlier static ABI gate missed this property. It does not establish which build configuration or header difference caused the size change.

The two companion modules inserted successfully, MSM remains absent, simpledrm/card0 remains active, and SSH remains reachable. No second insertion was attempted. No DSI packet, clock, PHY, DMA, or IRQ result can be inferred from this run.

The archived `native-stage-b-probe-01.sh` in the off-tablet directory was a proposed orchestration script and was never transferred or run. The executed one-attempt guard was `native-stage-b-msm-once.sh`; its SHA256 is `7ce0e884ea301b5ab01a65ebe47e38d55c9e8c48c5ab72a3dd2aa3f857982490`.


# TB-X505X responsiveness trials • 14 December 2026

## Follow-up • live swap trial

LZ4 is active until reboot. The stock startup policy remains Zstd. The initial reset removed zram0 and left swap offline temporarily. The installed zramstart helper recreated it with LZ4 at 2868 MiB and priority 300. The revised switch.sh has only been syntax checked. Reboot for the original configuration.

Five Zstd runs followed by five LZ4 runs used MADV_PAGEOUT on 64 MiB of the benchmark's own synthetic memory, then touched all 16,384 pages in a fixed permutation. All pages were nonresident before each recall. See tabs.c, zstd-live.txt and lz4-live.txt.

| Median of five | Zstd | LZ4 |
|---|---:|---:|
| Page out | 641.97 ms | 219.08 ms |
| Recall all pages | 284.50 ms | 296.96 ms |
| Median page access | 15.89 µs | 14.64 µs |
| p99 page access | 43.85 µs | 57.34 µs |
| zram allocated | 37,621,760 B | 38,240,256 B |

LZ4 cut page-out time by 66%. Full recall was 4.4% slower and p99 varied substantially. Test order and background load may affect this comparison. The bounded 1080p hardware decode completed with both algorithms and neither playback run used swap. Keep this temporary for everyday testing. There is no demonstrated video speedup.

The running 7.1.3-msm89x7 kernel has 1.9 GiB usable RAM, 2.8 GiB Zstd swap at priority 300, PSI and MEMCG, and both eMMC schedulers. See inventory.txt and live.config. No Android patches, GPU changes, CPU floor changes, boot writes or persistent tuning.

## Compression and read-ahead

The complete rerun in trials.log supersedes partial.log. The retry removed the leftover device and all six new devices. Only zram0 remained. Each row below shows the median of three runs per setting.

| Measurement | Zstd | LZ4 |
|---|---:|---:|
| 32 MiB write | 312.40 ms | 87.18 ms |
| 4 KiB read median | 8.44 µs | 6.51 µs |
| 4 KiB read p99 | 12.60 µs | 12.13 µs |
| Allocated | 17.95 MiB | 18.23 MiB |

LZ4 cut write time 72% and median read time 23% on this synthetic workload. Retain Zstd for now. If normal multitasking shows swap traffic and stalls, LZ4 is the first candidate to try.

The first three temporary zram devices received identical deterministic synthetic pages (32 MiB, varying random prefixes with zero tails). Direct reads verified every page. The first Zstd write took 313.51 ms and LZ4 took 87.22 and 86.08 ms. Median 4 KiB reads were 8.44 versus 6.51 µs. The third mm_stat field shows 18,821,120 versus 19,120,128 allocated bytes, a 292 KiB cost for LZ4. Real anonymous memory can compress differently. The first series stopped at a busy hot_remove. The updated trial.sh checks for the exact leftover device and retries cleanup.

The tablet's /usr/bin/zramstart already sets vm.page-cluster=0 and vm.swappiness=180. Keep those fixed. It reads deviceinfo_zram_swap_algo from the sourced device configuration. No override installed. Avoid resetting live swap for a workload with no measured swapping.

The existing /tmp/sw1080.mp4 test clip used v4l2m2m-copy with audio and display output disabled. The full 10-second run stalled with capture POLLERR and was terminated after 41 seconds. A bounded 210-frame run completed in 7.68 s. Both had zero swap-ins and swap-outs. This tests decode, not compositor frame pacing, network buffering or touch latency.

## Compiler experiment

Three separate WSL builds in /home/user/perf713.DF5mFx used the display-clean sources, the live config and LLVM 22.1.8. Only kernel/sched/core.o was built. The control was AArch64 ELF, ThinLTO emitted LLVM bitcode, and adding KCFLAGS=-mcpu=cortex-a53 produced bitcode with target-cpu cortex-a53. The two LTO configs matched. See compile.sh, compile.log and control.diff.

Before boot testing, resolve control drift including pahole 1.20 vs 1.31, missing BTF and added display options. Preserve the deployed DTB, and rebuild matching msm, goodix_ts and tbx505x_qg_ro modules plus initramfs for each separate test release. Keep the original boot entry, modules and images intact. Obtain explicit approval before flashing. Compare rebuilt control to ThinLTO alone, then ThinLTO to ThinLTO plus A53. Check touch after blanking, battery reporting, Venus, and storage tails at each step.

## Latency baseline

Median across three stock runs at 37 °C in baseline.txt. Same-core and cross-core pipe round trips were 10.88 and 23.23 µs (10,000 samples each after warmup). Direct 4 KiB random read p99 was 447.20 µs. Random write plus fdatasync p99 was 1.607 ms with a 1.546–2.584 ms range. Compare repeated runs, especially tail variation. Each run uses an unlinked 32 MiB file under /home/user on loop0p2 backed by mmcblk0p58. Only mmcblk0 is in scope. The scheduler test measures a single synchronous stream, so BFQ responsiveness under contention needs a separate mixed workload before adopting it.

## Scheduler results

The sequence was mq-deadline, BFQ, BFQ, mq-deadline, mq-deadline, BFQ. The exit trap restored mq-deadline and a separate SSH read confirmed it. No boot partition scheduler was touched.

| Median across runs | mq-deadline | BFQ |
|---|---:|---:|
| 32 MiB write | 540.25 ms | 565.11 ms |
| 4 KiB read median | 203.75 µs | 216.51 µs |
| 4 KiB read p99 | 458.44 µs | 473.13 µs |
| 4 KiB sync write median | 1053.08 µs | 1012.87 µs |
| 4 KiB sync write p99 | 1549.69 µs | 1471.25 µs |

BFQ had a slightly better median write result, but one run reached 4997.46 µs at p99 versus a worst run of 2383.50 µs for mq-deadline. With only three runs per scheduler and overlapping ranges, keep mq-deadline.

## GPU research

The live compatible is qcom,adreno-505.0. Prior GPU_ID.md explains why that is not independent proof of the silicon revision. Devfreq recorded time at 450 MHz with simple_ondemand. This is driver accounting, not a physical frequency measurement. The Android speed-bin 10 result for Adreno 504 at 364.5 MHz cannot justify changing this operating table. No clock writes. A portable shader comparison would need an offscreen EGL context on Mesa, the same viewport and fragment workload, synchronized frames and frequency and temperature logs. It would not measure Venus throughput.

[Android benchmark methods](https://github.com/starychenko/lenovo-tb-x505l-lowram-kernel/tree/main/benchmarks) · [Compiler trial](https://github.com/starychenko/lenovo-tb-x505l-lowram-kernel/blob/main/docs/R8_ENGINEERING.md) · [Clock tests](https://github.com/starychenko/lenovo-tb-x505l-lowram-kernel/blob/main/docs/GPU_OVERCLOCK.md) · [zram accounting](https://docs.kernel.org/admin-guide/blockdev/zram.html)

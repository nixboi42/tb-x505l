# Kernel patches

To build a kernel for the tablet, use the combined set in [install/patches](../install/patches) with the
[install guide](../docs/INSTALL.md). This directory keeps the original patches and the unfinished work.

Base: commit `15c904f9ffe013d23bbd71d3d2113b4e8ef12687` (`msm89x7/7.1.3`) in
<https://github.com/msm89x7-mainline/linux>. Apply `01-board-base` first. It produces the tree that every
other directory starts from. The directories are alternatives, not one long series.

| Directory | Status |
|---|---|
| `01-board-base` | GPU, panel driver and display nodes for the tablet |
| `02-display-clean` | Cleaned-up display series. Showed a correct image, but **failed full validation** (touch became unusable) |
| `03-display-installed` | The source of the display build that was installed and worked. Contains debug probes |
| `04-charger-port-unfinished` | Phase A battery framework plus its source baseline. No working charger driver. Do not use it to control charging |
| `05-venus` | Early 8 MB Venus memory node. Untested. The working fix only set `venus_mem` to `status = "okay"` and kept 4 MB, see [the result](../research/02_experiments/venus-decode-01/RESULT.md) |
| `06-touch-goodix` | Goodix panel-follower patch and a CPU topology change. Plain diffs against single files, not `git am` patches |

Directories 01 to 05 were checked with `git apply --cached` against the base on 2026-12-25. They were not rebuilt.

```sh
git clone --branch msm89x7/7.1.3 https://github.com/msm89x7-mainline/linux && cd linux
git checkout -b tbx505l 15c904f9ffe013d23bbd71d3d2113b4e8ef12687
git am ../tb-x505l/patches/01-board-base/*.patch
git apply ../tb-x505l/patches/03-display-installed/display-installed.patch
```

# tbx505x_qg_ro v4

The final battery driver, verified on the tablet on 14 December 2026. It is an out-of-tree module for kernel
7.1.3-msm89x7 that reads the PMI632 fuel gauge and never writes a register.

It reports capacity by coulomb counting, charging / discharging / full / not charging, voltage, current,
charge and time estimates, plus a `pmi632-usb` supply. It does not control charging and has no battery temperature.

Build against a configured tree for the running kernel:

```sh
make -C /path/to/kernel O=/path/to/build ARCH=arm64 LLVM=1 LOCALVERSION= M="$PWD" modules
```

Rebuild it after every kernel change. The original build, trial, install and rollback scripts are in
[research/02_experiments/battery-telemetry-02/scripts](../../research/02_experiments/battery-telemetry-02/scripts),
and the test results are in [RESULT.md](../../research/02_experiments/battery-telemetry-02/RESULT.md).

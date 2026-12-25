# Future controlled hardware-session checklist

## Preparation

- [ ] Confirm tablet power and a **tested recovery route** that can restore the flat `/boot/sdm429-lenovo-tbx505x.dtb` if normal boot/SSH fails. No offline command was proven in the VM audit.
- [ ] Copy this directory intact to `/root/tbx505x-display-probe-01` on the tablet; keep an independent copy off-tablet. Do not copy it to `/lib/modules` or replace the kernel.
- [ ] Connect over SSH and become root without losing SSH session context.
- [ ] `cd /root/tbx505x-display-probe-01 && sha256sum -c SHA256SUMS`
- [ ] `./tablet/00-preflight.sh` — stop on FAIL. Confirm current DTB hash is recorded; the VM stock-reference hash is not assumed.
- [ ] `./tablet/01-capture-baseline.sh` — preserve its `CAPTURE_DIR`.

## Stage A: DTB isolation only

- [ ] `./tablet/10-stage-a-install-dtb.sh --apply`
- [ ] Confirm printed stock backup path/hash, exact changed paths and `STAGE A INSTALLED; REBOOT REQUIRED; DO NOT RUN STAGE B YET`.
- [ ] Preserve `state/stage-a/stock.dtb`, `stock.sha256` and logs off-tablet if possible.
- [ ] Reboot **manually**. Reconnect by SSH.
- [ ] `./tablet/11-stage-a-verify.sh` — confirm `STAGE_A_PASS`, unchanged kernel, reviewed DTB, unloaded `msm`, simpledrm/card0 and exact live panel/PHY nodes.
- [ ] **STOP** if `STAGE_A_FAIL` or `STAGE_A_INCONCLUSIVE`. Use the booted rollback if SSH remains available.

## Stage B: manual native probe, only after Stage A pass

- [ ] `./tablet/20-stage-b-preflight.sh` — rechecks actual Stage A state and all module/dependency conditions.
- [ ] `./tablet/21-stage-b-native-probe.sh --probe` — keep SSH open if possible. Watch `PROBE_LOG_DIR` and `kernel-follow.log`.
- [ ] `./tablet/22-stage-b-capture.sh` — run even after a partly failed probe if SSH works.
- [ ] Copy `state/logs` off-tablet **before** reboot or another experiment. Record screen behavior separately; success requires actual observed output.

## Return to baseline

- [ ] If booted/SSH works, `./tablet/99-rollback.sh --rollback`.
- [ ] Preserve logs, then reboot manually.
- [ ] Verify stock DTB hash, no package blacklist, expected simpledrm/card0, `msm` unloaded and SSH.
- [ ] If boot fails, use the independently verified recovery route to restore the saved stock DTB; [RECOVERY.md](RECOVERY.md) deliberately gives no invented flashing command.

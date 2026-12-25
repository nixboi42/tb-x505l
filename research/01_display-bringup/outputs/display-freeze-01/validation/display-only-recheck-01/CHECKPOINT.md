# Display-only fresh validation checkpoint

## FINAL checkpoint (supersedes pending actions below)

DISPLAY_OTHER_FAILURE. Both clean test boots loaded MSM and accepted pre-blank40→20→40 setters, but correct native image was not confirmed. Boot1 user-reported dark/no backlight; one extra user-requested40 write also passed but did not visibly recover. User then explicitly requested one additional reboot/retry. Retry boot<UUID> showed boot logo before MSM, then user reported native interval “blank”. Current clean modules remain loaded on that retry boot. No further brightness/blank/unblank/reboot/reload/build/patch operation is authorized or performed. Read RESULT.md and both boot reports. Logs and tablet evidence archives are preserved; host loggers closed. Stop.

## Historical preparation checkpoint

User explicitly authorizes fresh clean display validation and, only after success, up to two additional reproducibility boots. Goodix is observational only and not a pass/fail criterion. No source/build changes. Exact setter errno is required; actual_brightness must never be read.

Host identities verified unchanged:

- Clean ZIP:f69a228edc0686b907dd7aa003996a058c22180d85760175e2535540796e98ff.
- MSM:03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a.
- Existing triage evidence:24ab5636b4ef73367b2b1235f8264ad6ab2dcbebc4f8e4b2ab2b6c464cace2e5.
- Additional current failed-boot preservation:b9a3456dba85e5eac4be1b219829863aec4a85b95565c218f1c3d76799fb606b; complete capture through2026-10-05 00:29:09 +03, same failed boot<UUID>.

Exactly one reboot command completed at2026-10-05 00:30:58 +03, uptime3631.13. Reboot receipt contains package and deployed ABI PASS. Device coordinator/root/tbx505x-display-clean-01/state/display-only-recheck-01-control contains a one-time boot1-reboot-attempted marker and previous boot ID. DO NOT send another reboot.

Two SSH baseline attempts at <LAN-IP> failed before connection with `No route to host`; neither executed remote baseline or loaded any module. Output names:boot1-preflight.txt andboot1-preflight-02.txt. User was asked to check Wi-Fi/current IP without another reboot or display test. Fresh boot ID/baseline is pending.

Windows independently checked <LAN-IP> TCP22: connect failed and ping returned DestinationHostUnreachable. This is not only a WSL SSH routing failure. Hold before loading; wait for the user to provide current tablet Wi-Fi/IP. Do not classify an unperformed display test as passed/failed or initiate boots2/3.

Local new test helpers are separate from accepted kernel source and original deployment tools. Passive status helper omits actual_brightness and MMIO/I2C operations. Brightness Python helper performs one down/restore pair per phase, prints os.write result/OSError errno, preserves JSON and sets a STOP flag on failure; no retry/blank is allowed after failure. It has not yet been transferred or run. No MSM insertion has occurred in this task.

The originally pending sequence below was resolved under the user's IP-range discovery authorization; do not repeat it. New setter helper hash215f30d7143240c0d354c5fa54d151fe60c963486a4729c7d6d7ae479e741934. Both baseline/package/ABI gates and pre-blank setter pairs passed; visual gate failed, so neither boot proceeded to blank/post-unblank. The old capture/status helpers must NOT be reused because they read actual_brightness.

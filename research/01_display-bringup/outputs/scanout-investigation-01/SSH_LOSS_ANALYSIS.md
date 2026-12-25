# SSH loss classification

**UNKNOWN.** Do not label a system hang from an unreachable network alone.

Confirmed records:

- MSM insertion rc0 and immediate-post-msm capture-complete response arrived over SSH.
- Host kernel stream includes all211 successful command transfers and later messages through uptime509.436657.
- One-shot SSH and logger subsequently exited255 with server not responding.
- Later read-only retrieval/status attempts failed with no route to host. Windows TCP/ping found <LAN-IP> unreachable, previous ARP entry absent, no USB Ethernet/NCM adapter attached.
- Last explicit Wi-Fi association record25.804334 is startup, not proof of Wi-Fi state at loss.

Source: original SSH_CAPTURE_LIMITATION.md, msm-once.txt, kernel-live.log and result. Empty final-capture/status output files and zero-byte tablet-state-attempt-01.tar.gz cannot prove remote command execution or absence of faults.

| Requested cause | Available evidence |
|---|---|
| Panic, BUG/Oops, watchdog, hard/soft lockup | No such post-insertion record in preserved stream |
| RCU stall or blocked task | No such post-insertion record |
| Memory corruption | No fault/corruption report; VIRTFB warning is not an address validation failure |
| Network-driver failure | No late wcn36xx/mac80211 failure/disassociation record captured |
| Power loss | No battery/PMIC shutdown or new boot evidence captured |
| Userspace death | No sshd/systemd failure evidence captured |
| Mere network unreachability | Positively observed, but cause unknown |

Absence of a streamed terminal fault does not exclude an abrupt panic/hang/power loss that prevented transmission. Likewise absent ARP can occur with Wi-Fi disconnect, changed address, poweroff, userspace/network failure or a whole-system hang. Display and networking must remain separate diagnoses.

SYSTEM_HANG_SUPPORTED, NETWORK_ONLY_SUPPORTED and POWER_LOSS_SUPPORTED are all **not established**. The source-correlated fbdev/statistics warnings do not themselves supply those mechanisms. Last record delivery proves only that a logging path remained usable through receipt of that record; it is not a full machine-health certificate afterward.

Next separately authorized run should pair off-tablet kernel stream with a lightweight boot-ID/uptime/network/battery/temperature/PM heartbeat, preserving host receive timestamps. Stream decisive display state synchronously before depending on delayed SSH retrieval. Record serial/pstore logs if already available without creating a new boot/configuration experiment. If panic/stall/thermal/network evidence appears, preserve and stop; do not recover automatically.

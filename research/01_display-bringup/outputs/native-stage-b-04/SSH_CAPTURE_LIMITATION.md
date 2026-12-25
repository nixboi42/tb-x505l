# Post-probe evidence retrieval limitation

MSM exact-path insertion returned0, and immediate-post-msm capture reported complete over SSH. The host stream captured all211 successful command DMA results and both decisive packet IRQ/DONE records.

The original one-shot SSH command later ended with255, server not responding. The continuous journal stream also ended with255, server not responding. The final read-only capture command could not connect; a subsequent read-only status attempt and evidence tar-stream attempt failed with no route to host. The empty tablet-state-attempt-01.tar.gz is a failed retrieval artifact, not valid evidence.

Read-only Windows TCP/ping checks found <LAN-IP> unreachable, its prior ARP entry absent, and no USB Ethernet/NCM adapter attached. No cause of SSH loss is proven. No reboot/retry/module unload/network change was performed.

Tablet directory to retrieve if connectivity returns in the same boot:
/root/tbx505x-display-probe-05-native-04-v2/state/native-stage-b-04

Expected boot ID<UUID>.

The host evidence bundle is complete for the available stream and local artifacts; it is explicitly incomplete for post-probe tablet-only snapshots.

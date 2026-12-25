# Exact touch fault

Live driver `Goodix-TS`, module `goodix_ts`; adapter `i2c-0` (BLSP1 QUP3), controller `78b7000.i2c`; device0-005d/address0x5d. DT compatiblegoodix,gt9110; detected ID9111/version4011. Bound driver and input4/event4 survive the failure.

```text
[516.746662] Goodix-TS 0-005d: Error reading 10 bytes from 0x814e: -110
[516.748679] Goodix-TS 0-005d: Error writing 1 bytes to 0x814e: -5
[516.750058] Goodix-TS 0-005d: Error reading 10 bytes from 0x814e: -5
[516.751174] Goodix-TS 0-005d: Error writing 1 bytes to 0x814e: -5
```

The first operation is the coordinate/status report read, not a configuration write or reset. The IRQ handler calls event processing then always attempts a one-byte zero acknowledgment to GOODIX_READ_COOR_ADDR0x814e, including after a failed read. Failed status access explains an alive input node with no useful events; it also permits repeated unacknowledged activity. The continuing IRQ is not proof of working touch data or deliberate user touching.

- -110 = ETIMEDOUT. The matching in-tree QUP implementation has state/transfer/completion timeout paths; the exact branch is not logged.
- -5 = EIO. QUP generic bus/QUP errors and short I2C message counts can produce it. Cannot distinguish controller error, arbitration or short transfer from these messages alone.
- QUP's detected NACK path maps to-ENXIO (-6), not-5. No -6/-121 (EREMOTEIO) occurs in the canonical current extraction. Do not relabel this as proven NACK/remote-I/O.

IRQ47 (GPIO65, gt9110) increased25949→26069 in five seconds; QUP IRQ33 increased93832→94072. Approximately24 touch IRQ/s and48 QUP IRQ/s at the sampled persistent stage. Earlier burst rate differs. No unbind/reset was done. Driver call-path interpretation uses the matching related source, not independently proven exact stock driver source identity.

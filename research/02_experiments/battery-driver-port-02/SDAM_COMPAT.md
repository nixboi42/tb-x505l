# Thin NVMEM persistence adapter

qcom_battery_sdam uses a borrowed, already-owned nvmem_device handle and snapshots nvmem_dev_size, which reads provider metadata, not hardware. There is no singleton, provider discovery, SPMI/regmap owner, probe or module-load transfer. The handle's owner must keep it alive and serialize multi-cell persistence transactions. No NVMEM read or write was executed in this phase.

Current nvmem_device_read/write return byte count on success; helpers require the exact bounded count, propagate negative errors and reject short transfer with -EIO. Transfers preserve bytes; later QG encoders must explicitly retain donor little-endian widths and signed current/temp interpretation. No native-width pointer is used as a persistence format.

Donor peripheral-relative layout (base 0xb100 is the provider's responsibility): valid 0x46/1, SOC 0x47/1, temperature 0x48/2, RBAT 0x4a/2, OCV 0x4c/4, current 0x50/4, time 0x54/4, cycle data 0x58/16, learned capacity 0x68/2, ESR charge/discharge delta 0x6a/4 and 0x6e/4, factors 0x72/2 and 0x74/2, PON OCV 0xbc/2. The adapter restricts requests to 0x46..0xbd and the exposed provider size, using subtraction-based bounds to prevent overflow. It never subtracts 0x40, accesses PBS triggers or reaches unrelated registers.

The existing qcom-spmi-sdam provider uses peripheral-relative offsets. Its internal readable region starts at 0x40, while nvmem config size is the hardware size value *32. A 0xbc cell may therefore be outside the exposed provider size: the adapter rejects it. Actual provider size, exclusive ownership, valid-marker transaction ordering, current/temp signed encoding, write endurance and compound read_all/write_all logic remain QG-phase validation. They are not hidden by a successful compile.

Compile/link evidence: real NVMEM metadata/read/write imports resolve against accepted vmlinux exports; the provider source and consumer header match the accepted build source byte-for-byte. Persistence functions exist for later callers but are never called by module initialization or this test harness.

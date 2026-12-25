# Dependencies remaining beyond Phase A

No unresolved dependency blocks the common-library compile. SMB5 and QG remain unported top-level hardware drivers; none is in this patch.

Later charger work still includes qpnp-smb5, smblib, charger-master battery.c callbacks, step charging/JEITA, thermal control levels and any required flash/storm support; hardware/IRQ initialization and unconditional charge enable must be inhibited until a separately authorized safety gate. Use 4.4 V/2.0 A and exact stock thermal/JEITA/profile units as preserved evidence, not donor fallback guesses.

Later gauge work includes qpnp-qg, profile interpolation, SOC/capacity/cycle algorithms, supplier ADC temperature handling, profile readiness/ownership, SDAM byte encoding and compound transactions. Current IIO processed-only/raw/30k differences and PMIC revision adaptation remain real dependencies. SDAM PON offset 0xbc must fit the actual exposed provider bounds. Shared profiles do not authorize charging.

Later private power-supply work requires typed per-device operations, explicit standard read mappings, lifetime-safe peer association, charger-master vote callbacks and separately justified userspace ABI. No private enum ordinal may be passed to current power_supply core. USB/PD/pogo/HVDCP/off-mode/display-dependent thermal policy globals remain isolated later work; no Android USB PHY/display stack was imported to satisfy compilation.

Production QG SOC/charge-counter depends on userspace-fed data; a functional matching production algorithm consumer remains unknown. Common compilation and profile representation do not establish battery percentage support.

Runtime cancellation/rearming/wake source safety, native debugfs diagnostics, consumer callback lock ordering, NVMEM ownership/size and hardware writes require later validation. No such validation was attempted on the tablet in this phase.

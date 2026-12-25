# Pogo / secondary charging path

**PRESENT in the exact stock X505X charging configuration.** The validated selected DT has qcom,pogo-state-gpio TLMM90 and qcom,pogo-enable-gpio TLMM130, alongside USB-state86 and OTG-enable94. This proves described board-path support, not an accessory's presence or a live electrical test.

Donor POGO_SUPPORT is defined in smb5-lib.h. Pogo low state can override APSD, choose1.5A policy, set ICL override, restart AICL, and change GPIO routing against OTG. No distinct pogo power_supply object appears in this six-file closure; POGO/THUB are private charger-type states within the USB/main path. battery.c forwards to that path. Do not equate this with generic SMB1355 parallel hardware: the overlay describes parallel chargers but physical population remains UNKNOWN.

Y-cable is an additional donor USB-PHY coupling via read_otg_id_adc, ycable_need_support and off_mode. The stock support strap127 is read in provider code, not a validated portable SMB5 binding. GPIO/role ownership, active levels and current selection need an actual scoped provider interface. None was fabricated or ported.

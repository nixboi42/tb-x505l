# Stock DT to hardware mapping

Physical topology remains unknown, so the correlation requested after topology discovery cannot be completed. The table preserves previously established software descriptions and explicitly leaves physical matches unresolved. No new DT interpretation or extraction was performed.

| Prior exact S001149 description | Software identity | Physical device / populated state / owned nets |
| --- | --- | --- |
| PMI632 on SPMI USIDs2/3, SMB5 charger block | Primary charger, QG/SDAM context | Exact PCB device/net/refdes not newly verified; family photo supports PMI632 in X505F only |
| PM8953 USIDs0/1 | Other PMIC | Not reassigned charging ownership from generic PMIC name |
| i2c_2 /soc/i2c@78b6000, qcom,i2c-pmic @8, smb1355 charger @1000 | Enabled overlay candidate019 fragment36 | UNKNOWN population, refdes, VIN/BAT and role |
| Same bus, qcom,i2c-pmic @c, smb1355 charger @1000 | Second enabled description | UNKNOWN population, refdes, VIN/BAT and role |
| USB-state86, pogo-state90 | Route/input detection labels | Connector/switch/status nets UNKNOWN |
| OTG-enable94 | Independent USB PHY owner | External power control net/polarity UNKNOWN |
| Pogo-enable130, OVP25 | GPIO policy labels | Switch/protection part, wiring and physical stop effect UNKNOWN |
| USB-ID124, y-cable strap127 | Role/classification labels | Physical routing and hardware interlock UNKNOWN |

Why nodes are enabled and whether variant overlays explain duplicated charger descriptions cannot be answered electrically. Both may be fitted, one may be an option, both may be absent, or descriptions may be shared across builds; none is promoted to a finding. Enabled DT status is not a fitted BOM.

When matching board evidence arrives, correlate every symbol/refdes, I2C strap, SPMI identity and GPIO net separately. Match document revision and stuffed-option table before assigning software owners. Until then, the misleading two-description-equals-two-chips interpretation remains rejected.

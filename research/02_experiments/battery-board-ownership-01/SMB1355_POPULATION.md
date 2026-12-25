# SMB1355 population on this tablet

**Actual count: UNKNOWN.** Zero, one and two devices remain unexcluded. No exact/shared-board BOM, boardview or fully correlated readable photo set was recovered. The family FCC photo is insufficient to assign absence or presence to this X505X board. No photograph was used to count a chip hidden by a shield or an unreadable marking.

| Candidate from prior DT | Population class on this unit | Refdes | Bus / address | Input / output | Enable / IRQ / sense |
| --- | --- | --- | --- | --- | --- |
| qcom,i2c-pmic @8, charger @1000 | UNKNOWN | UNKNOWN | Software: i2c_2, /soc/i2c@78b6000, 0x08; physical bus/address strap unverified | UNKNOWN | UNKNOWN |
| qcom,i2c-pmic @c, charger @1000 | UNKNOWN | UNKNOWN | Software: same described bus, 0x0c; physical bus/address strap unverified | UNKNOWN | UNKNOWN |

Both enabled descriptions occur in the preserved exact overlay candidate 019, fragment36, applied to the candidate001 base symbol. Their child offset 0x1000 is a described charger register block, not a third physical IC or an I2C slave address. Do not turn two nodes into two populated components.

No candidate is POPULATED_CONFIRMED, DNP_CONFIRMED or VARIANT_ONLY on this unit: a missing observation is UNKNOWN, not DNP. Family/variant scope belongs to the evidence document; it does not prove either candidate is a variant-only block.

Closure needs a revision/variant-matched fitted BOM or a readable marking/refdes/photo pair correlated with the relevant schematic symbols. A schematic symbol alone can describe an unstuffed option and does not prove fitted count without BOM/assembly evidence.

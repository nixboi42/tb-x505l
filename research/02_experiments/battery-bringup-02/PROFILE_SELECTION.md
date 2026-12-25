# Profiles and selection

Exact X505X stock contains two supplier profiles, both also present byte-for-byte in matched X505L stock:

| Supplier | Exact battery-type | Nominal name capacity | ID cell | Container tolerance |
| --- | --- | --- | --- | --- |
| ATL | ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | 4850mAh | 0x38=56 kohm | 0xf=15% |
| Sunwoda (LWN) | LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | 4850mAh | 0x15=21 kohm | 0xf=15% |

The raw DT specifies nominal IDs+tolerance, not explicit lower/upper cells. Related source `qpnp-qg.c:get_batt_id_ohm/qg_load_battery_profile` reads VADC_BAT_ID_PU2 and passes measured_ohm/1000 plus NULL battery-type to `of_batterydata_get_best_profile` in drivers/of/of_batterydata.c. It picks the closest **in-range** nominal ID. Integer limit=nominal*15/100: ATL limit8, accepted measured integer kohm48–64; Sunwoda limit3, accepted18–24. With integer truncation of measured ohm, these correspond to48000–64999 and18000–24999ohm under that implementation. Ideal continuous±15% intervals47.6–64.4 and17.85–24.15kohm are not the same as those integer boundaries.

Confidence: IDs/tolerance/profile bytes are SHARED_X505L_X505X_CONFIRMED; arithmetic boundary and fallback interpretation is SAME_FAMILY_ONLY / RELATED_SOURCE (recovered source4.9.122 versus accepted firmware4.9.205). Exact S001149 boundary algorithm is not independently proven. The56k live estimate lies comfortably in ATL under either interpretation.

Fallback: the inspected selector returnsNULL if no profile is in range, rather than choosing an out-of-range closest profile. QG profile-load failure leaves profile_loaded false. The code's error/null handling and missing-battery/debug paths require review before any port; they do not establish a safe fallback charging policy. `using_battery` assigns ATL/LWN enum after type matching; it is not an SKU override. No X505X-versus-X505L selector conditional was found in the recovered subset. Multiple supplier profiles are valid stock options; this does not prove both have been physically installed in the user's tablet.

## Supplier properties

| Property | ATL | Sunwoda | Same between suppliers? |
| --- | --- | --- | --- |
| `qcom,batt-id-kohm` | `<0x38>`; hex `00000038` | `<0x15>`; hex `00000015` | NO |
| `qcom,battery-beta` | `<0xd6b>`; hex `00000d6b` | `<0xd34>`; hex `00000d34` | NO |
| `qcom,battery-therm-kohm` | `<0xa>`; hex `0000000a` | `<0xa>`; hex `0000000a` | YES |
| `qcom,battery-type` | `"ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019"`; hex `41544c5f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | `"LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019"`; hex `4c574e5f53756e776f64615f343835306d41485f46475f61766572616765645f4d6173746572536c6176655f4a616e3374683230313900` | NO |
| `qcom,fastchg-current-ma` | `<0x7d0>`; hex `000007d0` | `<0x7d0>`; hex `000007d0` | YES |
| `qcom,fg-cc-cv-threshold-uv` | `<0x42fc70>`; hex `0042fc70` | `<0x42fc70>`; hex `0042fc70` | YES |
| `qcom,jeita-fcc-ranges` | `<0x0 0x96 0xee098 0x97 0x1c2 0x1e8480 0x1c3 0x1f4 0x1e8480>`; hex `0000000000000096000ee09800000097000001c2001e8480000001c3000001f4001e8480` | `<0x0 0x96 0xee098 0x97 0x1c2 0x1e8480 0x1c3 0x1f4 0x1e8480>`; hex `0000000000000096000ee09800000097000001c2001e8480000001c3000001f4001e8480` | YES |
| `qcom,jeita-fv-ranges` | `<0x0 0x96 0x432380 0x97 0x1c2 0x432380 0x1c3 0x1f4 0x3f52f0>`; hex `00000000000000960043238000000097000001c200432380000001c3000001f4003f52f0` | `<0x0 0x96 0x432380 0x97 0x1c2 0x432380 0x1c3 0x1f4 0x3f52f0>`; hex `00000000000000960043238000000097000001c200432380000001c3000001f4003f52f0` | YES |
| `qcom,jeita-hard-thresholds` | `<0x3733 0xd93>`; hex `0000373300000d93` | `<0x36b9 0xdbf>`; hex `000036b900000dbf` | NO |
| `qcom,jeita-soft-thresholds` | `<0x257d 0xfb3>`; hex `0000257d00000fb3` | `<0x2554 0xfdc>`; hex `0000255400000fdc` | NO |
| `qcom,max-voltage-uv` | `<0x432380>`; hex `00432380` | `<0x432380>`; hex `00432380` | YES |
| `qcom,qg-batt-profile-ver` | `<0x64>`; hex `00000064` | `<0x64>`; hex `00000064` | YES |

Both use max4400000uv, CC/CV4390000uv, fastchg2000ma, thermistor10kohm. Beta differs3435 versus3380. JEITA FCC triples are `<0 150 975000>, <151 450 2000000>, <451 500 2000000>`; FV triples `<0 150 4400000>, <151 450 4400000>, <451 500 4150000>`. Related step-chg-jeita source interprets temperature ranges in deci-degreesC (0–15.0,15.1–45.0,45.1–50.0); exact original cells are authoritative. Supplier raw threshold codes differ: ATL soft0x257d/0xfb3, hard0x3733/0xd93; Sunwoda soft0x2554/0xfdc, hard0x36b9/0xdbf. Source comments describe15/45C soft and0/50C hard; do not paste raw supplier-specific ADC codes across thermistor models.

FCC1 data ATL4729,4862,4961,4987,5005; Sunwoda4765,4883,4982,5023,5038 at temperature legends0,10,25,40,50. FCC2 ATL4941,4945,4970,4945,4945,4945; Sunwoda4945,4969,4988,4969,4984,4983 at encoded legends0xfffffff6,0,10,25,40,50 (first cell signed-source interpretation-10C). OCV and impedance curves also differ between suppliers. All corresponding supplier tables are identical **between X505X and X505L**.

| LUT subtree | Canonical property byte stream length | SHA256 (sorted property name+NUL+raw value) | Identical corresponding X505L subtree? |
| --- | --- | --- | --- |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,fcc1-temp-lut` | 74 | `80a4b65ac6c74a8699e2cfad882769924b247260005fec85c240f7ad600f1a4e` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,fcc2-temp-lut` | 82 | `5380056f3491a8d4e655f18b6715cc779af54dd3af27f6e0018136b3be1b591b` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-v1-lut` | 1418 | `95ada8fec8e9b5eb18ed9fc784057c02426b283dde89fb061c7bc072d40d67fc` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-v2-lut` | 1646 | `2afd74f48cab526e87448bea78fc1898eb7602042d114e8aee396898f84a11e0` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z1-lut` | 1418 | `1bcaaa8c92d9dddc45ccdeca0346fbbde352071598bc53d5fc2ed30d767a9545` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z2-lut` | 1418 | `d01d23282d6f25709b3598c44bf242467b2033215023247b9de75b2dc2a8dfa4` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z3-lut` | 1418 | `c7b48290276a7879b135864c51fe7e9c69ca5a9b6c4350cbe92e1c812d125ae2` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z4-lut` | 1418 | `5fb1d693b7e5cbb67c2cd746d0703adce9a53e7ff79f392eb0a7cf31b493b2ab` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z5-lut` | 1418 | `8cd1b13c1e17de9bd71764792e23b75f637582a00ebbf1ae4af6d1f3a417dfc2` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-z6-lut` | 1418 | `ab392ceea592e3511f0e6c59894b3f4044483c231c8af2450c971466b29e0f19` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y1-lut` | 1646 | `a1ec0d097240aa5b2a6720167781deffd43354b7198ea9c6428911fcdcc58d7d` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y2-lut` | 1646 | `7baa3c80e9f630864a22504938e73ecdbf2c080629cf4966595c8464fa55c3c9` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y3-lut` | 1646 | `7254e6de368a96bd2f48aa509dee519e7a5180a41d44a13abfe2f1634e1414d6` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y4-lut` | 1646 | `2d2fc3d239068f683e9d08245b52e44952da12541d364afea9590ee4e7eb86a0` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y5-lut` | 1646 | `9d527fdbf60f328637f0725077f66ec7c487a1dfc24b100863567e1c0cc62e0f` | YES |
| `/qcom,battery-data/qcom,atl_4850mah/qcom,pc-temp-y6-lut` | 1646 | `c739659aaceaa27b1070028b413141e6a5047d47d23ce5e533837d36bc7ae26a` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,fcc1-temp-lut` | 74 | `d868ef873fab8b063abd8578b02487c72aff5750e16c06e08b7a790313c4ea67` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,fcc2-temp-lut` | 82 | `f03534a6db6ca9374dc2768db3ebf6fc79b040c9c784f3baaa845deed7de146d` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-v1-lut` | 1418 | `6fc3fb23f23f0164c75c7ca0fc523650a4d4f6a74bfa94f28f7b99cb712b4516` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-v2-lut` | 1646 | `8c664e13b10eb2e4280ced67402a1907bdc67b18fff27215f3f803c55fc51a41` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z1-lut` | 1418 | `184d562e1ecdcc2674319c71f97f8b21c6f994f055456fc7620bded22ce82c26` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z2-lut` | 1418 | `a6b49249883e8d3ea78ab01e2fe13d3bc7f08612f2872f91e49216cf0f41eb80` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z3-lut` | 1418 | `90d2642d029c3d9d73201b5ea315e817c7eb2f5993e47188ace6bcafdd078e48` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z4-lut` | 1418 | `6d0c988e8c6ec58eff71bf1ceadc066b3bb7b774715364a1a483d352fc617b30` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z5-lut` | 1418 | `bbf424cc67e160c638bfd1e3bc5ef9f7f86d5cf638656889b655f99930d33172` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-z6-lut` | 1418 | `905f640b3a18630cc04ae58f373ef14f055e5112a328ed7f7630ee2b77ab645b` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y1-lut` | 1646 | `0b53f5005a3b4f6982c3f6cdf6ec40cefa4a5fa0ffe229fb8bc1dd39763e9c79` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y2-lut` | 1646 | `ba25a3368a0707c14e912f0a7d1c66bcbcb4db8ab50f4ccbd4b2af58b3fbd7d3` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y3-lut` | 1646 | `7d343e9128b69937b5773e030f16fffa0cf407d333e4d9be82d839e47d71fad4` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y4-lut` | 1646 | `f01569f6bf2920cbbf9203587f9980ba585e9426bbb0c902ecb23a3dbfdee716` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y5-lut` | 1646 | `6bc387d60cbba754a424298d4995ce6d88423ba09ededd19e6d1c9ca5ed7e61f` | YES |
| `/qcom,battery-data/qcom,sunwoda_4850mah/qcom,pc-temp-y6-lut` | 1646 | `724bcc1c9140a68ecbeac5a5d63783ff6693a61ee2ad72eb40cf68ce15b1a3fc` | YES |

Canonical hashes are comparison aids, not hashes of original DT subranges. Complete original LUT bytes are retained in candidate-001.json/dtb and power-property-comparison.json. No profile, voltage, current or thermal value was changed.

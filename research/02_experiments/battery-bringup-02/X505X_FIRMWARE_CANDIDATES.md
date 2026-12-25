# Exact X505X firmware candidates

Accepted: `TB-X505X_USR_S001149_2210181725_Q00015_ROW.zip`, recovered from the [exact product directory](https://mirrors-obs-2.lolinet.com/firmware/lenowow/2019/Tab_M10_HD/TB-X505X/). [Archive URL](https://mirrors-obs-2.lolinet.com/firmware/lenowow/2019/Tab_M10_HD/TB-X505X/TB-X505X_USR_S001149_2210181725_Q00015_ROW.zip).

Product identity was checked in the recovered `firmware/x505x/image/build.prop`, not inferred from the archive name:

| Field | Recovered value |
| --- | --- |
| Product/model/device | Lenovo TB-X505X / TB-X505X |
| OTA model / region | LenovoTB-X505X_ROW / ROW |
| Software version | TB-X505X_S001149_221018_ROW |
| System fingerprint | Lenovo/TB-X505X/TB-X505X:10/QKQ1.191224.003/X505X_S001149_221018_ROW:user/release-keys |
| Android / build ID | 10 / QKQ1.191224.003 |
| Security patch | 2021-12-05 |
| Hardware platform | p400_pcb |
| External version | SHIPPING_LLG35003_T149_1018_FUSED |
| Embedded kernel | 4.9.205-perf+, clang 8.0.12; #1 SMP PREEMPT Tue Oct 18 17:52:58 CST 2022 |

Archive length 2,419,862,484 bytes, ETag `"68e5eea3-903c2bd4"`. Selective HTTP range recovery validated Content-Range/unchanged ETag, ZIP CRC and member SHA256. Full ZIP was not downloaded: no full original archive SHA is claimed. These are exact-product raw firmware contents from a public mirror; Lenovo cryptographic authenticity was not independently established. Binary `.t` identity members are opaque and were not presented as plaintext fingerprints.

| Recovered image | SHA256 |
| --- | --- |
| boot.img | `d0307cb40215358a3c79d017d618b305892b1c1ad14c64b8e512f3c5b9bd929a` |
| dtbo.img | `f9f8e586411b1208acc95aec2638bc7bfb93a0c5b9cfddd47d3ce59943c65343` |
| recovery.img | `5a8dc79749b29eb8fca683bcc69b9cdec2a59c63c04c0a428b0f047d4837ac95` |
| vendor.img | `23907b2dc4b35dac04d446400940d6f7f856e9a5394752cd583bcc6229445e30` |

Full member inventory and transfer receipts: `raw/x505x-zip-inventory.json`, `raw/x505x-recovery-receipt.json`, `raw/x505x-vendor-recovery-receipt.json`.

Local search covered project artifacts, prior candidate sets, session files, archives, Downloads and the stopped WSL filesystem. It recovered X505L Android firmware and old X505X Linux artifacts, but no verified local exact-X505X Android firmware before this download. The old X505X Linux artifacts lack charger/QG/profiles and are not stock evidence. Search inventories are retained under `raw/local-*` and `raw/wsl-artifact-inventory.txt`.

Other online leads, not selected as matched-release comparison inputs: [S001144 Android-Dumps](https://gitlab.com/Android-Dumps/lenovo/TB-X505X), [S001148 dump](https://github.com/XenStuff/lenovo_tb-x505x_dump). Their advertised fingerprints identify older releases; their raw images were not recovered or independently compared here. The accepted S001149 candidate is the matching release for the available X505L S001149 firmware. Conclusions are scoped to this pair, not every regional/historical build.

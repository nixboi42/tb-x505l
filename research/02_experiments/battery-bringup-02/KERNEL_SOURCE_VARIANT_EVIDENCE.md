# Source and variant evidence

Checked [Lenovo open-source portal](https://pcsupport.lenovo.com/re/ko/solutions/HT511330); an exact source release matching X505X S001149/4.9.205 was not recovered. Related source recovered from [Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X](https://github.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X), branch `4.9.122-TB-X505`, commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25`. This is a community repository, not an authenticated Lenovo production release. Its Makefile reports4.9.122, so repository naming is not sufficient for EXACT_X505X_CONFIRMED source classification.

Recursive Git tree was complete/not truncated. 137 selected board/profile/power/ADC/build source files were retrieved without errors; repository metadata, pinned commit, full path tree, per-file URLs/SHA are preserved in source/x505x/repository.json, tree.json, retrieval-receipt.json. Content searches are scoped to that retrieved subset; no unsupported claim of searching every source blob is made.

| Recovered include link | Evidence |
| --- | --- |
| sdm429-mtp.dts | includes sdm429.dtsi and sdm429-mtp.dtsi |
| sdm429.dtsi | includes sdm439.dtsi |
| sdm439.dtsi | includes sdm439-pm8953.dtsi and sdm439-pmi632.dtsi |
| sdm439-pmi632.dtsi | includes pmi632.dtsi; battery-data includes ATL4850 + Sunwoda4850; both charger and QG reference the container |
| sdm429-mtp.dtsi | includes sdm439-mtp.dtsi |
| P407 alternatives | sdm439-p407/pmi632-p407 chain substitutes SCUD7000; not accepted for X505X S001149 |

Recovered normal shared family include chain explains the binary topology and profile values. Separate exact X505X and X505L production build invocations/include chains are **UNKNOWN**. There is no recovered explicit X505X/X505L split selecting different batteries; no such conditionals were found in inspected files. `CONFIG_KERNEL_CUSTOM_P407` is an observed alternative-product conditional, not evidence that this tablet uses P407. `raw/source-variant-matches.json` records all matched lines and paths.

The stronger equality proof is the actual firmware:84 corresponding X505X/X505L DT blobs and stock configs match byte-for-byte, and vendor thermal file matches. This proves shared compiled DT configuration for these releases even though exact corresponding production source remains unavailable. Decompressed stock kernel binaries differ; execution equivalence and timer/register defaults remain unproven.

Current7.1.3 source copied from the stopped WSL VHDX is also RELATED_SOURCE, not established byte-exact shipped source. Running config, driver registrations and symbol names are preserved from actual live reads in baseline/. No source checkout or live kernel was modified.

import pathlib,json,collections
R=pathlib.Path(__file__).resolve().parents[1]
I=json.loads((R/'raw/implementation-receipt.json').read_text())
B=json.loads((R/'raw/base-identity.json').read_text())
D=json.loads((R/'raw/donor-classification.json').read_text())
P=json.loads((R/'raw/power-supply-classification.json').read_text())
C=json.loads((R/'raw/compiler-symbol-closure.json').read_text())
def write(n,t):(R/n).write_text(t.strip()+'\n',encoding='utf-8')
def table(header,rows):return '| '+' | '.join(header)+' |\n| '+' | '.join(['---']*len(header))+' |\n'+''.join('| '+' | '.join(map(str,row))+' |\n' for row in rows)
hashes=table(['Identity','SHA256'],[(k,I[k]) for k in ['accepted_baseline_archive_sha256','source_manifest_sha256','patch_sha256','module_sha256','config_sha256','kernel_symvers_sha256','compiler_sha256','pahole_sha256']])
files=table(['Target file','SHA256'],[(x['path'],x['sha256']) for x in I['source_files']])
write('00-SUMMARY.md',f'''
# TB-X505X battery framework Phase A

**PHASE_A_COMPILE_COMPLETE**

Common support compiles for **7.1.3-msm89x7**, AArch64, with Clang 22.1.8, W=1, KCFI and the accepted configuration plus exactly `CONFIG_QCOM_BATTERY_COMMON=m`. The final clean build compiled all four C objects, linked the module, passed modpost, and generated module BTF with zero compiler/build warnings. No SMB5/QG top-level driver was introduced or enabled.

Port: four C files (voter, battery-data, SDAM and PM), four namespaced public headers, two local Kbuild/Kconfig files and two parent integration edits. One Phase-A patch, checked forward against the accepted baseline index and backward against the edited tree. Exact files and SHA256 values are in PHASE_A_FILES.md and SOURCE_SHA256SUMS.

The actual module has **51 normal kernel imports**, all resolved by the preserved accepted vmlinux export table; **25 GPL exports** in `QCOM_BATTERY_COMMON`; **zero unresolved symbols**, including zero donor-private Qualcomm imports. The compiler opened 534 distinct headers. This establishes Phase-A closure only; it does not establish closure for the deferred SMB5/QG drivers.

Votables retain donor MIN/MAX/SET_ANY, replacement/disable behavior, callback-under-mutex, first/repeated-vote handling, equal-result effective-client retention and rerun semantics. Ten election/query/callback bodies match the related donor after namespacing and the documented invalid-type unlock correction. Host tests of the actual production C passed **21,306 assertions**, including concurrent votes, allocator failures, both exact stock profile tables, 56 kOhm ATL, 21 kOhm Sunwoda and no out-of-range fallback. ASan/UBSan reported no errors.

All 59 missing power-supply properties and all 204 frozen donor files are classified. Phase A adds **0 global enum values, 0 private enum values, 0 aliases and 0 power_supply core changes**: this library has no power-supply consumer or descriptor. Private get/set and userspace contracts are deliberately deferred until the actual driver consumers exist. The standard read-only INTERNAL_RESISTANCE equivalent is identified; the writable donor SOH ABI is not blindly mapped to read-only STATE_OF_HEALTH.

The profile parser represents all 16 LUTs per supplier, retaining raw 32-bit cells, temperature signs and all additional properties through an owned OF reference. SDAM uses bounded, byte-exact, peripheral-relative NVMEM transfers with a borrowed provider handle and no automatic initialization I/O. Native void alarms defer sleepable work while retaining a registered wake source; cancellation precedes synchronous work drain and wake-source release.

Worktree: `{B['worktree']}`, branch `{B['branch']}`. Accepted baseline: `{B['accepted_baseline_commit']}`. Permanent source content/status are unchanged. Prior-phase manifests verified unchanged: 590 battery01, 555 battery02 and 4,659 design01 files. The tablet was never connected to or accessed during this phase; nothing was loaded or deployed.

This is compile and bounded logic evidence. Alarm wake-from-suspend, NVMEM provider bounds/ownership, hardware IRQs, charging policy and production QG SOC userspace consumption remain later validation. Compiling this library does not provide battery percentage or charging support.

{hashes}

**One next action:** begin a separate compile-only SMB5/charger-master port against this common library, preserving inhibited hardware/DT binding.
''')
write('WORKTREE.md',f'''
# Isolated accepted source baseline

Original checkout: `/home/user/tbx505x/src/msm89x7-linux`. Original HEAD `{B['original_head']}`, tree `{B['original_tree']}`. Branch `hw/display-probe-02` was not changed. Its accepted working display changes were frozen, copied into the isolated checkout and committed there as a baseline; no battery change was made to the original checkout.

New genuine Git worktree: `{B['worktree']}`. Windows access: `\\\\wsl$\\Debian\\home\\kerem\\tbx505x\\worktrees\\battery-phase-a-src`. New branch `{B['branch']}`. Initial worktree status at original HEAD: clean. Accepted baseline commit `{B['accepted_baseline_commit']}`, tree `{B['accepted_baseline_tree']}`. Status after baseline commit: clean. Phase-A edits remain uncommitted and reviewable there.

Full accepted tree identity: SHA256 of `git archive --format=tar {B['accepted_baseline_commit']}` = `{I['accepted_baseline_archive_sha256']}`. Git's object/tree IDs and the archive SHA identify the full kernel, not the old partial API snapshot. `raw/accepted-baseline-reconstruction.patch` records the accepted working delta, including the pre-existing untracked PHY source. This is a baseline reconstruction artifact, separate from the one battery Phase-A patch.

Initial original status, original tracked binary diff SHA `{B['permanent_diff_sha256']}`, untracked content hash and final checks are retained in raw/base-identity.json and permanent-*-status.txt. Final checks found identical original status, tracked diff and untracked bytes. Only Git worktree/branch metadata was added to the shared repository.

Separate build directory: `/home/user/tbx505x/worktrees/battery-phase-a-build`. No original build object, source, display artifact or tablet file was changed. Reviewable Windows source copies are in this output's source/ directory, with exact correspondence checked through SOURCE_SHA256SUMS.

Local Debian initially returned RPC failure and then became available. The explicit Windows service-start attempt failed due to OS service permissions; no service configuration was changed. Tools were already installed. No tablet transport or password was used.
''')
write('PHASE_A_FILES.md',f'''
# Frozen donor and final port files

Related donor commit `{D['commit']}` (4.9.122-TB-X505), not authenticated S001149/4.9.205 production source. All 204 prior pinned source receipts were rehashed; ten required/reference files are copied under staging/donor/. No top-level charger/gauge source is in the target worktree patch.

Donor classification counts: {json.dumps(D['counts'],sort_keys=True)}. PHASE_A_REQUIRED denotes an imported part or a required semantic reference, not permission to import every line of that file. Generic donor kernel headers are UNUSED for import and supplied by the current kernel.

Final target: **12 files**, including 10 new files and two parent Kconfig/Makefile edits. `source/` contains their exact final bytes. These are the complete patch file set; no display/GPU/DT file is part of the battery patch.

{files}

All frozen donor files:

{table(['Donor path','Classification','Use'],[(x['path'],x['classification'],x['reason']) for x in D['files']])}

Full donor SHA256/size records: raw/donor-classification.json. Final source manifest SHA256 `{I['source_manifest_sha256']}`. Patch: patches/0001-qcom-battery-phase-a-common.patch, SHA256 `{I['patch_sha256']}`.
''')
write('VOTABLE_PORT.md','''
# Votable port

Source is the exact pinned related donor pmic-voter.c and pmic-voter.h, not an alternative voter implementation. Public names use qcom_ and QCOM_ prefixes; 15 functions export through QCOM_BATTERY_COMMON. Later consumer modules must import that namespace explicitly.

MIN chooses the lowest enabled value; MAX the highest; no enabled MIN/MAX vote returns -EINVAL/NULL. SET_ANY ignores value, ORs enabled bits and starts at zero. Client identity is a duplicated name with 16 slots; a new query can allocate a slot just as in the donor. Replacement updates the existing slot. Disabled votes retain their stored values but abstain in MIN/MAX. SET_ANY's stored value follows enabled. Bounds, first-vote and identical-vote suppression follow donor behavior.

Callbacks execute with the vote mutex held. Their return code propagates, and the new election state is retained even if callback returns an error; there is no automatic rollback. Callbacks run on first vote or effective-result change, not on equal-result client changes. In particular disabling an equal-valued winning client can leave the effective-client string naming that client: this surprising donor behavior is retained and tested. rerun_election invokes the callback with the stored effective result/client; it does not recompute or simplify election policy. Locked query APIs must be used inside callbacks. Recursive vote into the same votable would deadlock and is forbidden; later cross-votable callback lock ordering must be audited with the real consumers.

Ten normalized election/query/callback function bodies match donor source, as recorded in raw/election-core-equivalence.json. The impossible corrupt-type switch default now exits through unlock rather than returning with the mutex held. Negative type/null names/null client strings are rejected. Valid election logic is unchanged.

The registry uses a sleepable mutex and checks duplicate names under the publication lock, closing the donor check/publish race. Registry lookup borrows the owner's reference; clients must be quiesced before destroy. Client strings remain valid until destroy. Owners should use stable device-qualified names when later multi-device consumers are introduced; this phase does not invent peer-registration ownership.

The donor's functional debugfs status and force_val/force_active controls are retained, including forced callback behavior. Current debugfs_create_u32's void return is handled natively; optional debugfs failure no longer invalidates the election object. Status files retain THIS_MODULE ownership and native debugfs proxy operations: removal prevents/drains protected operations before the object is freed, and single_release does not dereference the votable. Functional controls require DEBUG_FS; no Android debug framework was imported. No voter is created by module load. The donor u32 force value is retained, including int interpretation by existing callbacks; this diagnostic override is not a charging control policy.

Host ASan/UBSan tests passed MIN/MAX/SET_ANY, replacement, disable, first/duplicate vote, equal-result retention, callback locking/error propagation, rerun, 16-client limit, invalid inputs, allocation failure and 4,000 concurrent vote updates. Host locks are pthread mutexes; this does not claim runtime kernel lockdep or consumer callback validation. Kernel W=1 compilation covered the DEBUG_FS-enabled implementation as well.
''')
write('POWER_SUPPLY_COMPAT.md',f'''
# Minimum power-supply strategy

**Phase-A additions: 0 global enum entries, 0 scoped private property IDs, 0 aliases, 0 power_supply core changes.** The common voter/profile/NVMEM/PM objects never call power_supply get/set or register a descriptor. Adding private values now would manufacture an unused ABI. All 59 missing properties have an explicit classification and preserved donor ordinal/reference; these ordinals are evidence only and are not compiled into the target enum.

The later strategy is standard read properties where their meaning and units match; device-scoped typed operations for private charger/gauge state and requests; separately specified userspace attributes/control only when required. Do not pass private integers through enum power_supply_property. Do not confuse actual/settled/detected current with a configured input limit. RESISTANCE's donor microOhm data has a standard INTERNAL_RESISTANCE read equivalent. Donor SOH supports writable algorithm-fed data and a -EINVAL readiness sentinel, while current STATE_OF_HEALTH is read-only 0..100: the whole donor ABI has no identical public substitute. QG full/termination current is distinct from charger termination current. Existing CHARGE_CONTROL_LIMIT/MAX implement thermal-level reporting; the SYSTEM_TEMP_LEVEL token is an orphan writeability case in this donor.

Classification counts: {json.dumps(P['counts'],sort_keys=True)}. Classification is exclusive per property; a category can indicate the later consumer even if that driver also exposes it in sysfs. POLICY_ONLY does not assert physical PD/connector features are absent.

{table(['Missing property','Donor ordinal','Classification','Decision'],[(x['symbol'],x['donor_ordinal'],x['classification'],x['reason']) for x in P['properties']])}

Private helper audit:

{table(['Donor API','Decision','Adaptation'],[
('power_supply_get_property / set_property','DIRECT_CURRENT_API_REPLACEMENT','Same native signatures for actual standard properties; private semantics use later typed ops, never an out-of-range enum cast'),
('power_supply_changed','DIRECT_CURRENT_API_REPLACEMENT','Same native notification; actual consumers and teardown are deferred'),
('power_supply_get_drvdata','DIRECT_CURRENT_API_REPLACEMENT','Same native accessor'),
('power_supply_get_by_name','DIRECT_CURRENT_API_REPLACEMENT','Current API exists; each retained reference requires power_supply_put; later binding should use explicit fwnode relationships'),
('power_supply_reg_notifier / unreg_notifier','DIRECT_CURRENT_API_REPLACEMENT','Native pair exists; later cancel work and drain notification users before freeing state'),
('SMB5 main/master property callbacks in battery.c','DEFER_TO_LATER_DRIVER_PHASE','Hardware/control master is not common Phase-A infrastructure'),
('smblib_get_prop_from_bms and private cross-driver properties','DEFER_TO_LATER_DRIVER_PHASE','Scoped typed gauge state/control contracts when real consumers are introduced'),
('of_batterydata_get_best_profile','SMALL_COMPAT_WRAPPER','Ported namespaced selector with correct owned OF references and donor tolerance/type behavior'),
('qg_batterydata_init/exit and profile ioctls','DEFER_TO_LATER_DRIVER_PHASE','Common parser ported separately; char-device/userspace algorithm contract is gauge-specific'),
('qg_sdam_*','SMALL_COMPAT_WRAPPER','Per-owner bounded NVMEM adapter; compound persistence policies deferred'),
('extended property get/set or supplier helper family','DEFER_TO_LATER_DRIVER_PHASE','No separate missing helper family was found among the seven actual power_supply function names in the inspected C closure; private enum/control semantics are the gap'),
])}

No FRAMEWORK_EXTENSION_REQUIRED case is established for Phase A. Later userspace compatibility may need device-specific extensions, but this phase neither guesses their ABI nor claims the entire SMB5/QG property gap is solved. Complete old references remain in raw/power-supply-classification.json.
''')
write('BATTERY_DATA_PORT.md','''
# Common stock-profile representation

qcom_battery_best_profile follows the donor selector used by both later stacks. Missing batt-id-range-pct defaults to zero; malformed non-missing tolerance returns ERR_PTR(-ENXIO). Up to four batt IDs per profile are supported. Choose the closest eligible nominal ID, keeping first-in-DT ties. Eligibility uses integer `(nominal_kohm * range_pct) / 100`; overflow is avoided with u64 arithmetic, without changing valid stock results. No eligible profile returns NULL. Optional exact type selection follows donor override behavior and is not used to force a live profile. Returned nodes carry owned OF references, fixing donor reference ambiguity.

Validated 15% stock range: ATL nominal 56 kOhm selects at integer 48..64; Sunwoda nominal 21 kOhm selects at 18..24. Tests cover every integer 0..100, exact 56/21, type/no-type and unknown type. No out-of-range nearest-profile fallback is allowed. No physical manufacturer is inferred and no ATL profile is hardcoded in the library.

qcom_battery_profile_parse requires the name and all 16 stock child tables: OCV v1/v2, FCC1/FCC2, impedance z1..z6 and y1..y6. Temperature columns and SOC rows remain raw 32-bit native-endian cells with all bits preserved. Signed temperature/coefficient interpretation uses sign_extend32(cell,31); no unsigned-temperature reinterpretation or voltage/current scaling is performed. Single-row FCC tables may omit row legends. Dimensions are checked before allocation; empty/misaligned tables, inconsistent row*column cell counts, missing tables and allocation failures return real errors and release all allocations/references. Lookup is scoped to the chosen profile's direct children instead of the donor global-name search; donor cleanup increment/infinite-loop and truncated-name bugs are not imported.

The profile owns its OF node, retaining all name, ID, FCC/OCV/impedance/temperature data plus raw max-voltage, fast-charge-current, CCCV, beta/thermistor, JEITA, profile version and other stock properties. The validated QG profile has z/y impedance tables rather than the unrelated older BMS rbatt_sf_lut ABI; these exact tables are preserved and no synthetic RBATT/FCC data is invented. Capacity, OCV, impedance lookup algorithms and QG userspace ioctls remain gauge-phase work. The immutable-use contract forbids caller modification or free until all readers are quiesced.

The host suite runs this actual production parser through an OF-data facsimile built directly from the prior exact X505X selected-power-tree.json bytes. Both suppliers' 32 LUTs and every legend/data cell compare to the preserved big-endian source. Charging legends begin at 0 C where stock specifies that; the discharge/specified negative legends decode -10 C. All allocation-failure points and malformed LUT dimensions are exercised under ASan/UBSan, with OF references returning to zero. The fixture is test-only and no DT node is deployed. File hash and raw-property count are in tests/fixture-source.json.
''')
write('SDAM_COMPAT.md','''
# Thin NVMEM persistence adapter

qcom_battery_sdam uses a borrowed, already-owned nvmem_device handle and snapshots nvmem_dev_size, which reads provider metadata, not hardware. There is no singleton, provider discovery, SPMI/regmap owner, probe or module-load transfer. The handle's owner must keep it alive and serialize multi-cell persistence transactions. No NVMEM read or write was executed in this phase.

Current nvmem_device_read/write return byte count on success; helpers require the exact bounded count, propagate negative errors and reject short transfer with -EIO. Transfers preserve bytes; later QG encoders must explicitly retain donor little-endian widths and signed current/temp interpretation. No native-width pointer is used as a persistence format.

Donor peripheral-relative layout (base 0xb100 is the provider's responsibility): valid 0x46/1, SOC 0x47/1, temperature 0x48/2, RBAT 0x4a/2, OCV 0x4c/4, current 0x50/4, time 0x54/4, cycle data 0x58/16, learned capacity 0x68/2, ESR charge/discharge delta 0x6a/4 and 0x6e/4, factors 0x72/2 and 0x74/2, PON OCV 0xbc/2. The adapter restricts requests to 0x46..0xbd and the exposed provider size, using subtraction-based bounds to prevent overflow. It never subtracts 0x40, accesses PBS triggers or reaches unrelated registers.

The existing qcom-spmi-sdam provider uses peripheral-relative offsets. Its internal readable region starts at 0x40, while nvmem config size is the hardware size value *32. A 0xbc cell may therefore be outside the exposed provider size: the adapter rejects it. Actual provider size, exclusive ownership, valid-marker transaction ordering, current/temp signed encoding, write endurance and compound read_all/write_all logic remain QG-phase validation. They are not hidden by a successful compile.

Compile/link evidence: real NVMEM metadata/read/write imports resolve against accepted vmlinux exports; the provider source and consumer header match the accepted build source byte-for-byte. Persistence functions exist for later callers but are never called by module initialization or this test harness.
''')
write('API_ADAPTATIONS.md','''
# Native API and lifetime adaptations

Alarm/work implementation is real, not a no-op compatibility shim. It calls current alarm_init with `void (struct alarm *,ktime_t)`, ALARM_BOOTTIME and alarm_start_relative. Initialization requires a real registered RTC and returns -ENODEV when unavailable. The atomic callback only marks pending, holds a registered wake source and schedules work; it never votes or performs NVMEM/PMIC I/O. run(data) is sleepable workqueue context. Work drains pending events while retaining wake ownership, and serializes the final relax with alarm delivery so a new event cannot lose its wake interval. Rearming is explicit; there is no cast of the old restart-return callback.

wakeup_source_register(dev,name) carries the owning device. There is no stub or synthetic RTC. Wake registration/relax/unregister are balanced. start is serialized with teardown. Destroy marks stopped before alarm_cancel, then cancel_work_sync, then relax and unregister. The control mutex is released before synchronous work cancellation because running work may be attempting to rearm. Such a rearm sees stopped and returns -ESHUTDOWN. Teardown is sleepable, external to the worker, and must occur once after all API users are quiesced. ALARM_BOOTTIME includes suspended time; the RTC/alarm subsystem owns suspend wake routing. No extra runtime-PM/noirq hardware policy is invented. Actual suspend/resume/rearming tests with charger/gauge consumers remain later work.

The common library registers no class, cdev, sysfs power supply or platform driver, so it has no class/remove/config-field consumer to port. The later native forms are class_create(name), a void platform remove callback, const power_supply property arrays and power_supply_config.fwnode via dev_fwnode/of_fwnode_handle. No old THIS_MODULE class argument, int-remove adapter, compatibility macro, of_node config field or invented platform probe was introduced. Char-device teardown and usercopy handling remain QG-only. Voter diagnostic debugfs uses the current proxy-protected API and native return types.

Safety-relevant width/unit audit: batt-ID tolerance multiplication uses u64 and signed delta uses s64; table dimensions are validated before positive count conversion/allocation; raw cells preserve all 32 bits with explicit signed accessor; SDAM transfer lengths are limited to at most 120 bytes before comparing NVMEM's int result; no voltage/current value is rescaled or assigned to hardware. The donor u32 debug force value and its int callback interpretation remain diagnostic donor semantics. No enum-conversion or callback cast hides an API mismatch.

Observed adaptations/failures: no production C compiler errors. Initial host shim errno interception and kfree const mismatch were corrected only in the test harness. A test initially assumed every LUT started below zero; corrected against actual stock charging/discharge legends. Build tooling initially selected pahole 1.20 and dropped BTF options; switched to the already-preserved real pahole 1.31, recovering an exact one-symbol config delta. The first BTF-enabled packaging attempt failed because preserved vmlinux had DWARF but no BTF; generated BTF on an isolated copy with target Makefile.btf flags. Original vmlinux hash remained unchanged. Explicit LOCALVERSION= removes the default dirty '+' suffix, producing exactly 7.1.3-msm89x7. Scripts/logs preserve the full correction trail.

No shared feature remains BLOCKED and no fake success/no-op helper was used. Kernel runtime wake ordering, debug-force operations and downstream policy callbacks were compiled/audited but not exercised on hardware.
''')
write('KCONFIG_KBUILD.md','''
# Phase-A-only build

One new symbol: CONFIG_QCOM_BATTERY_COMMON (tristate), inside POWER_SUPPLY, depending on OF, NVMEM, RTC_CLASS and PM_SLEEP. This phase builds it as m. Defaults do not enable it automatically. It does not select SMB5, QG, a DT consumer, parallel charger, USB role policy or a board-specific option.

Parent drivers/power/supply/Makefile adds qcom-battery-common/. Parent Kconfig sources the new local Kconfig. Local Makefile combines exactly voter.o, battery-data.o, sdam.o and pm.o into qcom-battery-common.ko. No build of qpnp-smb5.c or qpnp-qg.c is possible through this symbol.

build/config.diff proves the final accepted.config to phase-a.config change is exactly one added CONFIG_QCOM_BATTERY_COMMON=m line. Existing generic power, PM, RTC, NVMEM, debugfs and accepted display settings are unchanged. CONFIG_CFI is retained; no warning mask/type coercion or donor-only module dependency is introduced.

Actual command (existing tools, Linux build host):

```
PATH=/usr/lib/llvm-22/bin:$PATH make -C /home/user/tbx505x/worktrees/battery-phase-a-src \
 O=/home/user/tbx505x/worktrees/battery-phase-a-build ARCH=arm64 LLVM=1 LOCALVERSION= \
 PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole \
 W=1 -j4 M=/home/user/tbx505x/worktrees/battery-phase-a-src/drivers/power/supply/qcom-battery-common modules
```

olddefconfig/modules_prepare run in the separate build directory. Modpost consumes the preserved 15,052-entry accepted full kernel Module.symvers (not the empty module-only table). BTF base comes from the preserved full kernel's real DWARF converted on an isolated copy with target Makefile.btf/pahole 1.31 flags. No full kernel, DTB or tablet image was rebuilt/deployed. Exact command/flags/header dependencies, config, compiled module and BTF receipt are preserved under build/ and raw/.
''')
write('SYMBOL_CLOSURE.md',f'''
# Compiler-verified Phase-A closure

Final clean compile/modpost/link/BTF result: PASS. Module ELF architecture AArch64; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; depends field empty. **{I['imports']} ordinary ELF undefined imports all resolve in the accepted vmlinux exports; zero unmatched/unresolved imports and zero donor-private Qualcomm imports.** An ELF module retains standard imports for the loader; this is not a claim that nm reports no U entries.

Actual objects: voter.o, battery-data.o, sdam.o, pm.o plus generated module glue. {I['exports']} namespaced GPL exports, 534 compiler-opened distinct headers. Generated dependency .cmd files, raw/compiler-header-closure.json and compiler-symbol-closure.json contain the actual compiler/linker closure; prior lexical design inventory is not used as proof of resolution.

Accepted symbol table SHA256 `{I['kernel_symvers_sha256']}`. Native alarm, wake, NVMEM and debugfs provider sources/headers were compared to the accepted build source and match byte-for-byte (raw/provider-source-equivalence.json). All final imports have vmlinux providers. No implicit declaration, width/signedness/enum/callback warning appeared in W=1. No smblib/qg/qpnp/get_revid_data/Android/USB-board/private power_supply symbol is imported.

{table(['Actual ELF import','Provider','Export'],[(x['symbol'],x['provider'],x['export_type']) for x in C['imports']])}

Namespaced exports:

{table(['QCOM_BATTERY_COMMON export'],[(n,) for n in C['exports']])}

This is closure against the preserved accepted build exports and the accepted source snapshot. It is not a claim about all runtime tablet symbols or an authorization to load the module. No MODULE_DEVICE_TABLE, hardware alias, driver registration, probe, DT match table or power_supply descriptor is present. No module-load code touches NVMEM, alarms or charging hardware.
''')
write('COMPILE_LOG.md',f'''
# Compile evidence and iteration record

Final result: **PASS**, final clean build `build/03-compile-5.log`; four C objects compiled with W=1, native modpost, module glue, link and BTF generation. Final compiler/build warnings: **0**. Actual target `7.1.3-msm89x7`, AArch64. Clang 22.1.8 and LLD 22.1.8; real pahole v1.31. Compiler/pahole binary hashes and exact version text are preserved. No production C API/type error was encountered, and no warning was suppressed with a cast.

Iteration 1: common C and modpost passed, but automatic pahole 1.20 detection removed accepted BTF config. Preserve this preliminary evidence as initial-* and compile-1.log; it is not the final accepted-config result.

Iteration 2: selected existing pahole 1.31; accepted config now differs by only the new common symbol. All C and modpost passed; BTF packaging failed because the frozen full vmlinux contained DWARF but lacked .BTF. No source edit used to hide the failure.

Prepared an isolated copy of that vmlinux and generated BTF from its real DWARF with flags from target scripts/Makefile.btf (receipt and command in build/btf-base-receipt.json / 04-btf-base.log). The preserved original vmlinux hash is unchanged.

Iteration 3: module/BTF packaging passed. Metadata review found the default dirty checkout '+' release suffix. Set native make LOCALVERSION= explicitly. Iteration 4: clean object rebuild/modpost/link/BTF passed with exact final vermagic. Final review retained the original donor force_active diagnostic file mode 0444. Iteration 5: clean rebuild, modpost/link/BTF and the host suite all passed on those final bytes. Config remained an exact one-symbol delta. No old .ko was loaded or reused as the final artifact.

Host-only issues and their exact failed logs are retained under tests/: glibc errno include interception, kfree const signature, and incorrect assumption about stock charging temperature legends. All were corrected in the harness; production election/parser code was not changed to satisfy mistaken expectations. Auxiliary script corrections used target Makefile.btf rather than a nonexistent older pahole helper and the actual drivers/base/power/wakeup.c path for provenance.

{hashes}

Full final logs: olddefconfig, modules_prepare, clean-5, compile-5, host compile/run. `build/elf.txt`, modinfo.txt, undefined-symbols.txt, generated mod.c/.cmd/Module.symvers and source snapshots identify the actual artifact. One Phase-A patch is preserved. No install, insmod, reboot, DTB/initramfs generation, raw SPMI transfer or tablet command was executed.
''')
write('TESTS.md','''
# Bounded logic and integration verification

**PASS: 21,306 assertions.** tests/run.log is the completed ASan/UBSan run, compiling actual voter.c and battery-data.c copies whose bytes match the ported source. The host shim implements only allocations, pthread mutexes, generic lists, OF fixture ownership/reads, and nonfunctional logging/debugfs for this test. It implements no fake NVMEM, regmap, SPMI, charger, gauge or PM hardware access. The final kernel build separately type-checks real native PM/NVMEM/debugfs APIs.

Voter: MIN, MAX, SET_ANY enabled-bit/value distinction, first/identical vote suppression, replacement, disable, no-enabled -EINVAL/NULL, callback runs under mutex, callback return/error state retention, rerun, donor equal-result effective-client retention, registry lookup/duplicate rejection, 16-client exhaustion, invalid names/types and memory-allocation failures. Two host threads issue 2,000 votes each to one real ported votable; final client and min result match. No kernel hardware operation occurs.

Profile: 56 kOhm ATL, 21 kOhm Sunwoda, every ID 0..100 against donor integer tolerance ranges, no out-of-range nearest fallback, exact name override, unknown type, negative ID and overflow-safe ID arithmetic. Parse both actual stock profiles and all 32 LUTs; compare every raw temperature/SOC/data cell with the prior X505X big-endian evidence. Verify -10 versus 0 C legends as stock specifies. Fail each parser allocation and verify complete unwind, then reject malformed dimensions and confirm all OF references return to zero. The test-only fixture has no deployed DT consumer.

Source-equivalence check: ten donor election/query/callback bodies normalize identically after namespacing, except the explicitly allowed corrupt-type unlock path. Source hashes are retained in raw/election-core-equivalence.json.

Build/integration: final clean AArch64 W=1 compile with accepted config+one symbol; CFI retained; real modpost; 51 imports matched to accepted vmlinux, 25 common exports; exact release vermagic; BTF generated; git diff --check and forward/reverse patch checks passed. Native provider sources match accepted build sources. Permanent source and 5,804 files in the three prior-phase manifests remain unchanged.

Limits: no runtime kernel KUnit/lockdep, alarm/RTC wake test, real NVMEM/provider read/write, userspace QG algorithm consumer, charger policy or hardware safety-limit test was performed. Debugfs force handlers were compiled and audited but not invoked. This is exactly the authorized compile/host phase; hardware behavior remains unverified.
''')
write('REMAINING_DEPENDENCIES.md','''
# Dependencies remaining beyond Phase A

No unresolved dependency blocks the common-library compile. SMB5 and QG remain unported top-level hardware drivers; none is in this patch.

Later charger work still includes qpnp-smb5, smblib, charger-master battery.c callbacks, step charging/JEITA, thermal control levels and any required flash/storm support; hardware/IRQ initialization and unconditional charge enable must be inhibited until a separately authorized safety gate. Use 4.4 V/2.0 A and exact stock thermal/JEITA/profile units as preserved evidence, not donor fallback guesses.

Later gauge work includes qpnp-qg, profile interpolation, SOC/capacity/cycle algorithms, supplier ADC temperature handling, profile readiness/ownership, SDAM byte encoding and compound transactions. Current IIO processed-only/raw/30k differences and PMIC revision adaptation remain real dependencies. SDAM PON offset 0xbc must fit the actual exposed provider bounds. Shared profiles do not authorize charging.

Later private power-supply work requires typed per-device operations, explicit standard read mappings, lifetime-safe peer association, charger-master vote callbacks and separately justified userspace ABI. No private enum ordinal may be passed to current power_supply core. USB/PD/pogo/HVDCP/off-mode/display-dependent thermal policy globals remain isolated later work; no Android USB PHY/display stack was imported to satisfy compilation.

Production QG SOC/charge-counter depends on userspace-fed data; a functional matching production algorithm consumer remains unknown. Common compilation and profile representation do not establish battery percentage support.

Runtime cancellation/rearming/wake source safety, native debugfs diagnostics, consumer callback lock ordering, NVMEM ownership/size and hardware writes require later validation. No such validation was attempted on the tablet in this phase.
''')
write('NEXT_ACTION.md','''
# Next action

**Begin a separate compile-only SMB5/charger-master port against the completed common library, preserving inhibited hardware/DT binding.**

Stop this Phase A here. No charger/gauge driver binding, DT consumer deployment, insmod, reboot, current/voltage/SPMI/SDAM write, profile forcing, initramfs update or display/GPU change is authorized or performed by this output.
''')
print('Wrote 14 required reports.')

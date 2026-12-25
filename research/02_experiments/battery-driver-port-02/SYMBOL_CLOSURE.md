# Compiler-verified Phase-A closure

Final clean compile/modpost/link/BTF result: PASS. Module ELF architecture AArch64; vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; depends field empty. **51 ordinary ELF undefined imports all resolve in the accepted vmlinux exports; zero unmatched/unresolved imports and zero donor-private Qualcomm imports.** An ELF module retains standard imports for the loader; this is not a claim that nm reports no U entries.

Actual objects: voter.o, battery-data.o, sdam.o, pm.o plus generated module glue. 25 namespaced GPL exports, 534 compiler-opened distinct headers. Generated dependency .cmd files, raw/compiler-header-closure.json and compiler-symbol-closure.json contain the actual compiler/linker closure; prior lexical design inventory is not used as proof of resolution.

Accepted symbol table SHA256 `d689498361153cb241ef03e56f858ab759a3c5a3f891721b02959f9ef84b8821`. Native alarm, wake, NVMEM and debugfs provider sources/headers were compared to the accepted build source and match byte-for-byte (raw/provider-source-equivalence.json). All final imports have vmlinux providers. No implicit declaration, width/signedness/enum/callback warning appeared in W=1. No smblib/qg/qpnp/get_revid_data/Android/USB-board/private power_supply symbol is imported.

| Actual ELF import | Provider | Export |
| --- | --- | --- |
| __dynamic_pr_debug | vmlinux | EXPORT_SYMBOL |
| __kmalloc_cache_noprof | vmlinux | EXPORT_SYMBOL |
| __kmalloc_noprof | vmlinux | EXPORT_SYMBOL |
| __pm_relax | vmlinux | EXPORT_SYMBOL_GPL |
| __pm_stay_awake | vmlinux | EXPORT_SYMBOL_GPL |
| __stack_chk_fail | vmlinux | EXPORT_SYMBOL |
| _raw_spin_lock_irqsave | vmlinux | EXPORT_SYMBOL |
| _raw_spin_unlock_irqrestore | vmlinux | EXPORT_SYMBOL |
| alarm_cancel | vmlinux | EXPORT_SYMBOL_GPL |
| alarm_init | vmlinux | EXPORT_SYMBOL_GPL |
| alarm_start_relative | vmlinux | EXPORT_SYMBOL_GPL |
| alarmtimer_get_rtcdev | vmlinux | EXPORT_SYMBOL_GPL |
| cancel_work_sync | vmlinux | EXPORT_SYMBOL_GPL |
| debugfs_create_dir | vmlinux | EXPORT_SYMBOL_GPL |
| debugfs_create_file_full | vmlinux | EXPORT_SYMBOL_GPL |
| debugfs_create_u32 | vmlinux | EXPORT_SYMBOL_GPL |
| debugfs_remove | vmlinux | EXPORT_SYMBOL_GPL |
| dump_stack | vmlinux | EXPORT_SYMBOL |
| generic_file_llseek | vmlinux | EXPORT_SYMBOL |
| kfree | vmlinux | EXPORT_SYMBOL |
| kmalloc_caches | vmlinux | EXPORT_SYMBOL |
| kstrdup | vmlinux | EXPORT_SYMBOL |
| mutex_init_generic | vmlinux | EXPORT_SYMBOL |
| mutex_lock | vmlinux | EXPORT_SYMBOL |
| mutex_unlock | vmlinux | EXPORT_SYMBOL |
| nvmem_dev_size | vmlinux | EXPORT_SYMBOL_GPL |
| nvmem_device_read | vmlinux | EXPORT_SYMBOL_GPL |
| nvmem_device_write | vmlinux | EXPORT_SYMBOL_GPL |
| of_find_property | vmlinux | EXPORT_SYMBOL |
| of_get_child_by_name | vmlinux | EXPORT_SYMBOL |
| of_get_next_child | vmlinux | EXPORT_SYMBOL |
| of_node_get | vmlinux | EXPORT_SYMBOL |
| of_node_put | vmlinux | EXPORT_SYMBOL |
| of_property_count_elems_of_size | vmlinux | EXPORT_SYMBOL_GPL |
| of_property_read_string | vmlinux | EXPORT_SYMBOL_GPL |
| of_property_read_u32_index | vmlinux | EXPORT_SYMBOL_GPL |
| of_property_read_variable_u32_array | vmlinux | EXPORT_SYMBOL_GPL |
| queue_work_on | vmlinux | EXPORT_SYMBOL |
| seq_lseek | vmlinux | EXPORT_SYMBOL |
| seq_printf | vmlinux | EXPORT_SYMBOL |
| seq_read | vmlinux | EXPORT_SYMBOL |
| simple_attr_open | vmlinux | EXPORT_SYMBOL_GPL |
| simple_attr_read | vmlinux | EXPORT_SYMBOL_GPL |
| simple_attr_release | vmlinux | EXPORT_SYMBOL_GPL |
| simple_attr_write | vmlinux | EXPORT_SYMBOL_GPL |
| single_open | vmlinux | EXPORT_SYMBOL |
| single_release | vmlinux | EXPORT_SYMBOL |
| strcmp | vmlinux | EXPORT_SYMBOL |
| system_percpu_wq | vmlinux | EXPORT_SYMBOL |
| wakeup_source_register | vmlinux | EXPORT_SYMBOL_GPL |
| wakeup_source_unregister | vmlinux | EXPORT_SYMBOL_GPL |


Namespaced exports:

| QCOM_BATTERY_COMMON export |
| --- |
| qcom_is_client_vote_enabled_locked |
| qcom_is_client_vote_enabled |
| qcom_get_client_vote_locked |
| qcom_get_client_vote |
| qcom_get_effective_result_locked |
| qcom_get_effective_result |
| qcom_get_effective_client_locked |
| qcom_get_effective_client |
| qcom_lock_votable |
| qcom_unlock_votable |
| qcom_create_votable |
| qcom_destroy_votable |
| qcom_find_votable |
| qcom_rerun_election |
| qcom_vote |
| qcom_battery_id_delta |
| qcom_battery_best_profile |
| qcom_battery_profile_free |
| qcom_battery_profile_parse |
| qcom_battery_sdam_init |
| qcom_battery_sdam_read |
| qcom_battery_sdam_write |
| qcom_battery_alarm_work_init |
| qcom_battery_alarm_work_start |
| qcom_battery_alarm_work_destroy |


This is closure against the preserved accepted build exports and the accepted source snapshot. It is not a claim about all runtime tablet symbols or an authorization to load the module. No MODULE_DEVICE_TABLE, hardware alias, driver registration, probe, DT match table or power_supply descriptor is present. No module-load code touches NVMEM, alarms or charging hardware.

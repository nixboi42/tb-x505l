# Symbol closure

**SMB5/master final imports/exports and unresolved count: NOT MEASURED.** The full donor build did not reach link/modpost. No SMB5 .ko exists. Zero unresolved private symbols is not claimed, and no fake provider was introduced to obtain it. Required unadapted edges include qcom_batt_init/deinit, voter/profile interfaces, ADC/revid providers, board USB-ID/support/off-mode and missing private supply/type semantics.

The reproduced Phase-A common module alone has 51 native imports, 25 GPL exports in QCOM_BATTERY_COMMON, 0 unresolved imports against the accepted kernel Module.symvers. Its full symbol evidence is raw/baseline-symbol-closure.json, baseline-imports.txt and baseline-Module.symvers. This closure is not an SMB5 closure.

| Reproduced common import | Accepted provider |
| --- | --- |
| `__dynamic_pr_debug` | `vmlinux` |
| `__kmalloc_cache_noprof` | `vmlinux` |
| `__kmalloc_noprof` | `vmlinux` |
| `__pm_relax` | `vmlinux` |
| `__pm_stay_awake` | `vmlinux` |
| `__stack_chk_fail` | `vmlinux` |
| `_raw_spin_lock_irqsave` | `vmlinux` |
| `_raw_spin_unlock_irqrestore` | `vmlinux` |
| `alarm_cancel` | `vmlinux` |
| `alarm_init` | `vmlinux` |
| `alarm_start_relative` | `vmlinux` |
| `alarmtimer_get_rtcdev` | `vmlinux` |
| `cancel_work_sync` | `vmlinux` |
| `debugfs_create_dir` | `vmlinux` |
| `debugfs_create_file_full` | `vmlinux` |
| `debugfs_create_u32` | `vmlinux` |
| `debugfs_remove` | `vmlinux` |
| `dump_stack` | `vmlinux` |
| `generic_file_llseek` | `vmlinux` |
| `kfree` | `vmlinux` |
| `kmalloc_caches` | `vmlinux` |
| `kstrdup` | `vmlinux` |
| `mutex_init_generic` | `vmlinux` |
| `mutex_lock` | `vmlinux` |
| `mutex_unlock` | `vmlinux` |
| `nvmem_dev_size` | `vmlinux` |
| `nvmem_device_read` | `vmlinux` |
| `nvmem_device_write` | `vmlinux` |
| `of_find_property` | `vmlinux` |
| `of_get_child_by_name` | `vmlinux` |
| `of_get_next_child` | `vmlinux` |
| `of_node_get` | `vmlinux` |
| `of_node_put` | `vmlinux` |
| `of_property_count_elems_of_size` | `vmlinux` |
| `of_property_read_string` | `vmlinux` |
| `of_property_read_u32_index` | `vmlinux` |
| `of_property_read_variable_u32_array` | `vmlinux` |
| `queue_work_on` | `vmlinux` |
| `seq_lseek` | `vmlinux` |
| `seq_printf` | `vmlinux` |
| `seq_read` | `vmlinux` |
| `simple_attr_open` | `vmlinux` |
| `simple_attr_read` | `vmlinux` |
| `simple_attr_release` | `vmlinux` |
| `simple_attr_write` | `vmlinux` |
| `single_open` | `vmlinux` |
| `single_release` | `vmlinux` |
| `strcmp` | `vmlinux` |
| `system_percpu_wq` | `vmlinux` |
| `wakeup_source_register` | `vmlinux` |
| `wakeup_source_unregister` | `vmlinux` |

Common GPL exports (namespaced):

- `qcom_is_client_vote_enabled_locked`
- `qcom_is_client_vote_enabled`
- `qcom_get_client_vote_locked`
- `qcom_get_client_vote`
- `qcom_get_effective_result_locked`
- `qcom_get_effective_result`
- `qcom_get_effective_client_locked`
- `qcom_get_effective_client`
- `qcom_lock_votable`
- `qcom_unlock_votable`
- `qcom_create_votable`
- `qcom_destroy_votable`
- `qcom_find_votable`
- `qcom_rerun_election`
- `qcom_vote`
- `qcom_battery_id_delta`
- `qcom_battery_best_profile`
- `qcom_battery_profile_free`
- `qcom_battery_profile_parse`
- `qcom_battery_sdam_init`
- `qcom_battery_sdam_read`
- `qcom_battery_sdam_write`
- `qcom_battery_alarm_work_init`
- `qcom_battery_alarm_work_start`
- `qcom_battery_alarm_work_destroy`

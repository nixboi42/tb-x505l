import pathlib, re
R=pathlib.Path(__file__).resolve().parents[1]
S=R.parent/'battery-driver-port-01/source/stock'
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
D=W/'drivers/power/supply/qcom-battery-common';D.mkdir(parents=True,exist_ok=True)
text=(S/'drivers/power/supply/qcom/pmic-voter.c').read_text()
header=(S/'include/linux/pmic-voter.h').read_text()
names=['is_client_vote_enabled_locked','is_client_vote_enabled','get_client_vote_locked','get_client_vote','get_effective_result_locked','get_effective_result','get_effective_client_locked','get_effective_client','lock_votable','unlock_votable','create_votable','destroy_votable','find_votable','rerun_election','vote']
for name in names:
    text=re.sub(r'\b'+name+r'\b','qcom_'+name,text)
    header=re.sub(r'\b'+name+r'\b','qcom_'+name,header)
for name in ['VOTE_MIN','VOTE_MAX','VOTE_SET_ANY','NUM_VOTABLE_TYPES']:
    text=re.sub(r'\b'+name+r'\b','QCOM_'+name,text)
    header=re.sub(r'\b'+name+r'\b','QCOM_'+name,header)
text=text.replace('<linux/pmic-voter.h>','<linux/qcom-battery-voter.h>')
text=text.replace('#include <linux/spinlock.h>','#include <linux/module.h>\n#include <linux/seq_file.h>')
text=text.replace('static DEFINE_SPINLOCK(votable_list_slock);','static DEFINE_MUTEX(votable_list_lock);')
text=text.replace('\tunsigned long flags;\n','')
text=text.replace('spin_lock_irqsave(&votable_list_slock, flags);','mutex_lock(&votable_list_lock);').replace('spin_unlock_irqrestore(&votable_list_slock, flags);','mutex_unlock(&votable_list_lock);')
# Retain the functional force/debug interface; make it optional using native
# debugfs return types (create_u32 now returns void). No election logic removed.
a=text.index('static int force_active_get')
b=text.index('struct votable *qcom_create_votable',a)
text=text[:a]+'#if IS_ENABLED(CONFIG_DEBUG_FS)\n'+text[a:b]+'#endif\n\n'+text[b:]
a=text.index('\tvotable = qcom_find_votable(name);',text.index('struct votable *qcom_create_votable'))
b=text.index('\tvotable = kzalloc',a)
text=text[:a]+'''\tif (!name || votable_type < 0 || votable_type >= QCOM_NUM_VOTABLE_TYPES)
\t\treturn ERR_PTR(-EINVAL);

'''+text[b:]
a=text.index('\tmutex_lock(&votable_list_lock);',text.index('struct votable *qcom_create_votable'))
b=text.index('\n\treturn votable;',a)
text=text[:a]+'''\t/* Serialize duplicate-name publication, including allocation failure. */
\tmutex_lock(&votable_list_lock);
\t{
\t\tstruct votable *entry;

\t\tlist_for_each_entry(entry, &votable_list, list) {
\t\t\tif (!strcmp(entry->name, name)) {
\t\t\t\tmutex_unlock(&votable_list_lock);
\t\t\t\tkfree(votable->name);
\t\t\t\tkfree(votable);
\t\t\t\treturn ERR_PTR(-EEXIST);
\t\t\t}
\t\t}
\t}
#if IS_ENABLED(CONFIG_DEBUG_FS)
\tif (!debug_root)
\t\tdebug_root = debugfs_create_dir("qcom-battery-votable", NULL);
\tif (!IS_ERR_OR_NULL(debug_root)) {
\t\tvotable->root = debugfs_create_dir(name, debug_root);
\t\tif (!IS_ERR_OR_NULL(votable->root)) {
\t\t\tvotable->status_ent = debugfs_create_file("status", 0444,
\t\t\t\tvotable->root, votable, &votable_status_ops);
\t\t\tdebugfs_create_u32("force_val", 0644, votable->root,
\t\t\t\t&votable->force_val);
\t\t\tvotable->force_active_ent = debugfs_create_file("force_active",
\t\t\t\t0444, votable->root, votable, &votable_force_ops);
\t\t}
\t}
#endif
\tlist_add(&votable->list, &votable_list);
\tmutex_unlock(&votable_list_lock);
'''+text[b:]
# Only the impossible corrupt-type path changes: never leak vote_lock.
text=text.replace('\tdefault:\n\t\treturn -EINVAL;\n\t}', '\tdefault:\n\t\trc = -EINVAL;\n\t\tgoto out;\n\t}')
text=text.replace('"%lld\\n"','"%llu\\n"')
text=text.replace('static struct dentry *debug_root;', '#if IS_ENABLED(CONFIG_DEBUG_FS)\nstatic struct dentry *debug_root;\n#endif')
# Reject null client string before strcmp; successful calls retain donor behavior.
text=text.replace('\tint i;\n\n\tfor (i = 0; i < votable->num_clients; i++) {','\tint i;\n\n\tif (!client_str)\n\t\treturn -EINVAL;\n\n\tfor (i = 0; i < votable->num_clients; i++) {',1)
text+='\n'+''.join('EXPORT_SYMBOL_NS_GPL(qcom_'+n+', "QCOM_BATTERY_COMMON");\n' for n in names)
text+='''
static void __exit qcom_voter_exit(void)
{
#if IS_ENABLED(CONFIG_DEBUG_FS)
\tdebugfs_remove_recursive(debug_root);
#endif
}
module_exit(qcom_voter_exit);
MODULE_DESCRIPTION("Qualcomm charger/gauge common support; no hardware driver");
MODULE_LICENSE("GPL v2");
'''
header=header.replace('__PMIC_VOTER_H','_QCOM_BATTERY_VOTER_H').replace('enum votable_type','enum qcom_votable_type')
header=header.replace('struct votable;','''/* Sleepable API. Callbacks execute with vote_lock held; use _locked queries
 * there. Owners must quiesce every client/debug user before destroy. Registry
 * lookup borrows the owner's reference and does not extend object lifetime.
 */
struct votable;''')
(D/'voter.c').write_text(text)
(W/'include/linux/qcom-battery-voter.h').write_text(header)

from pathlib import Path
import hashlib, json, re, shutil, tarfile
out = Path('outputs/gpu-bringup-01'); raw=out/'raw'; refs=raw/'history'; refs.mkdir(parents=True,exist_ok=True)
old=Path(r'C:\Users\user\Documents\Codex\2026-09-27\files-pasted-by-the-user-we')
history=old/'outputs/display-freeze-01/cleanup-regression-09'
for name in ['RESULT.md','NEW_WORKING_SUBTRACTION_BASELINE.json']:
    shutil.copyfile(history/name,refs/name)
shutil.copyfile(old/'outputs/scanout-investigation-01/GPU_DEVFREQ_ANALYSIS.md',refs/'HISTORICAL_GPU_DEVFREQ_ANALYSIS.md')
src=old/'outputs/scanout-investigation-01/source-snapshot/drivers/gpu/drm/msm/adreno'
for name in ['adreno_device.c','a5xx_gpu.c']:
    shutil.copyfile(src/name,refs/name)
local_hashes={str(history/'package/payload/modules/msm.ko'):hashlib.sha256((history/'package/payload/modules/msm.ko').read_bytes()).hexdigest(),str(history/'cleanup-counter-09.tar.gz'):hashlib.sha256((history/'cleanup-counter-09.tar.gz').read_bytes()).hexdigest()}
(refs/'LOCAL_BASELINE_HASHES.json').write_text(json.dumps(local_hashes,indent=2)+'\n')
dt=old/'outputs/clock-topology-investigation-02/stock-firmware/dt'
stock=[]
for p in sorted(dt.glob('*.dts')):
    text=p.read_text(errors='replace')
    ids=re.findall(r'qcom,chipid\s*=\s*<([^>]+)>',text)
    stock.append({'file':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'qcom_chipid':ids})
(refs/'STOCK_GPU_CHIPIDS.json').write_text(json.dumps(stock,indent=2)+'\n')
base=(raw/'01-live-inventory.txt').read_text(encoding='utf-8',errors='replace')
test=(raw/'03-render-test.txt').read_text(encoding='utf-8',errors='replace')
before=base.split('=== BASELINE_DMESG_FULL ===')[1].split('=== DRM_SYSFS ===')[0].strip()
after=test.split('=== FINAL_DMESG ===')[1].strip()
delta={'baseline_dmesg_lines':len(before.splitlines()),'final_dmesg_lines':len(after.splitlines()),'identical':before==after,'new_lines': [x for x in after.splitlines() if x not in set(before.splitlines())]}
monitor='\n'.join(x for x in test.split('RENDER_RC=')[0].splitlines() if re.match(r'^\[\s*\d+\.\d+\]',x))
delta['concurrent_monitor_matches_final_dmesg']=monitor==after
delta['render_start_uptime_seconds']=1075.88
delta['new_since_initial_baseline_count']=len(delta['new_lines'])
delta['new_since_initial_baseline_all_goodix_pre_render']=all('Goodix-TS' in x and float(re.match(r'^\[\s*(\d+\.\d+)\]',x).group(1))<1075.88 for x in delta['new_lines'])
(raw/'DMESG_COMPARISON.json').write_text(json.dumps(delta,indent=2)+'\n')
for dest,content in [('00-baseline-dmesg.txt',before),('04-final-dmesg.txt',after)]: (raw/dest).write_text(content+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in delta.items() if k!='new_lines'}))
common='Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).\n'
docs={
'00-SUMMARY.md':'''# GPU_ALREADY_WORKING

First pass stopped after proving existing hardware GLES and accelerated native MSM composition. No reboot, rebuild, kernel/DT/display edit, firmware copy, tablet package installation, performance tuning, or compositor restart occurred.

- Boot: <UUID>; initial uptime 938.05 s, post-render 1076.23 s.
- Deployed MSM SHA256 verified: cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74.
- Package verified: 81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1.
- Native KMS /dev/dri/card1 and rendering /dev/dri/renderD128 belong to one MSM DRM device. No current card0/simpledrm.
- Configured/runtime GPU: Adreno 505, A5xx; chip ID 0x05000500; revision 505, patch 0; reported GMEM 139264 bytes (136 KiB). Physical silicon identity is not independently measured: the chip ID comes from DT. Extracted stock DT collection contains 504 and 505 variants; selection remains unresolved.
- Probe and firmware PASS; qcom/a530_pm4.fw and qcom/a530_pfp.fw loaded; supported SECVID_TRUST fallback used for disabled Zap shader.
- IOMMU attachment/group 1 and working GPU mappings supported by completed GPU readback; no logged translation faults. Exact context-bank/SID mapping not fully resolved.
- Ring 0 last/retired fence 4767/4767 before test; 16 triangle draws completed with glFinish/readback and GL_NO_ERROR.
- Devfreq registered, simple_ondemand, 19.2–450 MHz, 569 transitions at inventory; startup statistics warnings remain secondary.
- EGL vendor Mesa Project; GL vendor freedreno; renderer FD505; GLES 3.1 Mesa 26.2.3. Hardware, no llvmpipe/softpipe. FD505 is Mesa's literal renderer string, so Freedreno is established by vendor/driver and execution rather than requiring the renderer string to spell Adreno.
- Off-screen GBM render-node test PASS: red triangle center [255,0,0,255], blue background corner [0,0,255,255], 16 frames, GL error 0.
- Existing Phoc/Phosh native KMS equivalent PASS: Phoc logs MSM card1, Freedreno GLES, and 800x1280 at 59.999 Hz; active native framebuffer remains allocated by phoc. Standalone kmscube not installed/run, no fullscreen takeover.
- Display and brightness/backlight: user confirmed normal after test; brightness 735 and bl_power 0 unchanged across test. No new dmesg messages during observation; SSH remained reachable.
- Concrete blocker: NONE. Recommendation: keep current baseline; optionally plan a separately scoped longer stability test. Do not change GPU/display code for this pass.

Artifacts were read from the earlier Codex project because the new tablet workspace was empty. Historical records are preserved under raw/history with provenance. Read errors/missing tools are retained in raw logs; see REMAINING_ISSUES.md.
''',
'CURRENT_GPU_STATE.md':'''# Current GPU state

Same successful display boot <UUID>, kernel 7.1.3-msm89x7 AArch64. Phase 0 capture precedes render testing. lsmod, uptime, full dmesg, udev, DRM sysfs/debugfs, deployed module/package hashes and modinfo are preserved.

card1 (226:1) is native MSM KMS; DSI-1 advertises 800x1280. renderD128 (226:128) is the real render node of this same DRM instance, with component GPU 1c00000.gpu bound to adreno. Both by-path links use platform-1a01000.display-controller. A display-parent path for the render node is expected for the unified instance and does not imply a software/proxy GPU.

GPU probe, firmware load, ring completion and hardware GLES are verified. Phoc owns card1 and renderD128 file descriptors and logs GLES acceleration. Initial inventory caught ordinary screen-off (bl_power 4); before/after GPU testing the native CRTC was active and bl_power 0. User subsequently confirmed display/brightness/backlight normal.

The on-disk deployed payload and package hashes match the known-good identities, and same-boot insertion record has rc 0. Hashing that payload is not a byte-for-byte hash of loaded relocated kernel memory; no module replacement was attempted.
''',
'GPU_ID.md':'''# GPU identity

Live compatible: qcom,adreno-505.0, qcom,adreno. MSM render-node GET_PARAM returns GPU_ID=505, CHIP_ID=0x05000500, GMEM_SIZE=0x22000=139264 bytes. Debugfs independently reports revision 505 (05000500). Mesa exposes FD505, vendor freedreno. Operational identity is Adreno 505 / A5xx, patch revision 0.

Driver: platform adreno at 1c00000.gpu, integrated into msm DRM; A5xx implementation drivers/gpu/drm/msm/adreno/a5xx_gpu.c. Historical source is preserved in raw/history; it is related project source, not a newly verified full source tree for this module. Its find_chipid parses DT compatible then matches chip-ID tables, so ioctl/debugfs chip ID is DT-derived and not independent silicon-register evidence. The individual A5xx catalog match entry was not available in that snapshot.

Stock firmware contains multiple DT variants: qcom,chipid values include 0x05000400 (504), 0x05000500 (505), and 0x03000620. raw/history/STOCK_GPU_CHIPIDS.json records paths and hashes. The selected Lenovo stock board variant is not established here; do not claim physical silicon conclusively changed from 504 to 505. No DT change is justified by this naming discrepancy while rendering works.

Expected active firmware is established by current kernel load messages: qcom/a530_pm4.fw and qcom/a530_pfp.fw. Those filenames do not identify an Adreno 530.
''',
'FIRMWARE.md':'''# Firmware

| Kernel request / installed path | SHA256 | Current load | Stock filename/path |
|---|---|---|---|
| qcom/a530_pm4.fw / /lib/firmware/qcom/a530_pm4.fw | 6419f35956ec7307af83723fedfba752520bacd8389eda0d0120e185e4cb1d3f | PASS at boot time 171.508465 | UNKNOWN; no PM4 blob found in inspected extracted filesystem |
| qcom/a530_pfp.fw / /lib/firmware/qcom/a530_pfp.fw | 7ab3cd917e1f875f6a8387f8bc5efcf11ce9c88542ef2fc3cbda7d4b7b163286 | PASS at boot time 171.509547 | UNKNOWN; no PFP blob found in inspected extracted filesystem |

Zap shader is not enabled; kernel explicitly uses SECVID_TRUST_CNTL instead. Related A5xx source shows the -ENODEV fallback, and hardware rendering succeeds. No missing Zap firmware blocker is established; no Zap filename was requested in logs. Do not stage speculative blobs.

a530v3_gpmu.fw2 exists but no current request or need is established. Venus video firmware failure and sensor fallback messages concern other devices and do not block this GPU test. No firmware changes were made.
''',
'IOMMU.md':'''# IOMMU

GPU 1c00000.gpu is in iommu group 1, native display in group 2, Venus in group 0. Kernel default domain is Translated with strict DMA TLB invalidation. Live GPU iommus tuple is <0x5a 0x0>; the exact provider/context-bank/SID interpretation was not resolved in this capture. Do not equate the specifier directly to a hardware SID. The inspected 1e20000 provider has phandle 0x44 and therefore is not by itself resolution of GPU phandle 0x5a.

GPU ring debugfs shows mapped IOVAs and retired submissions; the render-node triangle with synchronized readback completed. This establishes working GPU access to mapped buffers for the test, with no logged IOMMU translation fault. Per-context mapping tables and hardware SID counters were not captured. No IOMMU protection was disabled.
''',
'POWER_CLOCKS.md':'''# GPU power and clocks

GPU DT clocks: core, iface, mem_iface, alt_mem_iface, rbbmtimer, alwayson; power-domains <0x14 0x3>. GPU runtime PM uses auto with autosuspend 66 ms. At initial idle inventory it was suspended, with 89929 ms active and 677589 ms suspended. OXILI CX/GX domains were off at that idle snapshot. Clock summaries and regulator/domain summaries are preserved raw; an idle snapshot is not a loaded-frequency measurement.

| Message | Classification | Evidence/implication |
|---|---|---|
| GPU vdd/vddcx missing, dummy regulators | RELEVANT | Supply modeling remains worth documenting; not a rendering blocker, since hardware test and compositor work. No rail-voltage measurement. |
| Zap disabled, SECVID_TRUST fallback | BENIGN for first pass | Supported fallback used and rendering passed; no firmware failure established. |
| devfreq transition information warning | RELEVANT, secondary | Statistics warning described in DEVFREQ.md; did not block render completion. |
| Clock sync_state pending GPU before module insertion | BENIGN in observed bring-up | Pre-bind notice; GPU subsequently bound/rendered. |
| Venus firmware/reserved-memory failure | BENIGN with respect to GPU | Separate video block, no Adreno failure. |
| Startup duplicate debugfs names | UNKNOWN | Existing diagnostic naming issue; no measured GPU fault. |

No clock, regulator, power-domain, OPP, voltage or performance setting was changed. Long-term power correctness is outside this first-pass result.
''',
'DEVFREQ.md':'''# Devfreq

Registered device 1c00000.gpu; governor simple_ondemand. Available frequencies: 19200000, 216000000, 300000000, 375000000, 400000000, 450000000 Hz. Initial current/min frequency 19.2 MHz, max 450 MHz; 569 recorded transitions across the table.

Four startup warnings at 171.561694, 174.128188, 174.358096, 174.916360: Couldn't update frequency transition information. Historical source analysis traces this to transition-statistics frequency-table lookup after the target callback. It is not proof of failed GPU power programming; actual offending rounded frequency remains unresolved. Hardware rendering succeeds and no new kernel log message appeared in the captured test window.

Classification RELEVANT / NONBLOCKING. Do not overclock or tune governor/OPPs before a separately scoped longer correctness/stability test. Historical interpretation and caveats preserved in raw/history/HISTORICAL_GPU_DEVFREQ_ANALYSIS.md.
''',
'GPU_DT_AUDIT.md':'''# GPU DT audit

NOT REQUIRED in this first pass: kernel GPU operation and hardware GLES work. Per requested phase 7 condition, no full current-versus-stock GPU DT audit or display DT re-audit was performed.

Identity-only observation: current compatible qcom,adreno-505.0 corresponds to configured chip ID 0x05000500. Stock collection includes both 504 and 505 variants; selected stock board mapping UNKNOWN. Audit classification UNKNOWN until that board match is established. This is not a concrete rendering blocker and does not justify a DT edit.

Live GPU properties and OPP bytes are preserved. reg=1c00000+40000, interrupt SPI 33 level-high; clock names and iommus tuple documented in other reports. No claim of MATCH across stock/current clocks, regulators, SID, firmware, memory regions or interconnects is made.
''',
'USERSPACE_MESA.md':'''# Mesa userspace

Installed Mesa EGL/GLES/GBM, Gallium DRI and libdrm Freedreno libraries. Current hardware context reports EGL 1.5, vendor Mesa Project; GLES 3.1 Mesa 26.2.3; GL vendor freedreno; renderer FD505. Phoc independently logs EGL driver msm and the same GL vendor/renderer.

Selected render node was explicitly /dev/dri/renderD128 opened O_RDWR; GBM device and EGL GBM platform initialized with a surfaceless context. No driver override or forced software rendering was applied. Mesa's renderer string is literally FD505 rather than spelling Freedreno/Adreno; GL_VENDOR=freedreno, EGL driver msm and verified drawing establish the hardware path. Neither llvmpipe nor softpipe was selected.

eglinfo/glxinfo/kmscube/glmark2-es2-drm/weston-simple-egl/drm_info/modetest were absent. Existing Python3 ctypes plus installed libraries supplied the bounded test; no tablet packages were installed. A project-local SSH library was installed on the Windows PC solely for transport.
''',
'RENDER_TEST.md':'''# First hardware render test: PASS

2026-10-05 21:53:04–21:53:05 Europe/Istanbul, same boot. Bounded 30-second off-screen test completed in the first attempt; exit 0. No primary DRM node opened by the test, no DRM master acquisition, no scanout takeover.

Opened renderD128, queried MSM GPU/chip/GMEM params, created GBM/EGL surfaceless GLES context, compiled vertex/fragment shaders, allocated a 32x32 RGBA framebuffer, drew 16 red triangles over a blue background, waited with glFinish and read pixels. Center [255,0,0,255], corner [0,0,255,255]; glGetError=0. Vendor freedreno, renderer FD505. This tests actual shader execution and GPU completion, not just a renderer label.

Concurrent dmesg monitoring and final full dmesg captured. Baseline/final kernel logs compare identically; no new GPU fault, ring timeout, IOMMU fault or KMS kernel error was logged. Existing Phoc framebuffer remained on active native KMS. SSH available throughout. Brightness 735 and bl_power 0 unchanged. User: Display and brightness/backlight work normally.

Test implementation and wrapper are archived under scripts/. FPS not measured: this is a correctness probe, not a benchmark or long-duration stability validation.
''',
'KMS_TEST.md':'''# Native MSM KMS

Existing accelerated Phoc/Phosh serves as the native-KMS equivalent evidence. Phoc startup uses MSM card1, finds DSI-1, creates Freedreno GLES renderer and modesets 800x1280 at 59.999 Hz. Post-render debugfs state retains enabled/active CRTC, DSI-1 routing, and 800x1280 XR24 framebuffer allocated by phoc. GPU test never changed KMS device selection or took display ownership.

Standalone kmscube is absent and was not installed/run. No full-screen test was started; first-pass GPU_ALREADY_WORKING stop condition was met by off-screen submission plus already-running accelerated native compositor. Do not describe this as a kmscube run.

Two Phoc startup atomic commit Resource busy messages at 21:38:31 and 21:38:48 predate the GPU test. Later native modesets and normal user-visible output succeed. No new atomic failure is logged during the GPU workload; existing startup messages are not evidence of a workload-induced display regression.
''',
'COMPOSITOR_TEST.md':'''# Compositor acceleration: verified existing session

Phoc PID 5593 / Phosh active. Startup log: one GPU, DRM backend /dev/dri/card1 (msm), EGL driver msm, GL vendor freedreno, GL renderer FD505, GLES 3.1 Mesa 26.2.3. Open FDs include card1 and renderD128. This is native MSM scanout plus Adreno/Freedreno rendering in the current session.

Environment capture shows WLR_BACKENDS=drm,libinput. No WLR_DRM_DEVICES, WLR_RENDER_DRM_DEVICE or WLR_RENDERER override was found in the running compositor environment or inspected config paths. No software override or simpledrm proxy is needed by this session.

No compositor restart/reconfiguration performed. Native active scanout preserved after the off-screen test; user confirmed display and brightness/backlight normal. Existing startup atomic Resource busy and surface-layer warnings remain in raw logs; neither establishes a current GPU blocker.
''',
'REMAINING_ISSUES.md':'''# Remaining issues and stop decision

First-pass classification GPU_ALREADY_WORKING; no concrete blocker identified. Stop further modification/testing, preserve known-good baseline. No patch proposed.

Nonblocking limits:

- Physical silicon identity is not independently measured. Operational identity is configured 505/0x05000500/FD505; stock collection includes both 504 and 505, and selected board variant remains unresolved. Do not alter working DT based on marketing name alone.
- Exact IOMMU provider/context bank/SID for phandle 0x5a was not fully resolved; translated mapped GPU workload passed without logged faults.
- Historical full A5xx catalog entry and full exact module source were not recovered; related source snapshots retained. Runtime required firmware and GMEM are directly established.
- Stock source filename/path/hash for PM4/PFP remains unknown; installed blob hashes/load success verified. No copying needed.
- Four startup devfreq statistics warnings; dummy GPU regulators; no long-duration load/power validation. Devfreq perfection is secondary.
- Standalone kmscube not run. Already-running native Phoc/Phosh hardware GLES and active KMS provide equivalent integration evidence, with user confirmation. This is a short correctness pass, not exhaustive stress validation.
- Raw collection retains nonfatal missing modinfo/sysfs parameters, absent development headers, unsupported actual_brightness read, and unavailable tools. No hidden claim that every optional query succeeded.
- Display cleanup/layout mystery remains deferred. No DSI/panel/PHY investigation or edit performed.

Recommended next action: retain this exact working package/module. If desired later, define a bounded extended compositor/GPU stability test without changing the baseline; identity provenance and devfreq statistics can be separate investigations.
'''
}
for name,text in docs.items(): (out/name).write_text(text+'\n'+common,encoding='utf-8')
render_report=out/'RENDER_TEST.md'
render_report.write_text(render_report.read_text(encoding='utf-8').replace('Baseline/final kernel logs compare identically;','Concurrent-monitor/final kernel logs compare identically; initial-baseline to final changes are Goodix touchscreen I/O errors at uptime 1021–1024 s, before the render test at 1075.88 s;'),encoding='utf-8')
remaining=out/'REMAINING_ISSUES.md'
remaining.write_text(remaining.read_text(encoding='utf-8').replace('Nonblocking limits:\n','Nonblocking limits:\n\n- Goodix touchscreen I/O errors appeared between initial inventory and the render test (uptime 1021–1024 s), before the workload began at 1075.88 s. Touch was outside this GPU/display validation scope; no touchscreen fix attempted.\n'),encoding='utf-8')
(raw/'USER_CONFIRMATION.md').write_text('Post-render user confirmation: "Display and brightness/backlight work normally". Received in this chat after the hardware render test.\n')
scripts=out/'scripts'; scripts.mkdir(exist_ok=True)
for name in ['gpu-inventory.sh','gpu-followup.sh','gpu-render.py','gpu-render.sh','gpu-ssh.py']: shutil.copyfile(Path('work')/name,scripts/name)
manifest=[]
for p in sorted(out.rglob('*')):
    if p.is_file() and p.name not in ['EVIDENCE_FILE_SHA256SUMS','GPU_BRINGUP_01_EVIDENCE.tar.gz','EVIDENCE_SHA256.txt']:
        manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(out).as_posix())
(out/'EVIDENCE_FILE_SHA256SUMS').write_text('\n'.join(manifest)+'\n')
bundle=out/'GPU_BRINGUP_01_EVIDENCE.tar.gz'
with tarfile.open(bundle,'w:gz') as archive:
    for p in sorted(out.rglob('*')):
        if p.is_file() and p.name not in [bundle.name,'EVIDENCE_SHA256.txt']:
            archive.add(p,arcname='gpu-bringup-01/'+p.relative_to(out).as_posix())
sha=hashlib.sha256(bundle.read_bytes()).hexdigest()
(out/'EVIDENCE_SHA256.txt').write_text(sha+'  '+bundle.name+'\n')
print('EVIDENCE_SHA256='+sha)
print('REPORTS='+str(len(docs)))

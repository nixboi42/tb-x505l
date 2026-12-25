# GPU identity

Live compatible: qcom,adreno-505.0, qcom,adreno. MSM render-node GET_PARAM returns GPU_ID=505, CHIP_ID=0x05000500, GMEM_SIZE=0x22000=139264 bytes. Debugfs independently reports revision 505 (05000500). Mesa exposes FD505, vendor freedreno. Operational identity is Adreno 505 / A5xx, patch revision 0.

Driver: platform adreno at 1c00000.gpu, integrated into msm DRM; A5xx implementation drivers/gpu/drm/msm/adreno/a5xx_gpu.c. Historical source is preserved in raw/history; it is related project source, not a newly verified full source tree for this module. Its find_chipid parses DT compatible then matches chip-ID tables, so ioctl/debugfs chip ID is DT-derived and not independent silicon-register evidence. The individual A5xx catalog match entry was not available in that snapshot.

Stock firmware contains multiple DT variants: qcom,chipid values include 0x05000400 (504), 0x05000500 (505), and 0x03000620. raw/history/STOCK_GPU_CHIPIDS.json records paths and hashes. The selected Lenovo stock board variant is not established here; do not claim physical silicon conclusively changed from 504 to 505. No DT change is justified by this naming discrepancy while rendering works.

Expected active firmware is established by current kernel load messages: qcom/a530_pm4.fw and qcom/a530_pfp.fw. Those filenames do not identify an Adreno 530.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).

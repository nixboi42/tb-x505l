# IOMMU

GPU 1c00000.gpu is in iommu group 1, native display in group 2, Venus in group 0. Kernel default domain is Translated with strict DMA TLB invalidation. Live GPU iommus tuple is <0x5a 0x0>; the exact provider/context-bank/SID interpretation was not resolved in this capture. Do not equate the specifier directly to a hardware SID. The inspected 1e20000 provider has phandle 0x44 and therefore is not by itself resolution of GPU phandle 0x5a.

GPU ring debugfs shows mapped IOVAs and retired submissions; the render-node triangle with synchronized readback completed. This establishes working GPU access to mapped buffers for the test, with no logged IOMMU translation fault. Per-context mapping tables and hardware SID counters were not captured. No IOMMU protection was disabled.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).

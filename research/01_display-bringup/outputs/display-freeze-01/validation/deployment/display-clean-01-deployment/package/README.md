# TB-X505X clean production display package

This package contains only the reviewed production DTB and the three required
out-of-tree display modules. It is reconstructed from the six-patch clean
series on base `57ea9b913b941efb86215f9997e13c8ad7172986`.

- clean commit: `5df0eb7858c4afbffad0c00b0735eb75c42ea22b`
- clean tree: `27ecaa447ad0c63f767b4fe8d53be9663b4a5667`
- kernel release: `7.1.3-msm89x7`
- toolchain: LLVM/Clang 22.1.8, pahole 1.31
- classification: production behavior only; no Probe-04--12 tracing,
  readers, timers, kprobes, buffers, or framebuffer sampling

The package does not contain an Image, boot image, initramfs, module tree, or
deployment helper. Deployment is exact-path and transient for first-clean
hardware validation.

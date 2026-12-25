# Focused generated instruction comparison

Addresses of branch targets removed; function-relative labels retained. Relocation-masked byte results are independently preserved in BINARY_INDEX.json. Relocations are not silently equated.

## msm_dsi_host_init

Working/clean bytes 2668/2668; instruction counts 667/667; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -12,5 +12,5 @@
 mrs	x8, SP_EL0
 mov	x21, x0
-mov	w1, #0x238              // =568
+mov	w1, #0x230              // =560
 ldr	x8, [x8, #0x580]
 mov	w2, #0xdc0              // =3520
@@ -572,5 +572,5 @@
 mov	w1, wzr
 bl	<msm_dsi_host_init+0x8f0>
-str	w0, [x20, #0x230]
+str	w0, [x20, #0x22c]
 cbz	w0, <msm_dsi_host_init+0xa34>
 mov	w4, #0x4                // =4
@@ -658,5 +658,5 @@
 bl	<msm_dsi_host_init+0xa44>
 b	<msm_dsi_host_init+0x9e0>
-ldr	w3, [x20, #0x230]
+ldr	w3, [x20, #0x22c]
 mov	w1, w0
 adrp	x2, <msm_dsi_host_init+0x470>
```

## msm_dsi_host_power_on

Working/clean bytes 3008/3008; instruction counts 753/753; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -17,8 +17,8 @@
 mov	x21, x1
 bl	<msm_dsi_host_power_on+0x44>
-ldrb	w8, [x19, #0x22d]
+ldrb	w8, [x19, #0x229]
 cmp	w8, #0x1
 b.ne	<msm_dsi_host_power_on+0x74>
-adrp	x3, <dsi_sw_reset+0x14>
+adrp	x3, <dsi_sw_reset+0x2c>
 add	x3, x3, #0x0
 mov	x0, xzr
@@ -103,5 +103,5 @@
 mov	w26, wzr
 ldrh	w10, [x23, #0x14]
-adrp	x3, <dsi_sw_reset+0x14>
+adrp	x3, <dsi_sw_reset+0x2c>
 add	x3, x3, #0x0
 mov	x0, xzr
@@ -131,5 +131,5 @@
 cbz	w2, <msm_dsi_host_power_on+0x50c>
 strh	w4, [x22, #0xa]
-adrp	x3, <dsi_sw_reset+0x14>
+adrp	x3, <dsi_sw_reset+0x2c>
 add	x3, x3, #0x0
 ldrh	w5, [x23, #0xe]
@@ -143,7 +143,7 @@
 b.eq	<msm_dsi_host_power_on+0x278>
 ldr	x8, [x19, #0x20]
-adrp	x1, <dsi_sw_reset+0x14>
-add	x1, x1, #0x0
-adrp	x2, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
+add	x1, x1, #0x0
+adrp	x2, <dsi_sw_reset+0x2c>
 add	x2, x2, #0x0
 b	<msm_dsi_host_power_on+0x2d8>
@@ -153,5 +153,5 @@
 cmp	w8, #0x4
 b.hi	<msm_dsi_host_power_on+0x33c>
-adrp	x9, <dsi_sw_reset+0x14>
+adrp	x9, <dsi_sw_reset+0x2c>
 add	x9, x9, #0x0
 ldr	w8, [x9, x8, lsl #2]
@@ -177,7 +177,7 @@
 cbz	w0, <msm_dsi_host_power_on+0x4b4>
 ldr	x8, [x19, #0x20]
-adrp	x1, <dsi_sw_reset+0x14>
-add	x1, x1, #0x0
-adrp	x2, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
+add	x1, x1, #0x0
+adrp	x2, <dsi_sw_reset+0x2c>
 add	x2, x2, #0x0
 add	x0, x8, #0x10
@@ -185,7 +185,7 @@
 b	<msm_dsi_host_power_on+0x714>
 mov	w20, w0
-adrp	x0, <dsi_sw_reset+0x14>
+adrp	x0, <dsi_sw_reset+0x2c>
 add	x0, x0, #0x0
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 mov	w2, w20
@@ -200,7 +200,7 @@
 cbz	w0, <msm_dsi_host_power_on+0x468>
 mov	w2, w0
-adrp	x0, <dsi_sw_reset+0x14>
+adrp	x0, <dsi_sw_reset+0x2c>
 add	x0, x0, #0x0
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 bl	<msm_dsi_host_power_on+0x334>
@@ -225,7 +225,7 @@
 str	w27, [x8]
 b	<msm_dsi_host_power_on+0x714>
-adrp	x8, <dsi_sw_reset+0x14>
+adrp	x8, <dsi_sw_reset+0x2c>
 add	x8, x8, #0x0
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 mov	w2, w0
@@ -256,14 +256,14 @@
 dmb	ish
 b	<msm_dsi_host_power_on+0x3cc>
-adrp	x0, <dsi_sw_reset+0x14>
+adrp	x0, <dsi_sw_reset+0x2c>
 add	x0, x0, #0x0
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 mov	w2, w20
 bl	<msm_dsi_host_power_on+0x418>
 b	<msm_dsi_host_power_on+0x478>
-adrp	x8, <dsi_sw_reset+0x14>
+adrp	x8, <dsi_sw_reset+0x2c>
 add	x8, x8, #0x0
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 mov	w2, w0
@@ -315,12 +315,12 @@
 b	<msm_dsi_host_power_on+0x530>
 ldr	x8, [x19, #0x20]
-adrp	x1, <dsi_sw_reset+0x14>
-add	x1, x1, #0x0
-adrp	x2, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
+add	x1, x1, #0x0
+adrp	x2, <dsi_sw_reset+0x2c>
 add	x2, x2, #0x0
 add	x0, x8, #0x10
 bl	<msm_dsi_host_power_on+0x504>
 b	<msm_dsi_host_power_on+0x714>
-adrp	x0, <dsi_sw_reset+0x14>
+adrp	x0, <dsi_sw_reset+0x2c>
 add	x0, x0, #0x0
 mov	w1, w4
@@ -348,5 +348,5 @@
 sub	w22, w8, w9
 b.lo	<msm_dsi_host_power_on+0x580>
-adrp	x8, <dsi_sw_reset+0x14>
+adrp	x8, <dsi_sw_reset+0x2c>
 ldrb	w9, [x8]
 tbz	w9, #0x0, <msm_dsi_host_power_on+0xb58>
@@ -400,5 +400,5 @@
 sub	w23, w8, w9
 b.lo	<msm_dsi_host_power_on+0x650>
-adrp	x8, <dsi_sw_reset+0x14>
+adrp	x8, <dsi_sw_reset+0x2c>
 ldrb	w9, [x8]
 tbz	w9, #0x0, <msm_dsi_host_power_on+0xb74>
@@ -461,5 +461,5 @@
 cmp	w9, #0x3
 b.hi	<msm_dsi_host_power_on+0x7a0>
-adrp	x10, <dsi_sw_reset+0x14>
+adrp	x10, <dsi_sw_reset+0x2c>
 add	x10, x10, #0x0
 ldr	w9, [x10, w9, uxtw #2]
@@ -483,5 +483,5 @@
 orr	w9, w12, w9
 b.hi	<msm_dsi_host_power_on+0x82c>
-adrp	x11, <dsi_sw_reset+0x14>
+adrp	x11, <dsi_sw_reset+0x2c>
 add	x11, x11, #0x0
 ldr	w10, [x11, w10, uxtw #2]
@@ -631,5 +631,5 @@
 ldr	x8, [x19, #0x38]
 mov	x21, x0
-adrp	x3, <dsi_sw_reset+0x14>
+adrp	x3, <dsi_sw_reset+0x2c>
 add	x3, x3, #0x0
 mov	x0, xzr
@@ -656,5 +656,5 @@
 dmb	oshst
 mov	w9, #0x23f              // =575
-adrp	x3, <dsi_sw_reset+0x14>
+adrp	x3, <dsi_sw_reset+0x2c>
 add	x3, x3, #0x0
 mov	x0, xzr
@@ -710,5 +710,5 @@
 mov	w20, wzr
 mov	w8, #0x1                // =1
-strb	w8, [x19, #0x22d]
+strb	w8, [x19, #0x229]
 add	x0, x19, #0x150
 bl	<msm_dsi_host_power_on+0xb24>
@@ -740,5 +740,5 @@
 b	<msm_dsi_host_power_on+0xbac>
 ldr	x0, [x9, #0x8]
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 bl	<msm_dsi_host_power_on+0xb9c>
@@ -746,5 +746,5 @@
 b	<msm_dsi_host_power_on+0x580>
 ldr	x0, [x9, #0x8]
-adrp	x1, <dsi_sw_reset+0x14>
+adrp	x1, <dsi_sw_reset+0x2c>
 add	x1, x1, #0x0
 bl	<msm_dsi_host_power_on+0xbb4>
```

## msm_dsi_host_enable

Working/clean bytes 72/72; instruction counts 18/18; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -11,5 +11,5 @@
 and	w1, w8, #0x1
 bl	<dsi_op_mode_config>
-strb	w20, [x19, #0x22e]
+strb	w20, [x19, #0x22a]
 ldp	x20, x19, [sp, #0x10]
 mov	w0, wzr
```

## msm_dsi_host_xfer_prepare

Working/clean bytes 568/568; instruction counts 143/143; relocated-byte equality True.

## msm_dsi_host_xfer_restore

Working/clean bytes 496/496; instruction counts 125/125; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -58,10 +58,10 @@
 add	x9, x9, #0x38
 str	w8, [x9]
-ldrb	w8, [x19, #0x22d]
+ldrb	w8, [x19, #0x229]
 cmp	w8, #0x1
 b.ne	<msm_dsi_host_xfer_restore+0x130>
 ldr	w8, [x19, #0x30]
 cbnz	w8, <msm_dsi_host_xfer_restore+0x130>
-adrp	x8, <msm_dsi_host_xfer_restore+0xec>
+adrp	x8, <msm_dsi_host_init+0x470>
 add	x8, x8, #0x0
 add	x0, sp, #0x8
@@ -70,5 +70,5 @@
 tbz	w0, #0x0, <msm_dsi_host_xfer_restore+0x130>
 ldr	x8, [x23, #0x10]
-adrp	x9, <msm_dsi_host_xfer_restore+0xec>
+adrp	x9, <msm_dsi_host_xfer_restore+0x104>
 add	x9, x9, #0x0
 ldr	x8, [x8, #0x10]
```

## dsi_link_clk_disable_6g

Working/clean bytes 140/140; instruction counts 36/36; relocated-byte equality True.

## dsi_cmds2buf_tx

Working/clean bytes 1252/1252; instruction counts 314/314; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -19,5 +19,5 @@
 cmp	w9, #0x4
 b.hi	<dsi_cmds2buf_tx+0x60>
-adrp	x10, <msm_dsi_host_xfer_restore+0xec>
+adrp	x10, <msm_dsi_host_xfer_restore+0x104>
 add	x10, x10, #0x0
 ldr	w9, [x10, x9, lsl #2]
@@ -130,8 +130,8 @@
 cbnz	x9, <dsi_cmds2buf_tx+0x204>
 tbz	w8, #0x3, <dsi_cmds2buf_tx+0x340>
-ldrb	w8, [x21, #0x22d]
+ldrb	w8, [x21, #0x229]
 cmp	w8, #0x1
 b.ne	<dsi_cmds2buf_tx+0x340>
-ldrb	w8, [x21, #0x22e]
+ldrb	w8, [x21, #0x22a]
 cmp	w8, #0x1
 b.ne	<dsi_cmds2buf_tx+0x340>
@@ -141,5 +141,5 @@
 bl	<dsi_cmds2buf_tx+0x230>
 ldr	x8, [x21, #0x38]
-adrp	x24, <msm_dsi_host_xfer_restore+0xec>
+adrp	x24, <msm_dsi_host_xfer_restore+0x104>
 add	x24, x24, #0x0
 mov	x22, x0
@@ -195,5 +195,5 @@
 bl	<dsi_cmds2buf_tx+0x308>
 cbnz	w22, <dsi_cmds2buf_tx+0x330>
-adrp	x3, <msm_dsi_host_xfer_restore+0xec>
+adrp	x3, <msm_dsi_host_xfer_restore+0x104>
 add	x3, x3, #0x0
 add	x1, x26, #0x10
@@ -216,5 +216,5 @@
 bl	<dsi_cmds2buf_tx+0x35c>
 mov	x21, x0
-adrp	x3, <msm_dsi_host_xfer_restore+0xec>
+adrp	x3, <msm_dsi_host_xfer_restore+0x104>
 add	x3, x3, #0x0
 mov	x0, xzr
@@ -227,7 +227,7 @@
 ldr	x8, [x20, #0x10]
 ldrb	w2, [x20, #0x1]
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 ldrb	w3, [x8]
@@ -238,27 +238,27 @@
 b	<dsi_cmds2buf_tx+0x47c>
 mov	w19, w0
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 mov	w2, w19
 bl	<dsi_cmds2buf_tx+0x3d0>
 b	<dsi_cmds2buf_tx+0x190>
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 bl	<dsi_cmds2buf_tx+0x3e8>
 mov	w19, #-0x16             // =-22
 ldrb	w2, [x20, #0x1]
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 bl	<dsi_cmds2buf_tx+0x404>
 b	<dsi_cmds2buf_tx+0x47c>
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 mov	w2, w19
@@ -266,7 +266,7 @@
 mov	w19, #-0x16             // =-22
 b	<dsi_cmds2buf_tx+0x47c>
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 mov	w2, w22
@@ -274,8 +274,8 @@
 mov	w19, w22
 b	<dsi_cmds2buf_tx+0x190>
-adrp	x8, <msm_dsi_host_xfer_restore+0xec>
+adrp	x8, <msm_dsi_host_xfer_restore+0x104>
 add	x8, x8, #0x0
 mov	w21, w0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 mov	x0, x8
@@ -302,7 +302,7 @@
 ldr	x8, [x20, #0x10]
 ldrb	w2, [x20, #0x1]
-adrp	x0, <msm_dsi_host_xfer_restore+0xec>
-add	x0, x0, #0x0
-adrp	x1, <msm_dsi_host_xfer_restore+0xec>
+adrp	x0, <msm_dsi_host_xfer_restore+0x104>
+add	x0, x0, #0x0
+adrp	x1, <msm_dsi_host_xfer_restore+0x104>
 add	x1, x1, #0x0
 ldrb	w3, [x8]
```

## dsi_host_transfer

Working/clean bytes 108/108; instruction counts 65/65; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -2,5 +2,5 @@
 nop
 cbz	x1, <dsi_host_transfer+0x64>
-ldrb	w8, [x0, #0x22d]
+ldrb	w8, [x0, #0x229]
 cmp	w8, #0x1
 b.ne	<dsi_host_transfer+0x64>
```

## dsi_host_irq

Working/clean bytes 736/712; instruction counts 185/179; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -34,5 +34,5 @@
 bl	<dsi_host_irq+0x84>
 tbnz	w20, #0x18, <dsi_host_irq+0xb4>
-tbnz	w20, #0x10, <dsi_host_irq+0x2d0>
+tbnz	w20, #0x10, <dsi_host_irq+0x2b8>
 tbz	w20, #0x0, <dsi_host_irq+0x9c>
 add	x0, x19, #0x110
@@ -92,16 +92,13 @@
 eor	x9, x9, x9
 cbnz	x9, <dsi_host_irq+0x170>
-cbz	w8, <dsi_host_irq+0x1ac>
+cbz	w8, <dsi_host_irq+0x1a0>
 ldr	x9, [x19, #0x38]
 dmb	oshst
 add	x9, x9, #0x8
 str	w8, [x9]
-ldr	w10, [x19, #0x228]
 ldr	w9, [x19, #0x184]
-add	w10, w10, #0x1
-orr	w11, w9, #0x4
-str	w10, [x19, #0x228]
-str	w11, [x19, #0x184]
-tbz	w8, #0x7, <dsi_host_irq+0x1ac>
+orr	w10, w9, #0x4
+str	w10, [x19, #0x184]
+tbz	w8, #0x7, <dsi_host_irq+0x1a0>
 orr	w8, w9, #0xc
 str	w8, [x19, #0x184]
@@ -112,6 +109,6 @@
 mov	w9, w8
 eor	x9, x9, x9
-cbnz	x9, <dsi_host_irq+0x1c4>
-cbz	w8, <dsi_host_irq+0x1f0>
+cbnz	x9, <dsi_host_irq+0x1b8>
+cbz	w8, <dsi_host_irq+0x1e4>
 ldr	x10, [x19, #0x38]
 dmb	oshst
@@ -129,16 +126,13 @@
 mov	w9, w8
 eor	x9, x9, x9
-cbnz	x9, <dsi_host_irq+0x208>
-cbz	w8, <dsi_host_irq+0x238>
+cbnz	x9, <dsi_host_irq+0x1fc>
+cbz	w8, <dsi_host_irq+0x220>
 ldr	x9, [x19, #0x38]
 dmb	oshst
 add	x9, x9, #0xbc
 str	w8, [x9]
-ldr	w8, [x19, #0x228]
-ldr	w9, [x19, #0x184]
-add	w8, w8, #0x1
-orr	w9, w9, #0x1
-str	w8, [x19, #0x228]
-str	w9, [x19, #0x184]
+ldr	w8, [x19, #0x184]
+orr	w8, w8, #0x1
+str	w8, [x19, #0x184]
 ldr	x8, [x19, #0x38]
 add	x8, x8, #0x4
@@ -147,6 +141,6 @@
 mov	w9, w8
 eor	x9, x9, x9
-cbnz	x9, <dsi_host_irq+0x250>
-tbz	w8, #0x1f, <dsi_host_irq+0x274>
+cbnz	x9, <dsi_host_irq+0x238>
+tbz	w8, #0x1f, <dsi_host_irq+0x25c>
 ldr	x9, [x19, #0x38]
 dmb	oshst
@@ -162,9 +156,9 @@
 mov	w9, w8
 eor	x9, x9, x9
-cbnz	x9, <dsi_host_irq+0x28c>
+cbnz	x9, <dsi_host_irq+0x274>
 mov	w9, #0x1111             // =4369
 movk	w9, #0x1, lsl #16
 tst	w8, w9
-b.eq	<dsi_host_irq+0x2bc>
+b.eq	<dsi_host_irq+0x2a4>
 ldr	x9, [x19, #0x38]
 dmb	oshst
@@ -177,8 +171,8 @@
 add	x2, x19, #0x188
 mov	w0, #0x8                // =8
-bl	<dsi_host_irq+0x2c8>
+bl	<dsi_host_irq+0x2b0>
 tbz	w20, #0x10, <dsi_host_irq+0x90>
 add	x0, x19, #0x130
-bl	<dsi_host_irq+0x2d4>
+bl	<dsi_host_irq+0x2bc>
 tbnz	w20, #0x0, <dsi_host_irq+0x94>
 b	<dsi_host_irq+0x9c>
```

## msm_dsi_phy_enable

Working/clean bytes 616/616; instruction counts 155/155; relocated-byte equality True.

```diff
--- working
+++ clean
@@ -25,9 +25,9 @@
 cbz	w0, <msm_dsi_phy_enable+0x118>
 mov	w19, w0
-adrp	x1, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x1, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x1, x1, #0x0
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
-adrp	x3, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x3, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x3, x3, #0x0
 add	x0, x22, #0x10
@@ -59,9 +59,9 @@
 dmb	ish
 b	<msm_dsi_phy_enable+0xb8>
-adrp	x1, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x1, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x1, x1, #0x0
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
-adrp	x3, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x3, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x3, x3, #0x0
 add	x0, x22, #0x10
@@ -82,9 +82,9 @@
 cbz	w0, <msm_dsi_phy_enable+0x1a8>
 mov	w19, w0
-adrp	x1, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x1, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x1, x1, #0x0
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
-adrp	x3, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x3, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x3, x3, #0x0
 add	x0, x22, #0x10
@@ -128,9 +128,9 @@
 mov	w19, w0
 cbz	w0, <msm_dsi_phy_enable+0x260>
-adrp	x1, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x1, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x1, x1, #0x0
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
-adrp	x3, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x3, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x3, x3, #0x0
 add	x0, x22, #0x10
```

## dsi_12nm_phy_enable

Working/clean bytes 268/268; instruction counts 68/68; relocated-byte equality True.

## dsi_pll_12nm_init

Working/clean bytes 500/520; instruction counts 126/131; relocated-byte equality False.

```diff
--- working
+++ clean
@@ -2,25 +2,44 @@
 nop
 str	x30, [x18], #0x8
-sub	sp, sp, #0x100
+sub	sp, sp, #0xf0
 stp	x29, x30, [sp, #0xc0]
-str	x23, [sp, #0xd0]
-stp	x22, x21, [sp, #0xe0]
-stp	x20, x19, [sp, #0xf0]
+stp	x22, x21, [sp, #0xd0]
+stp	x20, x19, [sp, #0xe0]
 add	x29, sp, #0xc0
 mrs	x8, SP_EL0
 mov	x19, x0
+add	x0, sp, #0x20
+ldr	x8, [x8, #0x580]
+stur	x8, [x29, #-0x8]
+adrp	x8, <msm_dsi_dphy_timing_calc_v4+0xa0>
+add	x8, x8, #0x0
+stp	x8, xzr, [sp, #0x20]
+bl	<dsi_pll_12nm_init+0x40>
+tbz	w0, #0x0, <dsi_pll_12nm_init+0x50>
+ldr	w8, [x19, #0x48]
+cbz	w8, <dsi_pll_12nm_init+0x80>
+mov	w0, #-0x13              // =-19
+mrs	x8, SP_EL0
+ldr	x8, [x8, #0x580]
+ldur	x9, [x29, #-0x8]
+cmp	x8, x9
+b.ne	<dsi_pll_12nm_init+0x204>
+ldp	x20, x19, [sp, #0xe0]
+ldp	x22, x21, [sp, #0xd0]
+ldp	x29, x30, [sp, #0xc0]
+add	sp, sp, #0xf0
+ldr	x30, [x18, #-0x8]!
+ret
+ldr	x8, [x19]
 mov	w1, #0x28               // =40
-ldr	x8, [x8, #0x580]
 mov	w2, #0xdc0              // =3520
-stur	x8, [x29, #-0x8]
-ldr	x8, [x0]
 add	x0, x8, #0x10
-bl	<dsi_pll_12nm_init+0x44>
-cbz	x0, <dsi_pll_12nm_init+0xf4>
+bl	<dsi_pll_12nm_init+0x90>
+cbz	x0, <dsi_pll_12nm_init+0x1ec>
 sub	x8, x29, #0x28
-adrp	x9, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x9, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x9, x9, #0x0
 stp	x8, x9, [sp, #0x20]
-adrp	x8, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x8, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x8, x8, #0x0
 stp	xzr, xzr, [sp]
@@ -29,10 +48,10 @@
 str	x8, [sp, #0x8]
 mov	x8, sp
-ldr	x22, [x19, #0xc8]
+ldr	x21, [x19, #0xc8]
 stp	xzr, x8, [sp, #0x30]
 mov	w8, #0x1                // =1
-ldr	x23, [x19]
+ldr	x22, [x19]
 str	x19, [x0, #0x18]
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
 strb	w8, [sp, #0x48]
@@ -51,23 +70,19 @@
 str	x8, [sp, #0x50]
 str	wzr, [sp, #0x4c]
-bl	<dsi_pll_12nm_init+0xd0>
+bl	<dsi_pll_12nm_init+0x11c>
 add	x8, sp, #0x20
-add	x0, x23, #0x10
+add	x0, x22, #0x10
 mov	x1, x20
 str	x8, [x20, #0x10]
-bl	<dsi_pll_12nm_init+0xe4>
-cbz	w0, <dsi_pll_12nm_init+0xfc>
-mov	w21, w0
-b	<dsi_pll_12nm_init+0x18c>
-mov	w21, #-0xc              // =-12
-b	<dsi_pll_12nm_init+0x1ac>
+bl	<dsi_pll_12nm_init+0x130>
+cbnz	w0, <dsi_pll_12nm_init+0x1c0>
 ldr	x8, [x20, #0x18]
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
 sub	x0, x29, #0x48
 mov	w1, #0x20               // =32
 ldr	w3, [x8, #0x48]
-bl	<dsi_pll_12nm_init+0x114>
-add	x0, x23, #0x10
+bl	<dsi_pll_12nm_init+0x150>
+add	x0, x22, #0x10
 sub	x1, x29, #0x48
 mov	x2, x20
@@ -75,10 +90,9 @@
 mov	w4, #0x1                // =1
 mov	w5, #0x20               // =32
-bl	<dsi_pll_12nm_init+0x130>
-mov	x21, x0
+bl	<dsi_pll_12nm_init+0x16c>
 cmn	x0, #0x1, lsl #12       // =0x1000
-b.hi	<dsi_pll_12nm_init+0x188>
-str	x21, [x22, #0x8]
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+b.hi	<dsi_pll_12nm_init+0x1bc>
+str	x0, [x21, #0x8]
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
 ldr	x8, [x20, #0x18]
@@ -86,6 +100,6 @@
 mov	w1, #0x20               // =32
 ldr	w3, [x8, #0x48]
-bl	<dsi_pll_12nm_init+0x15c>
-add	x0, x23, #0x10
+bl	<dsi_pll_12nm_init+0x194>
+add	x0, x22, #0x10
 add	x1, sp, #0x58
 mov	x2, x20
@@ -93,34 +107,25 @@
 mov	w4, #0x1                // =1
 mov	w5, #0x18               // =24
-bl	<dsi_pll_12nm_init+0x178>
-mov	x21, x0
+bl	<dsi_pll_12nm_init+0x1b0>
 cmn	x0, #0x1, lsl #12       // =0x1000
-b.ls	<dsi_pll_12nm_init+0x1e0>
-cbz	w21, <dsi_pll_12nm_init+0x1e4>
+b.ls	<dsi_pll_12nm_init+0x1f4>
+cbz	w0, <dsi_pll_12nm_init+0x1f8>
 ldr	x8, [x19]
-adrp	x1, <msm_dsi_dphy_timing_calc_v4+0x88>
+mov	x19, x0
+adrp	x1, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x1, x1, #0x0
-adrp	x2, <msm_dsi_dphy_timing_calc_v4+0x88>
+adrp	x2, <msm_dsi_dphy_timing_calc_v4+0xa0>
 add	x2, x2, #0x0
-mov	w3, w21
 add	x0, x8, #0x10
-bl	<dsi_pll_12nm_init+0x1a8>
-mrs	x8, SP_EL0
-ldr	x8, [x8, #0x580]
-ldur	x9, [x29, #-0x8]
-cmp	x8, x9
-b.ne	<dsi_pll_12nm_init+0x1f0>
-mov	w0, w21
-ldp	x20, x19, [sp, #0xf0]
-ldp	x22, x21, [sp, #0xe0]
-ldr	x23, [sp, #0xd0]
-ldp	x29, x30, [sp, #0xc0]
-add	sp, sp, #0x100
-ldr	x30, [x18, #-0x8]!
-ret
-str	x21, [x22, #0x10]
-mov	w21, wzr
+mov	w3, w19
+bl	<dsi_pll_12nm_init+0x1e0>
+mov	x0, x19
+b	<dsi_pll_12nm_init+0x54>
+mov	w0, #-0xc               // =-12
+b	<dsi_pll_12nm_init+0x54>
+str	x0, [x21, #0x10]
+mov	w0, wzr
 str	x20, [x19, #0xb8]
-b	<dsi_pll_12nm_init+0x1ac>
-bl	<dsi_pll_12nm_init+0x1f0>
+b	<dsi_pll_12nm_init+0x54>
+bl	<dsi_pll_12nm_init+0x204>
 32 14 62 f9  	.word	0xf9621432
```

## dsi_pll_12nm_vco_prepare

Working/clean bytes 304/304; instruction counts 77/77; relocated-byte equality True.

```diff
--- working
+++ clean
@@ -53,7 +53,7 @@
 b.ge	<dsi_pll_12nm_vco_prepare+0xa4>
 ldr	x8, [x19]
-adrp	x1, <dsi_12nm_phy_enable+0x84>
+adrp	x1, <dsi_12nm_phy_enable+0x88>
 add	x1, x1, #0x0
-adrp	x2, <dsi_12nm_phy_enable+0x84>
+adrp	x2, <dsi_12nm_phy_enable+0x88>
 add	x2, x2, #0x0
 add	x0, x8, #0x10
```

## dsi_pll_12nm_vco_set_rate

Working/clean bytes 1440/1440; instruction counts 369/369; relocated-byte equality True.

```diff
--- working
+++ clean
@@ -25,5 +25,5 @@
 cmp	x1, x9
 mov	w9, #0x1a0              // =416
-adrp	x17, <dsi_12nm_phy_enable+0x84>
+adrp	x17, <dsi_12nm_phy_enable+0x88>
 add	x17, x17, #0x0
 lsr	x8, x8, #20
```

## dpu_encoder_phys_vid_enable

Working/clean bytes 2956/2956; instruction counts 740/740; relocated-byte equality True.

## dsi_link_clk_enable_6g

Working/clean bytes 404/404; instruction counts 102/102; relocated-byte equality True.


/* SPDX-License-Identifier: GPL-2.0-only */
/*
 * Pure coulomb-counting helpers for tbx505x_qg_ro v4 (shared with the host test).
 *
 * The PMI632 QG keeps a real-time accumulator of its current samples, read-only:
 *   0x488B..0x488D I_ACCUM (24-bit LE, sum of raw s16 IBAT samples, donor sign:
 *                  positive = discharging), 0x488E ACCUM_CNT (8-bit sample count).
 * Both restart at each FIFO interval (seen live 2026-12-14: ~3.3 samples/s,
 * restart every ~78 s, together with STATUS3[3:0] FIFO length changing).
 * The average raw current over the samples added between two polls is
 *   (acc_now - acc_prev) / (cnt_now - cnt_prev)      within one interval, or
 *   acc_now / cnt_now                                 after a restart.
 */
#ifndef TBX505X_QG_CC_H
#define TBX505X_QG_CC_H

struct qgcc_snap {
	unsigned int acc;	/* 24-bit raw */
	unsigned int cnt;	/* 8-bit */
	unsigned int fifo;	/* STATUS3 [3:0] */
};

static inline int qgcc_sext24(unsigned int v)
{
	v &= 0xffffff;
	return (v & 0x800000) ? (int)v - 0x1000000 : (int)v;
}

/*
 * Average raw current (s16 scale, x16 fixed point to keep precision) over the
 * samples that arrived between prev and cur. Returns the number of samples
 * used, 0 if none arrived (caller keeps the last average).
 */
static inline int qgcc_avg_raw16(const struct qgcc_snap *prev, const struct qgcc_snap *cur,
				 long long *avg16)
{
	unsigned int pc = prev->cnt & 0xff, cc = cur->cnt & 0xff;
	long long sum;
	int n;

	if (cur->fifo == prev->fifo && cc >= pc) {
		n = (int)(cc - pc);
		sum = qgcc_sext24(cur->acc - prev->acc);
	} else {
		/* interval restarted: only the samples since the restart are visible */
		n = (int)cc;
		sum = qgcc_sext24(cur->acc);
	}
	if (n <= 0)
		return 0;
	*avg16 = (sum * 16) / n;
	return n;
}

/* raw x16 -> uA, donor sign (positive = discharging); 152.588 uA/LSB */
static inline long long qgcc_raw16_to_ua(long long avg16)
{
	return (avg16 * 152588LL) / (16LL * 1000LL);
}

/* charge moved in dt_ms at current ua, in uA*s (micro-coulomb) */
static inline long long qgcc_uas(long long ua, long long dt_ms)
{
	return (ua * dt_ms) / 1000;
}

#endif

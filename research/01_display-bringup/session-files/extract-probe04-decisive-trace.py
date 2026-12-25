from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "outputs/native-stage-b-03/kernel-live.log"
DEST = ROOT / "outputs/native-stage-b-03/trace-most-informative.txt"

patterns = [
    r"stage=probe04_ready ",
    r"dsi0 seq=1 stage=transfer_entry window=transfer ",
    r"dsi0 seq=1 stage=dma_bytes_pre_kick order=.*dma_bytes=04 00 39 c0 ff 98 81 03",
    r"dsi0 seq=1 stage=pre_kick order=.*cmd_pclk=1",
    r"dsi0 seq=1 stage=irq_snapshot ",
    r"dsi0 seq=1 stage=completion_wait window=dma_kick .*ret=60",
    r"dsi0 seq=1 stage=restore_entry order=.*cmd_pclk=1",
    r"dsi0 seq=1 stage=before_opp_drop order=.*cmd_pclk=0",
    r"dsi0 seq=2 stage=transfer_entry window=transfer ",
    r"dsi0 seq=2 stage=vco_program_before order=.*pll_req=1142400000",
    r"dsi0 seq=2 stage=vco_program_after order=.*pll_req=1142400000",
    r"dsi0 seq=2 stage=provider window=opp_byte .*fn=update_config clock=pclk0_clk_src",
    r"dsi0 seq=2 stage=provider window=opp_byte .*fn=update_config clock=byte0_clk_src",
    r"dsi0 seq=2 stage=after_opp_byte order=.*pixel=47600000 byte=35700000",
    r"dsi0 seq=2 stage=vco_program_before order=.*pll_req=1713600000",
    r"dsi0 seq=2 stage=vco_program_after order=.*pll_req=1713600000",
    r"dsi0 seq=2 stage=provider window=pixel_restore .*fn=update_config clock=pclk0_clk_src",
    r"dsi0 seq=2 stage=after_pixel_rate order=.*pixel=71400000 byte=53550000",
    r"dsi0 seq=2 stage=enable_pixel order=.*pc_prepare=2 pc_enable=2",
    r"dsi0 seq=2 stage=dma_bytes_pre_kick order=.*dma_bytes=01 00 15 80",
    r"dsi0 seq=2 stage=pre_kick window=dma_kick .*p_cmd=0x11 ",
    r"dsi0 seq=2 stage=completion_wait window=dma_kick .*ret=0",
    r"dsi0 seq=2 stage=timeout window=dma_kick ",
    r"stage=probe04_capture records=70 dropped=0 irq_records=1 cap=192",
]

lines = SOURCE.read_text(encoding="utf-8", errors="replace").splitlines()
selected = []
for pattern in patterns:
    matches = [line for line in lines if re.search(pattern, line)]
    if len(matches) != 1:
        raise SystemExit(f"expected one match for {pattern!r}, got {len(matches)}")
    selected.append(matches[0])

DEST.write_text("\n".join(selected) + "\n", encoding="utf-8", newline="\n")
print(f"wrote {len(selected)} decisive trace lines to {DEST}")

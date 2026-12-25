# Which FIFO and which side?

Logical transmit path: GEM memory -> SSPP/DMA0 -> LM0 -> CTL0/INTF1 -> DSI video input/MDP FIFO -> video packet formatting and lane distribution -> per-data-lane HS transmit FIFOs -> PHY/serializer -> panel.

This placement is the logical model implied by the separately named VIDEO_MDP, CMD_MDP, CMD_DMA, LP-lane0 and HS-lane0..3 status fields in local `dsi.xml`. The software does not expose a silicon block diagram or precise packetizer/FIFO boundary. In particular, it cannot prove whether a flagged per-lane FIFO is immediately before or internally integrated with serialization.

The flagged FIFOs are four **forward HS lane transmit FIFOs**, not MDP source-memory queues, receive FIFOs, or the VIDEO_MDP input FIFO. Overflow means an overflow event at those queues; it does not directly mean DSI is demanding pixels faster than MDP provides them. Ordinary shortage would more naturally predict underflow, which was not sampled.

| Candidate | Compatibility / discrimination |
|---|---|
| A: input faster than sustained drain | Compatible, but no persistent frequency-ratio mismatch found; effective drain can still lose time to packets/transitions |
| B: DSI consumes faster than MDP supplies | Weakened as direct interpretation: lane overflow, not lane or VIDEO_MDP underflow |
| C: packetizer/lane transmission stalls while input continues | Compatible; cannot locate a stop to packetizer vs PHY from these latches |
| D: video timing/HS state-machine stall | Compatible; engine busy and continuing MDP frames do not rule it out |
| E: unrelated/sticky status | Persistence to frame8 can be sticky; old residue is weakened by clean frame1, but event order remains unknown |

All four lanes changing together favors a shared transmit/timing/transition mechanism over a single-lane defect. This is inference, not proof. Empty-plus-overflow does not prove a currently backed-up FIFO: an event may have latched and subsequently drained. See STATUS_DECODE for that distinction.

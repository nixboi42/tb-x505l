# Reproducibility matrix

Result: **STOPPED on clean boot #1**

| Test | Result |
|---|---|
| Fresh/cold clean boot #1 | Display insertion PASS; later hardware validation FAIL due touchscreen loss |
| Basic blank/unblank | PASS; image returned cleanly |
| Brightness down/up | INCOMPLETE; first down-write returned nonzero, no retry permitted |
| Several minutes ordinary UI use | FAIL; touchscreen became unusable |
| Fresh/cold clean boot #2 | NOT RUN due failure stop rule |
| Fresh/cold clean boot #3 | NOT RUN due failure stop rule |

No source was modified between build and hardware validation. The requested
three-boot reproducibility claim cannot be made.

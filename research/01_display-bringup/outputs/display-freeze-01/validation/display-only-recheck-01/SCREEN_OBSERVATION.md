# Exact user observations

## Test boot1

At clean MSM/pre-blank brightness question: “no image, no backlight”.

Clarification: “i looked at the screen and it was blank, tried to press power on and nothing happened. try to write back the value maybe i missed when we lost the display”.

The original pair had already restored40 successfully. User explicitly requested an additional original-value write; one40 setter succeeded. Subsequent report: “nothing on screen nor display reboot and try again?”

Interpretation: no correct visible image confirmed; later screen was dark with no backlight by user observation; startup/first-loss timestamp UNKNOWN. A user power press was reported, so later state is not a controlled blank/unblank measurement. No claim of brightness visually dimming/restoring.

## Separately requested retry boot2

After reboot, before custom MSM: “reboot postmarketos logo appeared dimmed, around 40%”. Percentage is subjective visual impression, not a sysfs reading.

Question asked user to watch clean takeover/brightness and avoid buttons. Reply: “blank”.

Interpretation: a boot logo was seen before native takeover; correct native image/visible brightness change was not confirmed in the native interval. Backlight state during retry's blank interval was not independently described; do not conflate “blank” with a measured backlight electrical state. No extra button press was reported for retry interval.

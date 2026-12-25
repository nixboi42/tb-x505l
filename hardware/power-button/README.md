# TB-X505 power key replacement (estimated dimensions)

Part numbers: 5B68C14988 is listed as "TB-801LV Power Key_WH" (white, Smart Tab M10 HD / Tab B10 HD).
The plain TB-X505 key is 5B68C14572 (black) or 5B68C14570 (white). No seller publishes dimensions or a drawing.

Files
- power_button.scad: parametric model. Set `mode` to "full" (OEM-style key with retaining flange and switch nub, fitted from inside) or "cap" (glue-on cap over a broken stub).
- power_button_full.stl / power_button_cap.stl: rendered from the estimated defaults.
- fit_gauge.scad / .stl: 4x4 grid of pill pegs. Rows (dots on the left, 1-4) = width 2.2/2.4/2.6/2.8 mm. Columns (dots at the bottom) = length 8.0/8.5/9.0/9.5 mm.

Measure (calipers), then edit the top of power_button.scad
- hole_len, hole_wid: the slot in the frame
- wall: frame thickness at the slot
- protrude: how far the old key stood out (compare with the volume key)
- stub_len, stub_wid, stub_h: what is left in the hole, if anything

Printing: 0.4 mm nozzle, 0.12 mm layers, 100% infill, PETG or ABS/ASA (PLA works for a test). Print the full key cap-face down, no supports. `fit` (0.15 mm per side) is the clearance; raise it if the key sticks.

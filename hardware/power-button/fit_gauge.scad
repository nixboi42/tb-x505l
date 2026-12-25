// Fit gauge for the TB-X505 power key slot.
// 4 x 4 grid of pill pegs. Rows = width, columns = length.
// Try pegs in the slot: the snug one gives you hole_len / hole_wid.
// Row/column marks: number of dots next to the row/column = index (1-4).
widths  = [2.2, 2.4, 2.6, 2.8];
lengths = [8.0, 8.5, 9.0, 9.5];
peg_h = 3;
pitch_x = 14; pitch_y = 9;
base_h = 1.2;
$fn = 40;

module pill(l, w, h) {
    hull() for (s = [-1, 1]) translate([s*(l-w)/2, 0, 0]) cylinder(d = w, h = h);
}

translate([-8, -8, 0]) cube([pitch_x*4 + 10, pitch_y*4 + 8, base_h]);
for (i = [0:3], j = [0:3])
    translate([j*pitch_x + 7, i*pitch_y + 1, base_h - 0.01])
        pill(lengths[j], widths[i], peg_h);
// row index dots (left edge), 1..4 dots
for (i = [0:3], k = [0:i])
    translate([-6, i*pitch_y + 1 + (k - i/2)*1.6, base_h - 0.01]) cylinder(d = 1.0, h = 0.6);
// column index dots (bottom edge)
for (j = [0:3], k = [0:j])
    translate([j*pitch_x + 7 + (k - j/2)*1.6, -6, base_h - 0.01]) cylinder(d = 1.0, h = 0.6);

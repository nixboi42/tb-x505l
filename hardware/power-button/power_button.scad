// Replacement power key for Lenovo Tab M10 HD (TB-X505F/L/X)
// OEM parts: 5B68C14572 (black, TB-X505 PW key), 5B68C14570 (white),
//            5B68C14988 (white, Smart Tab M10 HD / Tab B10 HD).
// No official drawing exists. Every number below is an ESTIMATE
// until replaced with caliper measurements. All sizes in mm.
//
// Modes:
//   "full" = OEM-style key: visible cap + retaining flange + plunger nub.
//            Fitted from inside, so the tablet has to be opened.
//   "cap"  = glue-on cap that slips over the broken stub left in the hole.
//            No opening needed if the original key's base is still inside.

mode = "full";            // "full" or "cap"

// ---- Measure these on the tablet ----
hole_len   = 9.0;         // slot length in the frame (long axis)
hole_wid   = 2.6;         // slot width (across the tablet's thickness)
wall       = 1.0;         // frame wall thickness at the slot
protrude   = 0.7;         // how far the key stood proud of the edge
press_gap  = 0.6;         // inside: gap from wall's inner face to switch top
                          //  (= flange + nub height when resting)

// ---- Measure these on the broken stub (cap mode) ----
stub_len   = 7.0;
stub_wid   = 1.8;
stub_h     = 1.2;         // how much stub sticks up you can grab

// ---- Printer tuning ----
fit        = 0.15;        // clearance per side between key and hole
stub_fit   = 0.10;        // clearance per side for the glue socket
$fn        = 48;

// ---- Derived / design ----
cap_len    = hole_len - 2*fit;
cap_wid    = hole_wid - 2*fit;
cap_h      = wall + protrude;
flange_ext = 0.9;         // flange overhang past the hole, each side
flange_h   = 0.5;
nub_d      = 1.4;
nub_h      = max(press_gap - flange_h, 0.1);

module pill(l, w, h) {
    hull() for (s = [-1, 1])
        translate([s*(l-w)/2, 0, 0]) cylinder(d = w, h = h);
}

module full_key_printable() {
    // printed cap-face down on the bed: flange and nub need no supports
    pill(cap_len, cap_wid, cap_h);
    translate([0, 0, cap_h - 0.01])
        pill(cap_len + 2*flange_ext, cap_wid + 2*flange_ext, flange_h);
    translate([0, 0, cap_h + flange_h - 0.02]) cylinder(d = nub_d, h = nub_h);
}

module glue_cap() {
    h = protrude + stub_h;
    difference() {
        pill(cap_len, cap_wid, h);
        translate([0, 0, -0.01])
            pill(stub_len + 2*stub_fit, stub_wid + 2*stub_fit, stub_h + 0.01);
    }
}

if (mode == "full") full_key_printable();
else glue_cap();

// Payload pod for the survey quadcopter. Module 3, Lesson 3.
//
// Holds the Raspberry Pi 4, the Camera Module 3 (lens down, through a window
// in the floor) and the 5 V BEC. Hangs under the two 10 mm rails of the
// Holybro X500 V2 on four clamps.
//
// HOW TO USE
//   1. Measure your own parts with calipers and correct every value marked
//      MEASURE. The defaults are starting guesses, not checked dimensions.
//   2. Set part = "drill_template", print it (a few minutes) and lay the Pi,
//      camera and BEC on it. Fix the numbers until every hole lines up.
//   3. Print "tray" and four "cap" parts.
//
// All sizes are millimetres. Written for OpenSCAD. It compiles with these
// defaults. It has not been printed, see TO-VERIFY.md. Open it, press F5
// and fix anything the console reports before you print.

/* [What to make] */
// "tray", "cap", "hanger", "coupon", "drill_template" or "assembly"
part = "assembly";

/* [Frame: MEASURE these on your X500 V2] */
rail_spacing = 60;     // MEASURE: centre to centre distance of the two 10 mm rails
rail_d       = 10;     // MEASURE: rail outside diameter
rail_fit     = 0.3;    // extra diameter so the clamp slides on. Tune to your printer

/* [Raspberry Pi 4 Model B: hole pattern matches Raspberry Pi's HAT mechanical drawing] */
pi_len      = 85;      // board length
pi_wid      = 56;      // board width
pi_hole_x   = 58;      // hole spacing along the length
pi_hole_y   = 49;      // hole spacing across the width
pi_hole_inset = 3.5;   // first hole row from the short edge at the SD card end
pi_pilot_d  = 2.1;     // pilot hole for an M2.5 screw cutting its own thread in plastic
pi_standoff_h = 16;    // MEASURE: must clear the camera board, its cable and the BEC
pi_top_clear  = 18;    // height of the tallest part on the Pi (the USB sockets) plus 2

/* [Camera Module 3: not checked against a drawing, use the drill template] */
cam_hole_dx = 21;      // hole spacing across the board
cam_hole_dy = 12.5;    // hole spacing along the board
cam_lens_to_low_holes = 0;  // MEASURE: distance from lens centre to the hole row nearest the lens
cam_pilot_d = 1.7;     // pilot hole for an M2 screw
cam_post_h  = 6;       // MEASURE: sets how far the lens sits inside the window
cam_window_d = 14;     // hole in the floor for the lens
cam_x = 0;             // lens position in the tray, from the tray centre
cam_y = 8;

/* [BEC: MEASURE yours] */
bec_len = 45;
bec_wid = 20;
bec_x = 0;
bec_y = -17;

/* [Structure] */
wall  = 2.0;           // wall thickness
floor_t = 2.4;         // floor thickness
clear = 3;             // gap between the Pi and the walls
ear_len = 14;          // clamp length along the rail
ear_t   = 9;           // clamp beam thickness
cap_t   = 8;           // clamp cap thickness
bolt_d  = 3.4;         // clearance hole for M3
clamp_gap = 0.6;       // gap left between cap and beam so the screws squeeze the rail

/* [Test coupon, Lesson 4] */
coupon_len = 120;
coupon_wid = 20;
coupon_t   = 3;

// ---------- derived sizes ----------
$fn = 48;
inner_x = pi_len + 2 * clear;
inner_y = pi_wid + 2 * clear;
inner_z = pi_standoff_h + 1.6 + pi_top_clear;
outer_x = inner_x + 2 * wall;
outer_y = inner_y + 2 * wall;
H = floor_t + inner_z;                 // tray height
bolt_off = rail_d / 2 + 4.5;           // clamp screw distance from the rail centre
ear_w = 2 * (bolt_off + 4.5);          // clamp width across the rail
beam_w = max(rail_spacing + ear_w, outer_y);
// The Pi hole pattern is not centred on the board. Shift it so the board is centred.
pi_pattern_x = -(pi_len / 2 - pi_hole_inset - pi_hole_x / 2);

echo(str("Tray outside size: ", outer_x + 2 * ear_len, " x ", beam_w, " x ", H, " mm"));
echo(str("Clamp screws: M3, at least ", cap_t + ear_t + clamp_gap + 4, " mm long, with a locknut"));

module pi_holes() {
    for (sx = [-1, 1], sy = [-1, 1])
        translate([pi_pattern_x + sx * pi_hole_x / 2, sy * pi_hole_y / 2, 0]) children();
}

module cam_holes() {
    for (sx = [-1, 1], row = [0, 1])
        translate([cam_x + sx * cam_hole_dx / 2, cam_y + cam_lens_to_low_holes + row * cam_hole_dy, 0]) children();
}

module bec_slots() {
    // four slots for two cable ties around the BEC
    for (sx = [-1, 1], sy = [-1, 1])
        translate([bec_x + sx * bec_len / 4 - 2.5, bec_y + sy * (bec_wid / 2 + 2) - 1, -1])
            cube([5, 2, floor_t + 2]);
}

module clamp_bolt_positions() {
    for (s = [-1, 1], b = [-1, 1])
        translate([0, s * rail_spacing / 2 + b * bolt_off, 0]) children();
}

module beam(sx) {
    // cross beam at one end of the tray with the lower half of two rail clamps
    x0 = sx > 0 ? outer_x / 2 : -outer_x / 2 - ear_len;
    xw = sx > 0 ? outer_x / 2 - wall : -outer_x / 2;
    difference() {
        hull() {
            translate([x0, -beam_w / 2, H - ear_t]) cube([ear_len, beam_w, ear_t]);
            // strip on the end wall, so the beam prints on a 45 degree slope with no support
            translate([xw, -outer_y / 2, H - ear_t - ear_len]) cube([wall, outer_y, ear_t + ear_len]);
        }
        // rail seats
        for (s = [-1, 1])
            translate([x0 - 1, s * rail_spacing / 2, H + clamp_gap / 2])
                rotate([0, 90, 0]) cylinder(d = rail_d + rail_fit, h = ear_len + 2);
        // screw holes, with a flat seat underneath for the locknut
        translate([x0 + ear_len / 2, 0, 0]) clamp_bolt_positions() {
            translate([0, 0, H - ear_t - ear_len - 1]) cylinder(d = bolt_d, h = ear_t + ear_len + 2);
            translate([0, 0, H - ear_t - ear_len - 1]) cylinder(d = 7.5, h = ear_len + 1);
        }
    }
}

module tray() {
    difference() {
        translate([-outer_x / 2, -outer_y / 2, 0]) cube([outer_x, outer_y, H]);
        // inside
        translate([-inner_x / 2, -inner_y / 2, floor_t]) cube([inner_x, inner_y, inner_z + 1]);
        // camera window
        translate([cam_x, cam_y, -1]) cylinder(d = cam_window_d, h = floor_t + 2);
        bec_slots();
        // cooling slots in both long walls
        for (i = [-2 : 2], sy = [-1, 1])
            translate([i * 14 - 3, sy * (outer_y / 2 - wall / 2) - wall, floor_t + 8])
                cube([6, 2 * wall, inner_z - 18]);
        // notch for W2, W3 and the camera cable W4 is inside, so one notch is enough
        translate([-10, outer_y / 2 - wall - 1, H - 8]) cube([20, wall + 2, 9]);
    }
    // Pi standoffs
    pi_holes() difference() {
        cylinder(d = 6.5, h = floor_t + pi_standoff_h);
        translate([0, 0, floor_t + pi_standoff_h - 8]) cylinder(d = pi_pilot_d, h = 9);
    }
    // camera posts
    cam_holes() difference() {
        cylinder(d = 4.5, h = floor_t + cam_post_h);
        translate([0, 0, floor_t]) cylinder(d = cam_pilot_d, h = cam_post_h + 1);
    }
    beam(1);
    beam(-1);
}

module cap() {
    // upper half of one rail clamp. Print four, flat side down.
    difference() {
        translate([-ear_len / 2, -ear_w / 2, 0]) cube([ear_len, ear_w, cap_t]);
        translate([-ear_len / 2 - 1, 0, -clamp_gap / 2])
            rotate([0, 90, 0]) cylinder(d = rail_d + rail_fit, h = ear_len + 2);
        for (b = [-1, 1]) translate([0, b * bolt_off, -1]) cylinder(d = bolt_d, h = cap_t + 2);
    }
}

module hanger() {
    // lower half of one rail clamp as a separate block, for the fiberglass plate version
    difference() {
        translate([-ear_len / 2, -ear_w / 2, 0]) cube([ear_len, ear_w, ear_t]);
        translate([-ear_len / 2 - 1, 0, ear_t + clamp_gap / 2])
            rotate([0, 90, 0]) cylinder(d = rail_d + rail_fit, h = ear_len + 2);
        for (b = [-1, 1]) translate([0, b * bolt_off, -1]) cylinder(d = bolt_d, h = ear_t + 2);
    }
}

module drill_template() {
    // Thin plate with every hole in it. Also the outline of the fiberglass plate.
    t = 1.2;
    difference() {
        translate([-outer_x / 2 - ear_len, -beam_w / 2, 0]) cube([outer_x + 2 * ear_len, beam_w, t]);
        pi_holes() translate([0, 0, -1]) cylinder(d = 2.8, h = t + 2);
        cam_holes() translate([0, 0, -1]) cylinder(d = 2.2, h = t + 2);
        translate([cam_x, cam_y, -1]) cylinder(d = cam_window_d, h = t + 2);
        bec_slots();
        for (sx = [-1, 1])
            translate([sx * (outer_x / 2 + ear_len / 2), 0, -1])
                clamp_bolt_positions() cylinder(d = bolt_d, h = t + 2);
    }
}

module coupon() {
    cube([coupon_len, coupon_wid, coupon_t]);
}

if (part == "tray") tray();
else if (part == "cap") cap();
else if (part == "hanger") hanger();
else if (part == "drill_template") drill_template();
else if (part == "coupon") coupon();
else {
    tray();
    for (sx = [-1, 1], s = [-1, 1])
        translate([sx * (outer_x / 2 + ear_len / 2), s * rail_spacing / 2, H + clamp_gap]) cap();
    // the rails, shown see-through
    for (s = [-1, 1])
        %translate([-125, s * rail_spacing / 2, H + clamp_gap / 2]) rotate([0, 90, 0]) cylinder(d = rail_d, h = 250);
}

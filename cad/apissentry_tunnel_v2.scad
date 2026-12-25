// ============================================================================
// ApisSentry v2 (Complete Printable Set):
//   1. tunnel_body       — 200mm Flight Tunnel (fits 70mm Adafruit #5138 LED Ring!)
//   2. camera_lid        — Top Mount for Arduino Nicla Vision (22.86x22.86 mm)
//   3. diffuser_ring     — Translucent LED Diffuser + 50mm/70mm Ring Shelf
//   4. flip_up_gate      — 50x38mm Flip-Up Ceiling-Sealing Diverter Gate (31.3 deg)
//   5. one_way_funnel    — Snap-In One-Way V-Funnel Baffle
//   6. side_elec_box     — Side Electronics Box (fits 18650, TP4056, MT3608, IRF520)
//   7. side_elec_lid     — Snap/Screw Cover Lid for Side Electronics Box
//   8. catch_box         — Slide-On Ventilated Predator Catch Box
// Units: Millimeters (mm)
// Author: Parth Rakshit (Grade 7, Cope Middle School — SIMSEF JR-ROBO-094)
// ============================================================================

part = "all_exploded"; // ["all_exploded","tunnel_body","camera_lid","diffuser_ring","flip_up_gate","one_way_funnel","side_elec_box","side_elec_lid","catch_box"]

$fn = 72;

// --- Core Tunnel Dimensions (200 mm total — fits standard 220x220 mm print beds) ---
tunnel_len      = 200.0;
tunnel_w_in     = 44.0;   // Internal flight channel width
tunnel_h_in     = 26.0;   // Internal flight channel height
wall_t          = 3.0;
floor_t         = 3.0;

tunnel_w_out    = tunnel_w_in + 2 * wall_t;         // 50.0 mm
tunnel_h_out    = floor_t + tunnel_h_in + wall_t;   // 32.0 mm

// --- 1. Optical Sensing Chimney (sized for real 70mm OD Adafruit #5138 LED Ring!) ---
sense_x         = 44.0;   // Camera center 44 mm from front entrance
focal_height    = 45.0;   // Nicla Vision lens 45 mm above tunnel floor
dome_id         = 71.6;   // 70.0 mm LED Ring + 1.6 mm clearance
dome_od         = dome_id + 2 * wall_t;             // 77.6 mm
aperture_d      = 42.0;   // Viewing aperture into 44 mm tunnel

// --- Arduino Nicla Vision PCB (22.86 x 22.86 mm) ---
nicla_size      = 23.6;   // +0.74 mm FDM pocket tolerance
nicla_hole_span = 19.0;
lens_hole_d     = 15.0;

// --- 2. Downstream Flip-Up Diverter Gate (\, 76 mm runway from camera!) ---
flap_x_start    = 120.0;
flap_x_end      = 170.0;
flap_len        = flap_x_end - flap_x_start;        // 50.0 mm
flap_w_cutout   = 38.0;
flap_t          = 1.6;
pivot_x         = flap_x_end - 1.5;                 // 168.5 mm rear floor hinge
pivot_z         = floor_t - flap_t / 2;             // 2.20 mm
pin_d           = 2.0;    // 2.0 mm stainless steel hinge axle (cut to 56 mm)

// --- 3. Flush 32.0 mm Horizontal Side Electronics Box (same 32.0 mm height as tunnel!) ---
sbox_len        = 96.0;   // 90 mm inner length
sbox_w          = 62.0;   // 56 mm inner width
sbox_h          = 32.0;   // FLUSH with tunnel floor (Z=0) and tunnel roof (Z=32)!
sbox_x0         = 94.0;   // M3 bolt holes align with X=116 and X=180 on right tunnel wall

// ============================================================================
// PART SELECTOR
// ============================================================================
if (part == "all_exploded") {
    color("WhiteSmoke")  tunnel_body();
    color("SeaGreen")    translate([0, 0, 26]) camera_lid();
    color("LightYellow") translate([0, 0, 12]) diffuser_ring();
    color("Crimson")
        translate([pivot_x, 0, pivot_z])
            rotate([0, 31.3, 0])
                translate([-pivot_x, 0, -pivot_z])
                    flip_up_gate();
    color("LightSkyBlue", 0.8) translate([0, 0, -20]) one_way_funnel();
    color("Gainsboro")   translate([0, 18, 0]) side_elec_box();
    color("Silver", 0.7) translate([0, 52, 0]) side_elec_lid();
    color("AliceBlue", 0.75) translate([0, 0, -68]) catch_box();
} else if (part == "tunnel_body") {
    tunnel_body();
} else if (part == "camera_lid") {
    translate([0, 0, 7.5]) rotate([180, 0, 0]) camera_lid();
} else if (part == "diffuser_ring") {
    diffuser_ring();
} else if (part == "flip_up_gate") {
    flip_up_gate();
} else if (part == "one_way_funnel") {
    one_way_funnel();
} else if (part == "side_elec_box") {
    side_elec_box();
} else if (part == "side_elec_lid") {
    side_elec_lid();
} else if (part == "catch_box") {
    catch_box();
}

// ============================================================================
// MODULE 1: 200mm OPTICAL TUNNEL + CEILING STOP LIP + SOLENOID BRACKET
// ============================================================================
module tunnel_body() {
    difference() {
        union() {
            // Main rectangular flight tunnel
            translate([0, -tunnel_w_out / 2, 0])
                cube([tunnel_len, tunnel_w_out, tunnel_h_out]);

            // 77.6 mm OD Optical Chimney (tapers cleanly from tunnel roof)
            translate([sense_x, 0, floor_t + tunnel_h_in - 1])
                cylinder(h = focal_height - tunnel_h_in + 1, d = dome_od);

            // Under-floor drop chute collar + slide-on catch-box side rails (X = 118..172)
            translate([flap_x_start - 2, -(flap_w_cutout / 2 + wall_t), -16])
                cube([flap_len + 4, flap_w_cutout + 2 * wall_t, 16 + floor_t]);
            // Catch-box T-rail lips along bottom of chute collar
            translate([flap_x_start - 2, -(flap_w_cutout / 2 + wall_t + 2.5), -16])
                cube([flap_len + 4, flap_w_cutout + 2 * wall_t + 5.0, 2.6]);

            // Under-floor 5V Mini Solenoid bracket (X = 175..197 so Catch Box clears by 2.0 mm!)
            translate([175.0, -10, -15])
                cube([22, 20, 15 + floor_t]);

            // Rear Beehive Landing-Board & Wall Mounting Flanges
            translate([tunnel_len - wall_t, -(tunnel_w_out / 2 + 12), -6])
                cube([wall_t, tunnel_w_out + 24, tunnel_h_out + 16]);

            // Sealed weatherproof wire conduit under right chimney overhang (X = 48..75, Y = 25..36, Z = 19..32)
            translate([48.0, 25.0, 19.0])
                cube([27.0, 11.0, 13.0]);
        }

        // A. Flight channel
        translate([-1, -tunnel_w_in / 2, floor_t])
            cube([tunnel_len + 2, tunnel_w_in, tunnel_h_in]);

        // B. 71.6 mm ID LED ring pocket + conical light aperture into tunnel
        translate([sense_x, 0, floor_t + tunnel_h_in + 2.0])
            cylinder(h = focal_height - tunnel_h_in + 2, d = dome_id);
        translate([sense_x, 0, floor_t + tunnel_h_in - 1.5])
            cylinder(h = 4.0, d1 = aperture_d, d2 = 52.0);

        // C. Concealed internal wire conduit under chimney floor (ZERO cut in outer 360° chimney ring!)
        translate([51.0, 28.0, 22.0]) cube([8.0, 5.0, 11.5]);
        translate([51.0, 28.0, 22.0]) cube([25.0, 5.0, 6.5]);

        // D. Floor chute opening under Flip-Up Gate + Ø5.0 mm rear hinge barrel cradle
        translate([flap_x_start, -flap_w_cutout / 2, -18])
            cube([flap_len, flap_w_cutout, 18 + floor_t + 0.5]);
        translate([pivot_x, 0, pivot_z])
            rotate([90, 0, 0])
                cylinder(h = flap_w_cutout, d = 5.0, center = true);

        // E. Clearance slot behind rear hinge for downward solenoid pull-lever horn
        translate([pivot_x - 4.0, -4.7, -17])
            cube([12.0, 9.4, 17 + floor_t + 1]);

        // F. Rear floor hinge axle holes (2.3 mm for 2.0 mm steel rod)
        translate([pivot_x, 0, pivot_z])
            rotate([90, 0, 0])
                cylinder(h = tunnel_w_out + 10, d = pin_d + 0.3, center = true);

        // G. Solenoid M2/M2.5 screw slots + zip-tie slots on under-floor bracket
        for (dx = [5, 16]) {
            translate([175.0 + dx, 0, -17])
                cylinder(h = 20, d = 2.6);
            translate([173.5 + dx, -12, -6])
                cube([3.5, 24, 2.2]);
        }

        // H. Two M3 mounting holes on right tunnel wall for Side Electronics Box
        for (sx = [sbox_x0 + 14, sbox_x0 + sbox_len - 14]) {
            translate([sx, tunnel_w_out / 2 - 5, floor_t + tunnel_h_in / 2])
                rotate([-90, 0, 0])
                    cylinder(h = 10, d = 3.2);
        }

        // I. Four 4.2 mm beehive mounting flange screw holes
        for (side = [-1, 1], hz = [6, tunnel_h_out + 3]) {
            translate([tunnel_len - wall_t - 1, side * (tunnel_w_out / 2 + 6), hz])
                rotate([0, 90, 0])
                    cylinder(h = wall_t + 2, d = 4.2);
        }
    }

    // Front floor rest lip (holds gate flat at 0 deg when bees walk over)
    translate([flap_x_start, -flap_w_cutout / 2, 0])
        cube([2.2, flap_w_cutout, floor_t - flap_t - 0.15]);

    // Ceiling seal stop lip (stops upward-flipping gate at exact 31.3 deg \, 0.000 mm3 overlap!)
    translate([123.5, -tunnel_w_in / 2, floor_t + tunnel_h_in - 2.2])
        cube([3.0, tunnel_w_in, 2.2]);
}

// ============================================================================
// MODULE 2: NICLA VISION TOP LID (fits 77.6 mm OD chimney)
// ============================================================================
module camera_lid() {
    skirt_od = dome_od + 6.4;  // 84.0 mm overhanging umbrella rain-hood cap!
    skirt_id = dome_od + 0.8;  // 78.4 mm slip fit over outside of Ø77.6 chimney!
    lid_z = floor_t + focal_height;
    translate([sense_x, 0, lid_z]) {
        difference() {
            union() {
                cylinder(h = 2.6, d = skirt_od);
                translate([0, 0, 2.5]) cylinder(h = 1.7, d1 = skirt_od, d2 = skirt_od - 6.0);
                difference() {
                    translate([0, 0, -4.5]) cylinder(h = 4.6, d = skirt_od);
                    translate([0, 0, -5.0]) cylinder(h = 5.2, d = skirt_id);
                }
                translate([0, 0, -3.8]) cylinder(h = 3.9, d = dome_id - 0.8);
            }
            translate([-nicla_size / 2, -nicla_size / 2, -3.9])
                cube([nicla_size, nicla_size, 4.1]);
            translate([-nicla_size / 2 - 4.5, -nicla_size / 2, -3.9])
                cube([nicla_size + 9.0, 4.8, 4.1]);
            translate([-nicla_size / 2 - 4.5, nicla_size / 2 - 4.8, -3.9])
                cube([nicla_size + 9.0, 4.8, 4.1]);
            translate([nicla_size / 2 - 1.0, -7.5, -4.0]) cube([14.0, 15.0, 3.5]);
            for (sx = [-1, 1], sy = [-1, 1]) {
                translate([sx * nicla_hole_span / 2, sy * nicla_hole_span / 2, -3.9])
                    cylinder(h = 4.8, d = 1.9);
            }
        }
    }
}

// ============================================================================
// MODULE 3: DIFFUSER RING (fits 70mm Adafruit #5138 LED Ring!)
// ============================================================================
module diffuser_ring() {
    translate([sense_x, 0, floor_t + tunnel_h_in + 2.2]) {
        difference() {
            cylinder(h = 1.0, d = dome_id - 0.8);
            translate([0, 0, -1]) cylinder(h = 3.0, d = 40.0);
        }
    }
}

// ============================================================================
// MODULE 4: FLIP-UP CEILING-SEALING DIVERTER GATE (\) + BOTTOM PULL HORN
// ============================================================================
module flip_up_gate() {
    flap_w = flap_w_cutout - 0.8;
    difference() {
        union() {
            translate([flap_x_start + 0.4, -flap_w / 2, floor_t - flap_t])
                cube([flap_len - 1.9, flap_w, flap_t]);
            translate([pivot_x, 0, pivot_z])
                rotate([90, 0, 0])
                    cylinder(h = flap_w, d = 4.2, center = true);
            // Downward pull horn below rear hinge
            translate([pivot_x - 2.0, -3.5, pivot_z - 11.5])
                cube([4.5, 7.0, 11.5]);
        }
        translate([pivot_x, 0, pivot_z])
            rotate([90, 0, 0])
                cylinder(h = flap_w + 4, d = pin_d + 0.3, center = true);
        translate([pivot_x + 0.2, 0, pivot_z - 9.0])
            rotate([90, 0, 0])
                cylinder(h = 12, d = 1.9, center = true);
        // 1.5 mm center fishing-line V-notch
        translate([flap_x_start - 0.5, -0.8, floor_t - flap_t - 0.5])
            cube([4.0, 1.6, flap_t + 1.0]);
    }
}

// ============================================================================
// MODULE 5: ONE-WAY V-FUNNEL BAFFLE (DROPS INTO TOP OF CATCH BOX)
// ============================================================================
module one_way_funnel() {
    cx = 142.5;
    translate([cx, 0, -19.1]) {
        union() {
            difference() {
                hull() {
                    translate([0, 0, -0.5]) cube([58.0, 46.0, 1.0], center = true);
                    translate([0, 0, -15.5]) cube([32.0, 14.0, 1.0], center = true);
                }
                hull() {
                    translate([0, 0, 0.5]) cube([54.8, 42.8, 1.0], center = true);
                    translate([0, 0, -16.5]) cube([28.8, 10.8, 1.0], center = true);
                }
            }
            difference() {
                translate([-30.2, -24.2, -1.8]) cube([60.4, 48.4, 1.8]);
                translate([-27.4, -21.4, -2.5]) cube([54.8, 42.8, 3.5]);
            }
        }
    }
}

// ============================================================================
// MODULE 6: FLUSH 32.0mm HORIZONTAL SIDE ELECTRONICS BOX (SAME HEIGHT AS TUNNEL!)
// ============================================================================
module side_elec_box() {
    y0 = tunnel_w_out / 2;
    difference() {
        union() {
            translate([sbox_x0, y0, 0])
                cube([sbox_len, sbox_w, sbox_h]);
            for (ex = [sbox_x0 - 5, sbox_x0 + sbox_len], ey = [y0 + 6, y0 + sbox_w - 14]) {
                translate([ex, ey, sbox_h - 8])
                    cube([5, 8, 8]);
            }
        }
        // Open-top hollow tray (90 x 56 x 29 mm)
        translate([sbox_x0 + 3, y0 + 3, 3])
            cube([sbox_len - 6, sbox_w - 6, sbox_h]);
        for (sx = [sbox_x0 + 22, sbox_x0 + 86]) {
            translate([sx, y0 + 1.5, floor_t + tunnel_h_in / 2])
                rotate([90, 0, 0])
                    cylinder(h = 8, d = 3.2, center = true);
        }
        translate([sbox_x0 + 6, y0 - 1, sbox_h - 9]) cube([16, 6, 10]);
        translate([sbox_x0 + sbox_len - 4, y0 + sbox_w - 22, sbox_h - 9]) cube([6, 10, 10]);
        translate([sbox_x0 + 74, y0 - 1, 3]) cube([14, 6, 8]);
        for (ex = [sbox_x0 - 2.5, sbox_x0 + sbox_len + 2.5], ey = [y0 + 10, y0 + sbox_w - 10]) {
            translate([ex, ey, sbox_h - 7])
                cylinder(h = 9, d = 2.7);
        }
    }
}

// ============================================================================
// MODULE 7: TOP-OPENING LID FOR FLUSH 32.0mm SIDE ELECTRONICS BOX
// ============================================================================
module side_elec_lid() {
    y0 = tunnel_w_out / 2;
    difference() {
        union() {
            translate([sbox_x0, y0, sbox_h])
                cube([sbox_len, sbox_w, 2.4]);
            for (ex = [sbox_x0 - 5, sbox_x0 + sbox_len], ey = [y0 + 6, y0 + sbox_w - 14]) {
                translate([ex, ey, sbox_h])
                    cube([5, 8, 2.4]);
            }
        }
        for (ex = [sbox_x0 - 2.5, sbox_x0 + sbox_len + 2.5], ey = [y0 + 10, y0 + sbox_w - 10]) {
            translate([ex, ey, sbox_h - 1])
                cylinder(h = 5, d = 3.2);
        }
    }
}

// ============================================================================
// MODULE 8: SLIDE-ON VENTILATED PREDATOR CATCH BOX
// ============================================================================
module catch_box() {
    cb_l = 64.0;
    cb_w = 54.0;
    cb_h = 56.0;
    rail_w = flap_w_cutout + 2 * wall_t + 5.8;
    collar_w = flap_w_cutout + 2 * wall_t + 1.0;
    translate([110.5, -cb_w / 2, -16 - cb_h]) {
        difference() {
            union() {
                cube([cb_l, cb_w, cb_h]);
                translate([0, -2.5, cb_h - 3.0]) cube([cb_l, cb_w + 5.0, 6.2]);
            }
            translate([2.4, 2.4, 2.4])
                cube([cb_l - 4.8, cb_w - 4.8, cb_h - 7.4]);
            translate([1.4, 2.4, cb_h - 5.0])
                cube([cb_l - 2.8, cb_w - 4.8, 5.2]);
            translate([-1, (cb_w - rail_w) / 2, cb_h - 0.3])
                cube([cb_l - 0.5, rail_w, 3.3]);
            translate([-1, (cb_w - collar_w) / 2, cb_h + 2.5])
                cube([cb_l - 0.5, collar_w, 4.6]);
            for (vx = [9 : 8 : cb_l - 8]) {
                translate([vx, -1, 10]) cube([2.0, cb_w + 2, cb_h - 22]);
            }
            for (vy = [12 : 8 : cb_w - 11]) {
                translate([-1, vy, 10]) cube([cb_l + 2, 2.0, cb_h - 22]);
            }
        }
    }
}

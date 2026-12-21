// ============================================================================
// ApisSentry v2: 200mm Optical Flight Tunnel + Flip-Up Ceiling-Sealing Gate (\)
//                + Side Electronics Box + One-Way V-Funnel Baffle
// Units: Millimeters (mm)
// Author: Parth Rakshit (Grade 7, Cope Middle School — SIMSEF JR-ROBO-094)
// ============================================================================
// Engineering Iteration v1 -> v2:
//   v1 used a downward-dropping floor flap, which left the 44x26 mm upper airway
//   open for flying wasps/hornets. v2 hinges the 50x38 mm floor flap at its
//   REAR edge and flips it UP 31.3 degrees (\) against a ceiling stop lip—
//   sealing 100% of the tunnel floor-to-ceiling while uncovering the floor
//   chute and deflecting flying predators downward through a one-way V-funnel!
// ============================================================================

// Options: "all_exploded", "tunnel_body", "camera_lid", "diffuser_ring",
//          "flip_up_gate", "one_way_funnel"
part = "all_exploded";

$fn = 72;

// --- Core Tunnel Dimensions (200 mm total -> 80 mm camera-to-gate runway) ---
tunnel_len      = 200.0;  // Total tunnel length (fits standard 220x220 mm bed)
tunnel_w_in     = 44.0;   // Internal flight channel width
tunnel_h_in     = 26.0;   // Internal flight channel height
wall_t          = 3.0;
floor_t         = 3.0;

tunnel_w_out    = tunnel_w_in + 2 * wall_t;         // 50.0 mm
tunnel_h_out    = floor_t + tunnel_h_in + wall_t;   // 32.0 mm

// --- 1. Optical Sensing Zone (45 mm Focal Height) ---
sense_x         = 40.0;   // Camera center 40 mm from entrance
focal_height    = 45.0;   // Lens height above tunnel floor
dome_id         = 51.0;
dome_od         = dome_id + 2 * wall_t;             // 57.0 mm
aperture_d      = 42.0;

// --- Arduino Nicla Vision PCB ---
nicla_size      = 23.4;
nicla_hole_span = 19.0;
lens_hole_d     = 14.0;

// --- 2. Downstream Flip-Up Diverter Gate (\, 80 mm runway from camera!) ---
//   sqrt(50^2 - 26^2) = 42.7 mm horizontal span at 31.3 deg upward ceiling seal
flap_x_start    = 120.0;  // Front edge when lying flat on floor
flap_x_end      = 170.0;  // Rear hinge end (near hive exit)
flap_len        = flap_x_end - flap_x_start;        // 50.0 mm
flap_w_cutout   = 38.0;
flap_t          = 1.5;
pivot_x         = flap_x_end - 1.5;                 // 168.5 mm rear floor hinge
pivot_z         = floor_t - flap_t / 2;             // 2.25 mm
pin_d           = 2.0;    // 2.0 mm stainless steel hinge axle

// ============================================================================
// PART SELECTOR
// ============================================================================
if (part == "all_exploded") {
    color("WhiteSmoke")  tunnel_body();
    color("SeaGreen")    translate([0, 0, 26]) camera_lid();
    color("LightYellow") translate([0, 0, 12]) diffuser_ring();
    // Show gate flipped UP 31.3 deg (\) in preview!
    color("Crimson")
        translate([pivot_x, 0, pivot_z])
            rotate([0, 31.3, 0])
                translate([-pivot_x, 0, -pivot_z])
                    flip_up_gate();
    color("LightSkyBlue", 0.75) translate([0, 0, -24]) one_way_funnel();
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
}

// ============================================================================
// MODULE 1: 200mm OPTICAL TUNNEL + CEILING STOP LIP + SIDE ELECTRONICS MOUNT
// ============================================================================
module tunnel_body() {
    difference() {
        union() {
            // Main tunnel shell
            translate([0, -tunnel_w_out / 2, 0])
                cube([tunnel_len, tunnel_w_out, tunnel_h_out]);

            // Optical chimney
            translate([sense_x, 0, floor_t])
                cylinder(h = focal_height, d = dome_od);

            // Under-floor drop chute collar (holds one-way V-funnel & catch box)
            translate([flap_x_start - 3, -(flap_w_cutout / 2 + wall_t), -18])
                cube([flap_len + 6, flap_w_cutout + 2 * wall_t, 18 + floor_t]);

            // Rear solenoid bracket (pulls bottom lever horn backward to flip gate UP)
            translate([pivot_x + 4, -10, -16])
                cube([24, 20, 16 + floor_t]);

            // Hive front wall & landing-board mounting flanges
            translate([tunnel_len - wall_t, -(tunnel_w_out / 2 + 12), -8])
                cube([wall_t, tunnel_w_out + 24, tunnel_h_out + 18]);
        }

        // A. Flight channel
        translate([-1, -tunnel_w_in / 2, floor_t])
            cube([tunnel_len + 2, tunnel_w_in, tunnel_h_in]);

        // B. LED ring pocket & camera aperture
        translate([sense_x, 0, floor_t + tunnel_h_in])
            cylinder(h = focal_height - tunnel_h_in + 1, d = dome_id);
        translate([sense_x, 0, floor_t + tunnel_h_in - 2])
            cylinder(h = 6, d = aperture_d);

        // C. Floor chute opening under Flip-Up Gate
        translate([flap_x_start, -flap_w_cutout / 2, -20])
            cube([flap_len, flap_w_cutout, 20 + floor_t + 0.5]);

        // D. Clearance slot behind hinge for downward solenoid pull-lever horn
        translate([pivot_x - 3, -4.5, -18])
            cube([10, 9.0, 18 + floor_t + 1]);

        // E. Rear floor hinge pin holes (2.3 mm for 2.0 mm steel rod)
        translate([pivot_x, 0, pivot_z])
            rotate([90, 0, 0])
                cylinder(h = tunnel_w_out + 30, d = pin_d + 0.3, center = true);

        // F. Solenoid M3 mounting holes
        for (dx = [7, 19]) {
            translate([pivot_x + 4 + dx, 0, -18])
                cylinder(h = 22, d = 3.2);
        }

        // G. Four 4.2 mm beehive mounting flange screw holes
        for (side = [-1, 1], hz = [6, tunnel_h_out + 2]) {
            translate([tunnel_len - wall_t - 1, side * (tunnel_w_out / 2 + 6), hz])
                rotate([0, 90, 0])
                    cylinder(h = wall_t + 2, d = 4.2);
        }
    }

    // Floor rest lip at front edge (supports gate flat at 0 deg when bees walk over)
    translate([flap_x_start, -flap_w_cutout / 2, 0])
        cube([2.2, flap_w_cutout, floor_t - flap_t - 0.15]);

    // Ceiling seal stop lip (stops upward-flipping gate at 31.3 deg \, sealing ceiling!)
    // At 31.3 deg, front tip reaches x = pivot_x - 48.5*cos(31.3) = 168.5 - 41.4 = 127.1 mm
    translate([125.0, -tunnel_w_in / 2, floor_t + tunnel_h_in - 2.2])
        cube([3.0, tunnel_w_in, 2.2]);
}

// ============================================================================
// MODULE 2: NICLA VISION TOP LID
// ============================================================================
module camera_lid() {
    lid_z = floor_t + focal_height;
    translate([sense_x, 0, lid_z]) {
        difference() {
            union() {
                cylinder(h = 4.5, d = dome_od);
                translate([0, 0, -3.0]) cylinder(h = 3.0, d = dome_id - 0.5);
            }
            translate([0, 0, -4]) cylinder(h = 10, d = lens_hole_d);
            translate([-nicla_size / 2, -nicla_size / 2, 2.0])
                cube([nicla_size, nicla_size, 3.5]);
            translate([nicla_size / 2 - 2, -6.0, 1.5]) cube([20, 12.0, 5.0]);
            for (sx = [-1, 1], sy = [-1, 1]) {
                translate([sx * nicla_hole_span / 2, sy * nicla_hole_span / 2, -2])
                    cylinder(h = 6, d = 1.8);
            }
        }
    }
}

// ============================================================================
// MODULE 3: TRANSLUCENT LED DIFFUSER RING
// ============================================================================
module diffuser_ring() {
    translate([sense_x, 0, floor_t + tunnel_h_in + 0.2]) {
        difference() {
            cylinder(h = 1.2, d = dome_id - 0.6);
            translate([0, 0, -1]) cylinder(h = 3.2, d = 36.0);
        }
    }
}

// ============================================================================
// MODULE 4: FLIP-UP CEILING-SEALING DIVERTER GATE (\) + BOTTOM LEVER HORN
// ============================================================================
module flip_up_gate() {
    flap_w = flap_w_cutout - 0.8;

    difference() {
        union() {
            // Main flat plate (lies flush in floor when OFF; flips UP 31.3 deg when ON)
            translate([flap_x_start + 0.4, -flap_w / 2, floor_t - flap_t])
                cube([flap_len - 0.4, flap_w, flap_t]);

            // Rear floor pivot barrel
            translate([pivot_x, 0, pivot_z])
                rotate([90, 0, 0])
                    cylinder(h = flap_w, d = 4.2, center = true);

            // Downward lever horn beneath rear hinge:
            // Pulling this horn BACKWARD (+X) pivots the front of the gate UPWARD!
            translate([pivot_x - 2.0, -3.5, pivot_z - 11.5])
                cube([4.5, 7.0, 11.5]);
        }

        // 2.0 mm steel hinge pin bore
        translate([pivot_x, 0, pivot_z])
            rotate([90, 0, 0])
                cylinder(h = flap_w + 4, d = pin_d + 0.25, center = true);

        // 1.8 mm linkage wire hole in bottom lever horn (connects to 5V solenoid plunger)
        translate([pivot_x + 0.2, 0, pivot_z - 9.0])
            rotate([90, 0, 0])
                cylinder(h = 12, d = 1.8, center = true);

        // Tiny 1.5 mm center thread V-notch at front tip for benchtop fishing line
        translate([flap_x_start - 0.5, -0.75, floor_t - flap_t - 0.5])
            cube([4.0, 1.5, flap_t + 1.0]);
    }
}

// ============================================================================
// MODULE 5: ONE-WAY V-FUNNEL BAFFLE (SNAPS INTO DROP CHUTE TOP OF CATCH BOX)
// ============================================================================
module one_way_funnel() {
    // Wide 50x38 mm top rim tapering down to a narrow 34x14 mm slot 16 mm inside box
    // Hornets slide/drop straight in, but cannot fly back out around the overhanging cone!
    cx = (flap_x_start + flap_x_end) / 2;
    translate([cx, 0, -18]) {
        difference() {
            hull() {
                translate([0, 0, -0.5])
                    cube([flap_len + 4, flap_w_cutout + 4, 1.0], center = true);
                translate([0, 0, -15.5])
                    cube([34.0, 16.0, 1.0], center = true);
            }
            hull() {
                translate([0, 0, 0.5])
                    cube([flap_len - 1, flap_w_cutout - 1, 1.0], center = true);
                translate([0, 0, -16.5])
                    cube([31.0, 13.0, 1.0], center = true);
            }
        }
    }
}

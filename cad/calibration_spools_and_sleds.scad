// ============================================================================
// ApisSentry Test Track Hardware: 32mm & 64mm Calibration Spools + Specimen Sleds
// Fits: Standard 3V-6V TT Gear Motor (double-flat shaft) & 44mm ApisSentry Tunnel
// Print Material: White PLA (matches white tunnel floor for overhead AI camera)
// Author: Parth Rakshit (ApisSentry - Cope Middle School)
// ============================================================================

// Select what to render: "all", "spool_32", "spool_64", or "sleds"
part_to_render = "all"; // ["all", "spool_32", "spool_64", "sleds"]

$fn = 96;
eps = 0.05; // Boolean overlap margin to ensure manifold STL geometry

// --- TT Gear Motor Output Shaft Dimensions (includes +0.15mm FDM fit tolerance) ---
shaft_dia        = 5.60;
shaft_flat_width = 3.85;
hub_outer_dia    = 14.0;

// --- Calibration Spool Parameters ---
spool_groove_h   = 9.0;
flange_rim_add   = 8.0;
flange_thick     = 1.6;
chamfer_h        = 3.6;

// --- Specimen Sled Parameters ---
sled_w           = 10.0;
sled_l           = 15.0;
sled_h           = 1.0;
tow_hole_dia     = 1.8;

module tt_motor_shaft_bore(h) {
    intersection() {
        cylinder(h = h, d = shaft_dia, center = false);
        translate([-shaft_flat_width / 2, -shaft_dia, 0])
            cube([shaft_flat_width, shaft_dia * 2, h]);
    }
}

// Calibration Spool (32mm = ~10cm/rev, 64mm = ~20cm/rev)
module calibration_spool(drum_d) {
    flange_d = drum_d + flange_rim_add;
    total_h  = flange_thick + spool_groove_h + chamfer_h + flange_thick;

    difference() {
        union() {
            cylinder(h = flange_thick, d = flange_d);
            translate([0, 0, flange_thick - eps])
                cylinder(h = spool_groove_h + 2 * eps, d = drum_d);
            translate([0, 0, flange_thick + spool_groove_h])
                cylinder(h = chamfer_h, d1 = drum_d, d2 = flange_d);
            translate([0, 0, flange_thick + spool_groove_h + chamfer_h - eps])
                cylinder(h = flange_thick + eps, d = flange_d);
            cylinder(h = total_h, d = hub_outer_dia);
        }
        translate([0, 0, -eps])
            tt_motor_shaft_bore(total_h + 2 * eps);
        translate([drum_d / 2 + 1.8, 0, -eps])
            cylinder(h = flange_thick + 2 * eps, d = 1.8);
        translate([0, 0, flange_thick + spool_groove_h / 2])
            rotate([0, 90, 0])
                cylinder(h = hub_outer_dia / 2 + eps, d = 2.5);
    }
}

// Low-profile specimen sled with ski tip & blind-trial ID notches
// species_id: 1 = Honeybee, 2 = Yellowjacket, 3 = Paper Wasp, 4 = Hornet
module specimen_sled(species_id = 1) {
    difference() {
        translate([-sled_w / 2, -sled_l / 2, 0])
            cube([sled_w, sled_l, sled_h]);

        translate([-sled_w / 2 - eps, sled_l / 2 - 2.4, -eps])
            rotate([22, 0, 0])
                translate([0, 0, -2.0])
                    cube([sled_w + 2 * eps, 4.0, 2.0]);

        translate([0, sled_l / 2 - 2.6, -eps])
            cylinder(h = sled_h + 2 * eps, d = tow_hole_dia);

        translate([0, -1.2, sled_h - 0.3])
            cylinder(h = 0.5, d = 3.2);

        for (i = [0 : species_id - 1]) {
            x_offset = -((species_id - 1) * 1.8) / 2 + i * 1.8;
            translate([x_offset - 0.4, -sled_l / 2 - eps, -eps])
                cube([0.8, 1.1, sled_h + 2 * eps]);
        }
    }
}

// BUILD PLATE LAYOUT
if (part_to_render == "spool_32") {
    calibration_spool(32.0);
} else if (part_to_render == "spool_64") {
    calibration_spool(64.0);
} else if (part_to_render == "sleds") {
    for (s = [1 : 4]) {
        translate([(s - 2.5) * 15, 0, 0])
            specimen_sled(s);
    }
} else {
    translate([-32, 18, 0])
        calibration_spool(32.0);
    translate([30, 18, 0])
        calibration_spool(64.0);
    for (s = [1 : 4]) {
        translate([(s - 2.5) * 16, -34, 0])
            specimen_sled(s);
    }
}

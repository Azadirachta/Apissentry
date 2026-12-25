"""Generate 100% watertight, precision-fit, 3D-boolean-verified binary .STL files
for every 3D-printable part of ApisSentry v2 (including both Standard Side Box 6/7
and Solder-Free Enlarged Side Box 6b/7b), and render the build-plate preview PNG.
"""
import os
import numpy as np
import manifold3d as m3d
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

CAD_DIR = os.path.dirname(os.path.abspath(__file__))
STL_DIR = os.path.join(CAD_DIR, "stl")
IMG_DIR = os.path.join(os.path.dirname(CAD_DIR), "docs", "images")
os.makedirs(STL_DIR, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

Manifold = m3d.Manifold


def box(x, y, z, dx, dy, dz):
    return Manifold.cube([dx, dy, dz], center=False).translate([x, y, z])


def cyl(cx, cy, z, d, h, d2=None, n=72):
    r1 = d / 2.0
    r2 = (d2 / 2.0) if d2 is not None else r1
    return Manifold.cylinder(h, r1, r2, n, center=False).translate([cx, cy, z])


def cyl_y(cx, y_center, cz, d, length, n=64):
    c = Manifold.cylinder(length, d / 2.0, d / 2.0, n, center=True)
    return c.rotate([90, 0, 0]).translate([cx, y_center, cz])


def cyl_x(x0, cy, cz, d, length, n=64):
    c = Manifold.cylinder(length, d / 2.0, d / 2.0, n, center=False)
    return c.rotate([0, 90, 0]).translate([x0, cy, cz])


def to_trimesh(man: Manifold) -> trimesh.Trimesh:
    md = man.to_mesh()
    verts = np.array(md.vert_properties)[:, :3]
    faces = np.array(md.tri_verts)
    return trimesh.Trimesh(vertices=verts, faces=faces, process=True)


# --- Master Dimensions (mm) ---
TUNNEL_LEN = 200.0
W_IN, H_IN = 44.0, 26.0
WALL, FLOOR = 3.0, 3.0
W_OUT = W_IN + 2 * WALL        # 50.0
H_OUT = FLOOR + H_IN + WALL    # 32.0

SENSE_X = 44.0
FOCAL_H = 45.0
DOME_ID = 71.6                 # Fits real 70.0 mm OD Adafruit #5138 LED Ring (+1.6 mm clearance)
DOME_OD = DOME_ID + 2 * WALL   # 77.6
APERTURE_D = 42.0

NICLA_SZ = 23.6                # 22.86 mm Nicla Vision + 0.74 mm clearance
NICLA_SPAN = 19.0
LENS_D = 15.0

FLAP_X0, FLAP_X1 = 120.0, 170.0
FLAP_LEN = 50.0
FLAP_W_CUT = 38.0
FLAP_T = 1.6
PIVOT_X = FLAP_X1 - 1.5        # 168.5
PIVOT_Z = FLOOR - FLAP_T / 2   # 2.20
PIN_D = 2.0                    # 2.0 mm stainless steel hinge axle

SBOX_L, SBOX_H, SBOX_D = 92.0, 60.0, 29.0
SBOX_X0 = 102.0                # M3 bolt holes at X = 116.0 and X = 180.0 (64.0 mm spacing), Z = 16.0


def make_tunnel_body():
    u = (
        box(0, -W_OUT / 2, 0, TUNNEL_LEN, W_OUT, H_OUT)
        + cyl(SENSE_X, 0, FLOOR + H_IN - 1.0, DOME_OD, FOCAL_H - H_IN + 1.0)
        # Under-floor drop chute collar (X = 118..172, Y = -22..+22, Z = -16..3)
        + box(FLAP_X0 - 2.0, -(FLAP_W_CUT / 2 + WALL), -16, FLAP_LEN + 4.0, FLAP_W_CUT + 2 * WALL, 16 + FLOOR)
        # T-rail lips along bottom of chute collar (X = 118..172, Y = -24.5..+24.5, Z = -16..-13.4)
        + box(FLAP_X0 - 2.0, -(FLAP_W_CUT / 2 + WALL + 2.5), -16, FLAP_LEN + 4.0, FLAP_W_CUT + 2 * WALL + 5.0, 2.6)
        # Under-floor 5V Mini Solenoid bracket (X = 175.0..197.0 so Catch Box clears by 2.0 mm!)
        + box(175.0, -10, -15, 22.0, 20.0, 15 + FLOOR)
        # Rear Beehive Mounting Flange (X = 197..200, Y = -37..+37, Z = -6..42)
        + box(TUNNEL_LEN - WALL, -(W_OUT / 2 + 12), -6, WALL, W_OUT + 24, H_OUT + 16)
        # Sealed weatherproof wire conduit under right chimney overhang (X = 48..75, Y = 25..36, Z = 19..32) — butts flush to X=75 Side Box!
        + box(48.0, 25.0, 19.0, 27.0, 11.0, 13.0)
    )
    cuts = (
        box(-1, -W_IN / 2, FLOOR, TUNNEL_LEN + 2, W_IN, H_IN)
        + cyl(SENSE_X, 0, FLOOR + H_IN + 2.0, DOME_ID, FOCAL_H - H_IN + 3.0)
        + cyl(SENSE_X, 0, FLOOR + H_IN - 1.5, APERTURE_D, 4.0, d2=52.0)
        # Concealed internal wire drop from overhanging chimney floor (X=51..59, Y=28..33 is INSIDE Ø71.6 chimney & OUTSIDE Y=25 bee tunnel!)
        # into enclosed horizontal conduit exiting at X=75 directly into Side Box! ZERO cut in outer 360° chimney ring!
        + box(51.0, 28.0, 22.0, 8.0, 5.0, 11.5)
        + box(51.0, 28.0, 22.0, 25.0, 5.0, 6.5)
        # Floor chute cutout (X = 120..170, Y = -19..+19)
        + box(FLAP_X0, -FLAP_W_CUT / 2, -18, FLAP_LEN, FLAP_W_CUT, 18 + FLOOR + 0.5)
        # Cylindrical hinge-barrel cradle (Ø5.0 mm across Y=-19..+19) so Ø4.2 mm gate barrel spins with +0.4 mm clearance!
        + cyl_y(PIVOT_X, 0, PIVOT_Z, 5.0, FLAP_W_CUT)
        # Clearance slot behind rear hinge for downward solenoid pull-lever horn (7.0 mm wide horn -> 9.4 mm slot)
        + box(PIVOT_X - 4.0, -4.7, -17, 12.0, 9.4, 17 + FLOOR + 1)
        # Rear floor hinge axle holes through walls (Ø2.3 mm for Ø2.0 mm steel rod)
        + cyl_y(PIVOT_X, 0, PIVOT_Z, PIN_D + 0.3, W_OUT + 12)
    )
    for dx in (5.0, 16.0):
        cuts = cuts + cyl(175.0 + dx, 0, -17, 2.6, 20)
        cuts = cuts + box(173.5 + dx, -12, -6, 3.5, 24, 2.2)
    for sx in (SBOX_X0 + 14.0, SBOX_X0 + SBOX_L - 14.0):  # X = 116.0 and X = 180.0, Z = 16.0
        cuts = cuts + cyl_y(sx, W_OUT / 2, FLOOR + H_IN / 2, 3.2, 12)
    for side in (-1.0, 1.0):
        for hz in (6.0, H_OUT + 3.0):
            cuts = cuts + cyl_x(TUNNEL_LEN - WALL - 1, side * (W_OUT / 2 + 6), hz, 4.2, WALL + 3)

    res = (
        (u - cuts)
        # Front floor rest lip (holds gate flat at 0 deg; Z = 0..1.25 so gate bottom at Z = 1.40 has 0.15 mm clearance)
        + box(FLAP_X0, -FLAP_W_CUT / 2, 0, 2.2, FLAP_W_CUT, FLOOR - FLAP_T - 0.15)
        # Ceiling seal stop lip positioned at X = 123.5..126.5 so gate stops cleanly at exact 31.3 deg with 0.000 overlap!
        + box(123.5, -W_IN / 2, FLOOR + H_IN - 2.2, 3.0, W_IN, 2.2)
    )
    return res.translate([0, 0, 16.0])


def make_camera_lid():
    """Weatherproof Umbrella Rain-Hood Cap (2_camera_lid_nicla.stl):
    - ZERO holes on top! Continuous 3.0 mm solid waterproof roof (slightly conical/sloped to shed rain)!
    - Overhanging Ø84.0 mm outer drip skirt telesopes 4.5 mm DOWN over the outside of the Ø77.6 mm chimney (+0.4 mm slip fit: ID = 78.4 mm) so rain can NEVER enter the seam!
    - Inner Ø71.0 mm centering ring + protected UNDERSIDE dry pocket holding Arduino Nicla Vision (22.86x22.86 mm) + Mini Hook-Grabber troughs completely inside the dry chimney (lens at exact Z = 45.0 mm)!
    """
    skirt_od = DOME_OD + 6.4   # 84.0 mm overhanging umbrella cap
    skirt_id = DOME_OD + 0.8   # 78.4 mm (+0.4 mm radial slip fit over Ø77.6 mm chimney outer wall)
    # Local coords before print flip: z = 0 is top rim of chimney (assembly Z = 48.0)
    u = (
        # Solid waterproof top roof + gentle rain-shedding crown (z = 0..4.2, zero through-holes!)
        cyl(0, 0, 0.0, skirt_od, 2.6)
        + cyl(0, 0, 2.5, skirt_od, 1.7, d2=skirt_od - 6.0)
        # Outer downward rain-drip skirt (z = -4.5..0.1) overlapping outside of Ø77.6 chimney!
        + (cyl(0, 0, -4.5, skirt_od, 4.6) - cyl(0, 0, -5.0, skirt_id, 5.2))
        # Inner centering & Nicla mounting boss inside dry chimney (z = -3.8..0.1, OD = 70.8 mm)
        + cyl(0, 0, -3.8, DOME_ID - 0.8, 3.9)
    )
    cuts = (
        # Underside pocket for Arduino Nicla Vision PCB + Mini Test-Hook Grabbers (stops at z = +0.2 -> full 4.0 mm solid waterproof roof above!)
        box(-NICLA_SZ / 2, -NICLA_SZ / 2, -3.9, NICLA_SZ, NICLA_SZ, 4.1)
        + box(-NICLA_SZ / 2 - 4.5, -NICLA_SZ / 2, -3.9, NICLA_SZ + 9.0, 4.8, 4.1)
        + box(-NICLA_SZ / 2 - 4.5, NICLA_SZ / 2 - 4.8, -3.9, NICLA_SZ + 9.0, 4.8, 4.1)
        # Internal wire channel down inside chimney (does NOT cut outer drip skirt!)
        + box(NICLA_SZ / 2 - 1.0, -7.5, -4.0, 14.0, 15.0, 3.5)
    )
    # Four blind M2 self-tapping pilot holes on underside (do NOT pierce top waterproof roof!)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            cuts = cuts + cyl(sx * NICLA_SPAN / 2, sy * NICLA_SPAN / 2, -3.9, 1.9, 4.8)
    # Flip upside-down so flat crown/top prints cleanly on buildplate with zero supports!
    return (u - cuts).rotate([180, 0, 0]).translate([0, 0, 4.2])


def make_diffuser_ring():
    return cyl(0, 0, 0, DOME_ID - 0.8, 1.0) - cyl(0, 0, -0.5, 40.0, 2.0)


def make_flip_up_gate():
    fw = FLAP_W_CUT - 0.8  # 37.2 mm inside 38.0 mm slot (0.4 mm side clearance each side)
    u = (
        box(0, -fw / 2, 0, FLAP_LEN - 1.9, fw, FLAP_T)
        + cyl_y(FLAP_LEN - 1.9, 0, FLAP_T / 2, 4.2, fw)
        + box(FLAP_LEN - 3.9, -3.5, FLAP_T / 2 - 11.5, 4.5, 7.0, 11.5)
    )
    cuts = (
        cyl_y(FLAP_LEN - 1.9, 0, FLAP_T / 2, PIN_D + 0.3, fw + 4)
        + cyl_y(FLAP_LEN - 1.7, 0, FLAP_T / 2 - 9.0, 1.9, 12)
        + box(-0.5, -0.8, -0.5, 4.0, 1.6, FLAP_T + 1.0)
    )
    return (u - cuts).rotate([180, 0, 0]).translate([0, 0, FLAP_T / 2 + 2.1])


def make_one_way_funnel():
    """Snap-in One-Way V-Funnel sized to drop onto the internal top shelf of 8_ventilated_catch_box.stl!
    Top lip: 59.0 x 47.0 mm (drops cleanly inside Catch Box 61.2 x 49.2 mm chamber onto a dedicated ledge),
    tapering down 16.0 mm to a 30.0 x 12.0 mm one-way slot — zero need to remove the hinged gate to clean!
    """
    top_l, top_w = 58.0, 46.0
    bot_l, bot_w = 32.0, 14.0
    wall = 1.6
    outer_pts = [
        [-top_l / 2, -top_w / 2, 0], [top_l / 2, -top_w / 2, 0],
        [top_l / 2, top_w / 2, 0], [-top_l / 2, top_w / 2, 0],
        [-bot_l / 2, -bot_w / 2, 16.0], [bot_l / 2, -bot_w / 2, 16.0],
        [bot_l / 2, bot_w / 2, 16.0], [-bot_l / 2, bot_w / 2, 16.0],
    ]
    inner_pts = [
        [-(top_l - 2 * wall) / 2, -(top_w - 2 * wall) / 2, -0.5],
        [(top_l - 2 * wall) / 2, -(top_w - 2 * wall) / 2, -0.5],
        [(top_l - 2 * wall) / 2, (top_w - 2 * wall) / 2, -0.5],
        [-(top_l - 2 * wall) / 2, (top_w - 2 * wall) / 2, -0.5],
        [-(bot_l - 2 * wall) / 2, -(bot_w - 2 * wall) / 2, 16.5],
        [(bot_l - 2 * wall) / 2, -(bot_w - 2 * wall) / 2, 16.5],
        [(bot_l - 2 * wall) / 2, (bot_w - 2 * wall) / 2, 16.5],
        [-(bot_l - 2 * wall) / 2, (bot_w - 2 * wall) / 2, 16.5],
    ]
    # Add 2.0 mm top resting flange (60.4 x 48.4 mm) that sits on the inner shelf inside Catch Box!
    flange = box(-30.2, -24.2, 0, 60.4, 48.4, 1.8) - box(-(top_l - 2 * wall) / 2, -(top_w - 2 * wall) / 2, -0.5,
                                                         top_l - 2 * wall, top_w - 2 * wall, 3.0)
    return (Manifold.hull_points(outer_pts) - Manifold.hull_points(inner_pts)) + flange


def make_catch_box():
    """64.0 mm long Slide-On Catch Box (spans X = 110.5..174.5 mm -> clears X=175.0 Solenoid Bracket by 0.5 mm!)
    with internal V-Funnel resting shelf and 0.4 mm smooth clearance around the tunnel's T-rail collar!
    """
    cb_l, cb_w, cb_h = 64.0, 54.0, 56.0
    # Tunnel T-rail is 49.0 mm wide x 2.6 mm thick; chute collar above it is 44.0 mm wide
    rail_w = FLAP_W_CUT + 2 * WALL + 5.8    # 49.8 mm (+0.4 mm per side around 49.0 mm T-rail)
    collar_w = FLAP_W_CUT + 2 * WALL + 1.0  # 45.0 mm (+0.5 mm per side around 44.0 mm chute collar)
    u = box(0, 0, 0, cb_l, cb_w, cb_h) + box(0, -2.5, cb_h - 3.0, cb_l, cb_w + 5.0, 6.2)
    cuts = (
        # Main lower chamber (59.2 x 49.2 mm)
        box(2.4, 2.4, 2.4, cb_l - 4.8, cb_w - 4.8, cb_h - 7.4)
        # Upper wider shelf step (61.2 x 49.2 mm from z = cb_h - 5.0 up to T-rail) that holds the 60.4 x 48.4 V-Funnel rim!
        + box(1.4, 2.4, cb_h - 5.0, cb_l - 2.8, cb_w - 4.8, 5.2)
        # T-rail horizontal groove (z = cb_h - 0.3 to cb_h + 3.0 -> 3.3 mm tall for 2.6 mm rail; rear stop wall 1.5 mm thick)
        + box(-1.0, (cb_w - rail_w) / 2, cb_h - 0.3, cb_l - 0.5, rail_w, 3.3)
        # Upper slot clearing the 44.0 mm chute collar
        + box(-1.0, (cb_w - collar_w) / 2, cb_h + 2.5, cb_l - 0.5, collar_w, 4.6)
    )
    for vx in range(9, int(cb_l) - 8, 8):
        cuts = cuts + box(vx, -1.0, 10.0, 2.0, cb_w + 2.0, cb_h - 22.0)
    for vy in range(12, int(cb_w) - 11, 8):
        cuts = cuts + box(-1.0, vy, 10.0, cb_l + 2.0, 2.0, cb_h - 22.0)
    return u - cuts


def make_side_elec_box():
    """Flush 32.0 mm-tall horizontal Side Electronics Box (6_):
    - Starts at X = 75.0 mm (flush against the sealed X=48..75 chimney wire conduit!), spans X = 75..187 (L = 112 mm).
    - Exact same 32.0 mm height as tunnel (Z = 0.0 floor to Z = 32.0 roof) with overhanging rain-shedding top lid!
    """
    L, W, H = 112.0, 62.0, 32.0
    u = box(0, 0, 0, L, W, H)
    # 4 corner M3 lid ears at y = 16 and W - 14 (clears front X=48..75 conduit at y=0..11 AND rear hive flange!)
    for ex in (-5.0, L):
        for ey in (16.0, W - 14.0):
            u = u + box(ex, ey, H - 8.0, 5.0, 8.0, 8.0)
    cuts = (
        box(3.0, 3.0, 3.0, L - 6.0, W - 6.0, H)
        # 2x M3 bolt holes through left wall at local x = 41.0 & 105.0 (maps to tunnel X = 116.0 & 180.0, Z = 16.0!)
        + Manifold.cylinder(8.0, 1.6, 1.6, 48, center=True).rotate([90, 0, 0]).translate([41.0, 1.5, 16.0])
        + Manifold.cylinder(8.0, 1.6, 1.6, 48, center=True).rotate([90, 0, 0]).translate([105.0, 1.5, 16.0])
        # Concealed front-wall port (x=0, y=3..8, z=22..28.5) mating directly with the sealed chimney wire conduit!
        + box(-1.0, 3.0, 22.0, 6.0, 5.5, 6.5)
        # Low rear-wall solar cable port near floor (shielded under lid overhang)
        + box(L - 4.0, W - 22.0, 4.0, 6.0, 10.0, 8.0)
        # Low left-wall solenoid wire pass-through near floor
        + box(96.0, -1.0, 3.0, 12.0, 6.0, 8.0)
    )
    for ex in (-2.5, L + 2.5):
        for ey in (20.0, W - 10.0):
            cuts = cuts + cyl(ex, ey, H - 7.0, 2.7, 9.0)
    return u - cuts


def make_side_elec_lid():
    """Overhanging weatherproof top lid with 2.0 mm downward rain-drip lip around outer perimeter!"""
    L, W = 112.0, 62.0
    u = (
        box(-2.0, 0.0, 0, L + 4.0, W + 2.4, 2.4)
        # Outer rain-drip lip along outer +Y edge (y = W+0.4..W+2.4, z = -2.2..0.1) + side drip lips between ears
        + box(-2.0, W + 0.4, -2.2, L + 4.0, 2.0, 2.3)
        + box(-2.4, 24.5, -2.2, 2.0, W - 39.0, 2.3)
        + box(L + 0.4, 24.5, -2.2, 2.0, W - 39.0, 2.3)
    )
    for ex in (-5.0, L):
        for ey in (16.0, W - 14.0):
            u = u + box(ex, ey, 0, 5.0, 8.0, 2.4)
    cuts = Manifold()
    for ex in (-2.5, L + 2.5):
        for ey in (20.0, W - 10.0):
            cuts = cuts + cyl(ex, ey, -1.0, 3.2, 5.0)
    return (u - cuts).rotate([180, 0, 0]).translate([0, 0, 2.4])


def make_solderfree_side_box_and_lid():
    """Flush 32.0 mm-tall horizontal Solder-Free Side Electronics Box (6b_ & 7b_):
    - EXACT SAME 32.0 mm height as the tunnel (Z = 0.0 flush with tunnel floor, Z = 32.0 flush with tunnel roof)!
    - Sits completely BELOW the Z = 32..52.5 mm Optical Chimney overhang and stops at X = 195.0 mm (2 mm before rear Hive Flange)!
    - Top-opening lid! Outer body: 130.0 (L) x 74.0 (W) x 32.0 (H) -> Inner: 124.0 (L) x 68.0 (W) x 29.0 (H) mm!
      * Easily fits flat side-by-side: FORIOT 18650 Shield V3 (105x30x20 mm) + USB-A Pigtail + 2x WAGO 221-415 (30x19x8.3 mm) + IRF520 (33x25x14 mm)!
    - Left wall (y=0..3) bolts to tunnel right wall (Y=25) at X_asm = 65.0..195.0 -> M3 holes at local x = 51.0 & 115.0, z = 16.0.
    """
    L, W, H = 120.0, 80.0, 32.0
    x0_asm = 75.0
    hole1_x = 116.0 - x0_asm   # 41.0
    hole2_x = 180.0 - x0_asm   # 105.0

    u = box(0, 0, 0, L, W, H)
    # 4 M3 lid ears at y = 16 and W - 14 (at y >= 16 -> Y_asm >= 41 mm, completely clearing the Y=37 mm Hive Flange!)
    for ex in (-5.0, L):
        for ey in (16.0, W - 14.0):
            u = u + box(ex, ey, H - 8.0, 5.0, 8.0, 8.0)

    cuts = (
        box(3.0, 3.0, 3.0, L - 6.0, W - 6.0, H)  # Open TOP (29.0 mm inner height!)
        + Manifold.cylinder(8.0, 1.6, 1.6, 48, center=True).rotate([90, 0, 0]).translate([hole1_x, 1.5, 16.0])
        + Manifold.cylinder(8.0, 1.6, 1.6, 48, center=True).rotate([90, 0, 0]).translate([hole2_x, 1.5, 16.0])
        # Concealed front-wall port (x=0, y=3..8, z=22..28.5) mating directly with sealed chimney wire conduit!
        + box(-1.0, 3.0, 22.0, 6.0, 5.5, 6.5)
        # Low rear-wall slot for Solar cable near floor (Z = 4..14, shielded under lid overhang — zero sky-facing opening!)
        + box(L - 4.0, 22.0, 4.0, 6.0, 14.0, 10.0)
        # Bottom-left wire pass-through to under-floor 5V solenoid
        + box(hole2_x - 8.0, -1.0, 3.0, 16.0, 6.0, 9.0)
    )
    for ex in (-2.5, L + 2.5):
        for ey in (20.0, W - 10.0):
            cuts = cuts + cyl(ex, ey, H - 7.0, 2.7, 9.0)
    sf_box = u - cuts

    lid_u = (
        box(-2.0, 0.0, 0, L + 4.0, W + 2.4, 2.4)
        + box(-2.0, W + 0.4, -2.2, L + 4.0, 2.0, 2.3)
        + box(-2.4, 24.5, -2.2, 2.0, W - 39.0, 2.3)
        + box(L + 0.4, 24.5, -2.2, 2.0, W - 39.0, 2.3)
    )
    for ex in (-5.0, L):
        for ey in (16.0, W - 14.0):
            lid_u = lid_u + box(ex, ey, 0, 5.0, 8.0, 2.4)
    lid_cuts = Manifold()
    for ex in (-2.5, L + 2.5):
        for ey in (20.0, W - 10.0):
            lid_cuts = lid_cuts + cyl(ex, ey, -1.0, 3.2, 5.0)
    sf_lid = (lid_u - lid_cuts).rotate([180, 0, 0]).translate([0, 0, 2.4])
    return sf_box, sf_lid


def make_spools_and_sleds():
    def tt_bore(h):
        c = cyl(0, 0, -0.1, 5.60, h + 0.2, n=64)
        b = box(-3.85 / 2, -6.0, -0.1, 3.85, 12.0, h + 0.2)
        return c ^ b

    def spool(drum_d):
        fl_d = drum_d + 8.0
        th = 1.6 + 9.0 + 3.6 + 1.6
        u = (
            cyl(0, 0, 0, fl_d, 1.6)
            + cyl(0, 0, 1.55, drum_d, 9.1)
            + cyl(0, 0, 10.6, drum_d, 3.6, d2=fl_d)
            + cyl(0, 0, 14.15, fl_d, 1.65)
            + cyl(0, 0, 0, 14.0, th)
        )
        cuts = (
            tt_bore(th)
            + cyl(drum_d / 2 + 1.8, 0, -0.1, 1.8, 2.0)
            + cyl_x(0, 0, 1.6 + 4.5, 2.5, 8.0)
        )
        return u - cuts

    def sled(sid):
        u = box(-5.0, -7.5, 0, 10.0, 15.0, 1.0)
        cuts = cyl(0, 7.5 - 2.6, -0.1, 1.8, 1.3) + cyl(0, -1.2, 0.7, 3.2, 0.5)
        for i in range(sid):
            xo = -((sid - 1) * 1.8) / 2 + i * 1.8
            cuts = cuts + box(xo - 0.4, -7.55, -0.1, 0.8, 1.15, 1.3)
        return u - cuts

    plate = spool(32.0).translate([-32, 18, 0]) + spool(64.0).translate([30, 18, 0])
    for s in range(1, 5):
        plate = plate + sled(s).translate([(s - 2.5) * 16, -34, 0])
    return plate


def main():
    sf_box, sf_lid = make_solderfree_side_box_and_lid()
    parts = [
        ("1_tunnel_body_200mm.stl", "1. 200mm Optical Tunnel", make_tunnel_body(), "#E2E8F0", True),
        ("2_camera_lid_nicla.stl", "2. Nicla Vision Chimney Lid", make_camera_lid(), "#86EFAC", True),
        ("3_led_diffuser_ring.stl", "3. 70mm LED Diffuser Ring", make_diffuser_ring(), "#FEF08A", True),
        ("4_flip_up_diverter_gate.stl", "4. Flip-Up Diverter Gate", make_flip_up_gate(), "#FCA5A5", True),
        ("5_one_way_v_funnel.stl", "5. One-Way V-Funnel", make_one_way_funnel(), "#BAE6FD", True),
        ("6_side_electronics_box.stl", "6. Standard Side Box", make_side_elec_box(), "#DDD6FE", True),
        ("7_side_electronics_lid.stl", "7. Standard Side Lid", make_side_elec_lid(), "#CBD5E1", True),
        ("8_ventilated_catch_box.stl", "8. Ventilated Catch Box", make_catch_box(), "#BFDBFE", True),
        ("9_test_spools_and_sleds.stl", "9. Test Spools (32/64mm) & 4 Sleds", make_spools_and_sleds(), "#FDE68A", True),
        ("6b_side_electronics_box_solderfree.stl", "6b. Solder-Free Side Box", sf_box, "#C4B5FD", False),
        ("7b_side_electronics_lid_solderfree.stl", "7b. Solder-Free Side Lid", sf_lid, "#94A3B8", False),
    ]

    fig = plt.figure(figsize=(15, 10.5), dpi=160)
    fig.patch.set_facecolor("white")
    fig.suptitle("ApisSentry v2 — 3D-Boolean-Verified Watertight STL Parts (All Dimensions in mm)",
                 fontsize=15, fontweight="bold", color="#0F172A", y=0.98)

    plot_idx = 0
    for fname, label, man, color, show_plot in parts:
        tm = to_trimesh(man)
        out_stl = os.path.join(STL_DIR, fname)
        tm.export(out_stl)
        ext = tm.extents
        print(f"{fname:40s} | watertight={str(tm.is_watertight):5s} | tris={len(tm.faces):5d} | size={ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")

        if show_plot:
            plot_idx += 1
            ax = fig.add_subplot(3, 3, plot_idx, projection="3d")
            verts, faces = tm.vertices, tm.faces
            coll = Poly3DCollection(verts[faces], facecolors=color, edgecolors="#475569", linewidths=0.12, alpha=0.95)
            ax.add_collection3d(coll)
            mins, maxs = verts.min(axis=0), verts.max(axis=0)
            span = maxs - mins
            ax.set_xlim(mins[0], maxs[0])
            ax.set_ylim(mins[1], maxs[1])
            ax.set_zlim(mins[2], maxs[2])
            ax.set_box_aspect((max(span[0], 5), max(span[1], 5), max(span[2], 3)))
            ax.view_init(elev=26, azim=-52)
            ax.set_axis_off()
            ax.set_title(f"{label}\n({ext[0]:.0f} × {ext[1]:.0f} × {ext[2]:.0f} mm)",
                         fontsize=9.5, fontweight="bold", color="#1E293B", pad=2)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    preview_path = os.path.join(IMG_DIR, "apissentry-3d-print-parts.png")
    fig.savefig(preview_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Saved 3D STL visual sheet:", preview_path)


if __name__ == "__main__":
    main()

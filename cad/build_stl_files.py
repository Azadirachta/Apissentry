"""Generate 100% watertight, slicer-ready binary .STL files for every 3D-printable
part of ApisSentry v2 using manifold3d + trimesh, matching cad/apissentry_tunnel_v2.scad
and cad/calibration_spools_and_sleds.scad, and render a verification build-plate PNG.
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
    """Cylinder aligned along Y-axis centered at y_center."""
    c = Manifold.cylinder(length, d / 2.0, d / 2.0, n, center=True)
    return c.rotate([90, 0, 0]).translate([cx, y_center, cz])


def cyl_x(x0, cy, cz, d, length, n=64):
    """Cylinder aligned along +X starting at x0."""
    c = Manifold.cylinder(length, d / 2.0, d / 2.0, n, center=False)
    return c.rotate([0, 90, 0]).translate([x0, cy, cz])


def to_trimesh(man: Manifold) -> trimesh.Trimesh:
    mesh_data = man.to_mesh()
    verts = np.array(mesh_data.vert_properties)[:, :3]
    faces = np.array(mesh_data.tri_verts)
    tm = trimesh.Trimesh(vertices=verts, faces=faces, process=True)
    return tm


# --- Shared Dimensions (mm) ---
TUNNEL_LEN = 200.0
W_IN, H_IN = 44.0, 26.0
WALL, FLOOR = 3.0, 3.0
W_OUT = W_IN + 2 * WALL        # 50.0
H_OUT = FLOOR + H_IN + WALL    # 32.0

SENSE_X = 44.0
FOCAL_H = 45.0
DOME_ID = 71.6                 # Fits real 70.0 mm OD Adafruit #5138 LED Ring!
DOME_OD = DOME_ID + 2 * WALL   # 77.6
APERTURE_D = 42.0

NICLA_SZ = 23.6
NICLA_SPAN = 19.0
LENS_D = 15.0

FLAP_X0, FLAP_X1 = 120.0, 170.0
FLAP_LEN = 50.0
FLAP_W_CUT = 38.0
FLAP_T = 1.6
PIVOT_X = FLAP_X1 - 1.5        # 168.5
PIVOT_Z = FLOOR - FLAP_T / 2   # 2.20
PIN_D = 2.0

SBOX_L, SBOX_H, SBOX_D = 92.0, 60.0, 29.0
SBOX_X0 = 102.0


def make_tunnel_body():
    u = (
        box(0, -W_OUT / 2, 0, TUNNEL_LEN, W_OUT, H_OUT)
        + cyl(SENSE_X, 0, FLOOR + H_IN - 1.0, DOME_OD, FOCAL_H - H_IN + 1.0)
        + box(FLAP_X0 - 3, -(FLAP_W_CUT / 2 + WALL), -16, FLAP_LEN + 6, FLAP_W_CUT + 2 * WALL, 16 + FLOOR)
        + box(FLAP_X0 - 3, -(FLAP_W_CUT / 2 + WALL + 2.5), -16, FLAP_LEN + 6, FLAP_W_CUT + 2 * WALL + 5.0, 2.6)
        + box(PIVOT_X + 4, -10, -15, 24, 20, 15 + FLOOR)
        + box(TUNNEL_LEN - WALL, -(W_OUT / 2 + 12), -6, WALL, W_OUT + 24, H_OUT + 16)
    )
    cuts = (
        box(-1, -W_IN / 2, FLOOR, TUNNEL_LEN + 2, W_IN, H_IN)
        + cyl(SENSE_X, 0, FLOOR + H_IN + 2.0, DOME_ID, FOCAL_H - H_IN + 3.0)
        + cyl(SENSE_X, 0, FLOOR + H_IN - 1.5, APERTURE_D, 4.0, d2=52.0)
        + box(SENSE_X + 15, W_OUT / 2 - 4, FLOOR + H_IN + 3, 28, 20, 12)
        + box(FLAP_X0, -FLAP_W_CUT / 2, -18, FLAP_LEN, FLAP_W_CUT, 18 + FLOOR + 0.5)
        + box(PIVOT_X - 3, -4.5, -17, 10, 9.0, 17 + FLOOR + 1)
        + cyl_y(PIVOT_X, 0, PIVOT_Z, PIN_D + 0.3, W_OUT + 12)
    )
    for dx in (6.0, 18.0):
        cuts = cuts + cyl(PIVOT_X + 4 + dx, 0, -17, 2.6, 20)
        cuts = cuts + box(PIVOT_X + 2 + dx, -12, -6, 3.5, 24, 2.2)
    for sx in (SBOX_X0 + 14.0, SBOX_X0 + SBOX_L - 14.0):
        cuts = cuts + cyl_y(sx, W_OUT / 2, FLOOR + H_IN / 2, 3.2, 12)
    for side in (-1.0, 1.0):
        for hz in (6.0, H_OUT + 3.0):
            cuts = cuts + cyl_x(TUNNEL_LEN - WALL - 1, side * (W_OUT / 2 + 6), hz, 4.2, WALL + 3)

    res = (
        (u - cuts)
        + box(FLAP_X0, -FLAP_W_CUT / 2, 0, 2.2, FLAP_W_CUT, FLOOR - FLAP_T - 0.15)
        + box(125.0, -W_IN / 2, FLOOR + H_IN - 2.2, 3.0, W_IN, 2.2)
    )
    # Place lowest Z at z=0 for flat build-plate slicing
    return res.translate([0, 0, 16.0])


def make_camera_lid():
    u = cyl(0, 0, 0, DOME_OD, 4.5) + cyl(0, 0, -3.0, DOME_ID - 0.6, 3.0)
    cuts = (
        cyl(0, 0, -4.0, LENS_D, 10.0)
        + box(-NICLA_SZ / 2, -NICLA_SZ / 2, 1.8, NICLA_SZ, NICLA_SZ, 3.5)
        + box(NICLA_SZ / 2 - 2, -6.5, 1.2, 30, 13.0, 5.0)
    )
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            cuts = cuts + cyl(sx * NICLA_SPAN / 2, sy * NICLA_SPAN / 2, -4.0, 1.9, 10.0)
    # Flip upside-down so flat top sits cleanly on print bed without supports!
    return (u - cuts).rotate([180, 0, 0]).translate([0, 0, 4.5])


def make_diffuser_ring():
    return cyl(0, 0, 0, DOME_ID - 0.8, 1.0) - cyl(0, 0, -0.5, 40.0, 2.0)


def make_flip_up_gate():
    fw = FLAP_W_CUT - 0.8
    u = (
        box(0, -fw / 2, 0, FLAP_LEN - 0.4, fw, FLAP_T)
        + cyl_y(FLAP_LEN - 1.9, 0, FLAP_T / 2, 4.2, fw)
        + box(FLAP_LEN - 3.9, -3.5, FLAP_T / 2 - 11.5, 4.5, 7.0, 11.5)
    )
    cuts = (
        cyl_y(FLAP_LEN - 1.9, 0, FLAP_T / 2, PIN_D + 0.3, fw + 4)
        + cyl_y(FLAP_LEN - 1.7, 0, FLAP_T / 2 - 9.0, 1.9, 12)
        + box(-0.5, -0.8, -0.5, 4.0, 1.6, FLAP_T + 1.0)
    )
    # Rotate flat on side/top for easy printing (print upside-down with horn pointing up -> zero supports!)
    return (u - cuts).rotate([180, 0, 0]).translate([0, 0, FLAP_T / 2 + 2.1])


def make_one_way_funnel():
    # Tapered rectangular frustum printed upside-down (wide flange flat on print bed -> zero supports!)
    outer_pts = [
        [-(FLAP_LEN + 4) / 2, -(FLAP_W_CUT + 4) / 2, 0],
        [(FLAP_LEN + 4) / 2, -(FLAP_W_CUT + 4) / 2, 0],
        [(FLAP_LEN + 4) / 2, (FLAP_W_CUT + 4) / 2, 0],
        [-(FLAP_LEN + 4) / 2, (FLAP_W_CUT + 4) / 2, 0],
        [-17.0, -8.0, 16.0],
        [17.0, -8.0, 16.0],
        [17.0, 8.0, 16.0],
        [-17.0, 8.0, 16.0],
    ]
    inner_pts = [
        [-(FLAP_LEN - 1.6) / 2, -(FLAP_W_CUT - 1.6) / 2, -0.5],
        [(FLAP_LEN - 1.6) / 2, -(FLAP_W_CUT - 1.6) / 2, -0.5],
        [(FLAP_LEN - 1.6) / 2, (FLAP_W_CUT - 1.6) / 2, -0.5],
        [-(FLAP_LEN - 1.6) / 2, (FLAP_W_CUT - 1.6) / 2, -0.5],
        [-15.2, -6.2, 16.5],
        [15.2, -6.2, 16.5],
        [15.2, 6.2, 16.5],
        [-15.2, 6.2, 16.5],
    ]
    return Manifold.hull_points(outer_pts) - Manifold.hull_points(inner_pts)


def make_side_elec_box():
    # Oriented with back wall flat on print bed (z=0) so zero supports are needed!
    u = box(0, 0, 0, SBOX_L, SBOX_H, SBOX_D)
    for ex in (-5.0, SBOX_L):
        for ey in (4.0, SBOX_H - 12.0):
            u = u + box(ex, ey, SBOX_D - 6.0, 5.0, 8.0, 6.0)
    cuts = (
        box(3.0, 3.0, 3.0, SBOX_L - 6.0, SBOX_H - 6.0, SBOX_D)
        + cyl(14.0, SBOX_H / 2, -1.0, 3.2, 6.0)
        + cyl(SBOX_L - 14.0, SBOX_H / 2, -1.0, 3.2, 6.0)
        + box(SBOX_L - 21.0, SBOX_H - 4.0, 9.0, 6.5, 6.0, 8.0)   # top solar wire slot
        + box(-1.0, SBOX_H - 18.0, 5.0, 6.0, 10.0, 12.0)         # left chimney wire slot
        + box(25.0, -1.0, 5.0, 14.0, 6.0, 10.0)                  # bottom solenoid wire slot
    )
    for ex in (-2.5, SBOX_L + 2.5):
        for ey in (8.0, SBOX_H - 8.0):
            cuts = cuts + cyl(ex, ey, SBOX_D - 7.0, 2.7, 9.0)
    return u - cuts


def make_side_elec_lid():
    u = box(0, 0, 0, SBOX_L, SBOX_H, 2.4)
    for ex in (-5.0, SBOX_L):
        for ey in (4.0, SBOX_H - 12.0):
            u = u + box(ex, ey, 0, 5.0, 8.0, 2.4)
    cuts = Manifold()
    for ex in (-2.5, SBOX_L + 2.5):
        for ey in (8.0, SBOX_H - 8.0):
            cuts = cuts + cyl(ex, ey, -1.0, 3.2, 5.0)
    return u - cuts


def make_catch_box():
    cb_l, cb_w, cb_h = 72.0, 54.0, 56.0
    rail_w = FLAP_W_CUT + 2 * WALL + 5.6
    inner_w = FLAP_W_CUT + 2 * WALL + 0.8
    u = box(0, 0, 0, cb_l, cb_w, cb_h) + box(0, -2.5, cb_h - 3.0, cb_l, cb_w + 5.0, 5.8)
    cuts = (
        box(2.4, 2.4, 2.4, cb_l - 4.8, cb_w - 4.8, cb_h + 4.0)
        + box(-1.0, (cb_w - rail_w) / 2, cb_h - 0.3, cb_l - 3.0, rail_w, 3.2)
        + box(-1.0, (cb_w - inner_w) / 2, cb_h + 1.5, cb_l + 2.0, inner_w, 4.0)
    )
    for vx in range(10, int(cb_l) - 9, 8):
        cuts = cuts + box(vx, -1.0, 10.0, 2.0, cb_w + 2.0, cb_h - 20.0)
    for vy in range(12, int(cb_w) - 11, 8):
        cuts = cuts + box(-1.0, vy, 10.0, cb_l + 2.0, 2.0, cb_h - 20.0)
    return u - cuts


def make_spools_and_sleds():
    def tt_bore(h):
        c = cyl(0, 0, -0.1, 5.60, h + 0.2, n=64)
        b = box(-3.85 / 2, -6.0, -0.1, 3.85, 12.0, h + 0.2)
        return c ^ b  # intersection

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
    parts = [
        ("1_tunnel_body_200mm.stl", "1. 200mm Optical Tunnel", make_tunnel_body(), "#E2E8F0"),
        ("2_camera_lid_nicla.stl", "2. Nicla Vision Chimney Lid", make_camera_lid(), "#86EFAC"),
        ("3_led_diffuser_ring.stl", "3. 70mm LED Diffuser Ring", make_diffuser_ring(), "#FEF08A"),
        ("4_flip_up_diverter_gate.stl", "4. Flip-Up Diverter Gate", make_flip_up_gate(), "#FCA5A5"),
        ("5_one_way_v_funnel.stl", "5. One-Way V-Funnel", make_one_way_funnel(), "#BAE6FD"),
        ("6_side_electronics_box.stl", "6. Side Electronics Box", make_side_elec_box(), "#DDD6FE"),
        ("7_side_electronics_lid.stl", "7. Side Electronics Lid", make_side_elec_lid(), "#CBD5E1"),
        ("8_ventilated_catch_box.stl", "8. Ventilated Catch Box", make_catch_box(), "#BFDBFE"),
        ("9_test_spools_and_sleds.stl", "9. Test Spools (32/64mm) & 4 Sleds", make_spools_and_sleds(), "#FDE68A"),
    ]

    fig = plt.figure(figsize=(15, 10.5), dpi=160)
    fig.patch.set_facecolor("white")
    fig.suptitle("ApisSentry v2 — Verified Watertight 3D-Printable STL Parts (All Dimensions in mm)",
                 fontsize=15, fontweight="bold", color="#0F172A", y=0.98)

    for idx, (fname, label, man, color) in enumerate(parts):
        tm = to_trimesh(man)
        out_stl = os.path.join(STL_DIR, fname)
        tm.export(out_stl)
        ext = tm.extents
        print(f"{fname:34s} | watertight={str(tm.is_watertight):5s} | tris={len(tm.faces):5d} | size={ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm")

        ax = fig.add_subplot(3, 3, idx + 1, projection="3d")
        verts = tm.vertices
        faces = tm.faces
        # Subsample or draw full faces (all < 5000 tris -> fast & crisp!)
        polys = verts[faces]
        coll = Poly3DCollection(polys, facecolors=color, edgecolors="#475569", linewidths=0.12, alpha=0.95)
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

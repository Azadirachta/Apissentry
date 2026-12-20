"""Render a to-scale labeled 3D assembly diagram of ApisSentry (matplotlib).
Dimensions in mm come from cad/ and the parts list. Output: docs/images/apissentry-assembly-diagram.png
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from mpl_toolkits.mplot3d import proj3d

fig = plt.figure(figsize=(16, 10), dpi=150)
ax = fig.add_subplot(111, projection="3d")


def box(x, y, z, dx, dy, dz, color, alpha=0.85, edge="k"):
    v = np.array([[x, y, z], [x+dx, y, z], [x+dx, y+dy, z], [x, y+dy, z],
                  [x, y, z+dz], [x+dx, y, z+dz], [x+dx, y+dy, z+dz], [x, y+dy, z+dz]])
    f = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 3, 7, 4]]
    ax.add_collection3d(Poly3DCollection([v[i] for i in f], facecolors=color,
                                         edgecolors=edge, linewidths=0.5, alpha=alpha))


def cyl(cx, cy, z, r, h, color, alpha=0.85, n=48, r_in=0.0):
    t = np.linspace(0, 2*np.pi, n)
    polys = []
    for i in range(n-1):
        polys.append([[cx+r*np.cos(t[i]), cy+r*np.sin(t[i]), z],
                      [cx+r*np.cos(t[i+1]), cy+r*np.sin(t[i+1]), z],
                      [cx+r*np.cos(t[i+1]), cy+r*np.sin(t[i+1]), z+h],
                      [cx+r*np.cos(t[i]), cy+r*np.sin(t[i]), z+h]])
    polys.append([[cx+r*np.cos(a), cy+r*np.sin(a), z+h] for a in t])
    ax.add_collection3d(Poly3DCollection(polys, facecolors=color, edgecolors="k",
                                         linewidths=0.2, alpha=alpha))


labels = []  # (point3d, text, text_offset_2d)

# --- Tunnel (160 x 50 x 32), flat floor at z=0, y centered on 0 ---
box(0, -25, 0, 160, 50, 3, "#d9d9d9")                  # floor
box(0, -25, 3, 160, 3, 29, "#f2f2f2", 0.35)            # side wall
box(0, 22, 3, 160, 3, 29, "#f2f2f2", 0.35)             # side wall
box(0, -25, 29, 160, 50, 3, "#f2f2f2", 0.30)           # roof
labels.append(((10, -25, 16), "White PLA flight tunnel\n160 x 50 x 32 mm (44 x 26 mm inside)", (-170, 60)))

# --- Chimney, LED ring, camera board ---
cyl(48, 0, 32, 28.5, 16, "#9ecae1")                     # chimney
labels.append(((48, 28, 40), "Optical chimney (57 mm OD)\ncamera 45 mm above floor", (150, 110)))
cyl(48, 0, 33, 25, 3, "#fff59d", 0.95)                  # LED ring
labels.append(((48, 25, 34), "5V white LED ring + diffuser\n(2-wire, always on)", (170, 40)))
box(48-11.4, -11.4, 48, 22.9, 22.9, 4.5, "#2e7d32", 0.95)  # Nicla Vision
labels.append(((48, 0, 53), "Arduino Nicla Vision\n(lens faces down, FOMO AI)", (-60, 140)))

# --- Trapdoor and solenoid ---
box(75, -19, 2, 50, 38, 1.5, "#e53935", 0.95)
labels.append(((100, 0, 3.5), "Trapdoor flap 50 x 38 mm\n2 mm steel hinge pin", (30, -170)))
box(75-3, -25-3, -16, 56, 56, 16, "#bdbdbd", 0.45)
labels.append(((103, -25, -8), "Drop chute to\npredator catch box", (-90, -120)))
box(79, 24, -10, 24, 15, 22, "#ffb74d", 0.9)
labels.append(((91, 39, 8), "5V push-pull solenoid\n(M3 bracket + wire link)", (150, -90)))

# --- Electronics on the side / base ---
box(110, 42, -6, 30, 22, 10, "#7e57c2", 0.95)
labels.append(((125, 53, 4), "IRF520 MOSFET driver\n+ 1N4007 flyback diode", (140, 40)))
box(20, 36, -6, 26, 17, 6, "#26a69a", 0.95)
labels.append(((33, 44, 0), "TP4056 charger", (-140, 80)))
box(52, 36, -6, 77, 20, 20, "#5c6bc0", 0.9)
labels.append(((90, 46, 14), "18650 cell + holder\n(2600 mAh, 77 mm)", (-20, 130)))

# --- Solar panel (100 x 100) on the hive roof, shown separated ---
box(-10, -140, 8, 100, 100, 3, "#1565c0", 0.9)
labels.append(((40, -90, 12), "1.5W 5V solar panel\n100 x 100 mm (hive roof)", (-60, -60)))

# --- Test track: spool + motor + sled, far side ---
box(165, -8, 0, 15, 16, 1, "#eeeeee", 0.9)
labels.append(((172, 0, 2), "Specimen sled\n10 x 15 x 1 mm area, notched", (60, -80)))

# --- Wires (schematic) ---
def wire(p, q, c):
    ax.plot(*zip(p, q), color=c, lw=1.6)

wire((0, 0, 0), (0, 0, 0), "k")
wire((33, 44, -3), (52, 46, 4), "red")        # TP4056 to battery
wire((129, 52, 0), (140, 46, 0), "red")
wire((125, 42, 0), (95, 39, 0), "orange")     # MOSFET -> solenoid
wire((33, 36, 0), (48, 10, 52), "green")      # power to Nicla
wire((10, -80, 10), (33, 40, -3), "blue")     # solar -> TP4056

labels.append(((75, 41, 0), "wires: solar -> TP4056 -> battery -> 5V rail\nNicla D0 -> MOSFET SIG -> solenoid", (-210, -40)))

ax.set_xlim(-20, 190)
ax.set_ylim(-150, 70)
ax.set_zlim(-20, 70)
ax.set_box_aspect((210, 220, 90))
ax.view_init(elev=24, azim=-58)
ax.set_axis_off()
fig.suptitle("ApisSentry - labeled to-scale assembly (mm)\nParth Rakshit, Cope Middle School", fontsize=16, fontweight="bold")

fig.canvas.draw()
proj = ax.get_proj()
for (p, text, off) in labels:
    x2, y2, _ = proj3d.proj_transform(*p, proj)
    ax.annotate(text, xy=(x2, y2), xycoords="data", xytext=off, textcoords="offset points",
                fontsize=9, ha="center",
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#444", alpha=0.95),
                arrowprops=dict(arrowstyle="-", color="#444", lw=0.9))

out = os.path.join(os.path.dirname(__file__), "images")
os.makedirs(out, exist_ok=True)
fig.savefig(os.path.join(out, "apissentry-assembly-diagram.png"), bbox_inches="tight", facecolor="white")
print("saved")

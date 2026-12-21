"""Generate a smooth, high-resolution animated GIF (docs/images/apissentry-how-it-works.gif)
showing how ApisSentry works step-by-step in two scenes:
  Scene 1: Honeybee enters -> Camera + LED Ring scan -> FOMO AI says SAFE -> Walks across flat trapdoor into Beehive!
  Scene 2: Hornet enters -> Camera + LED Ring scan -> FOMO AI says PREDATOR -> D0 3.3V -> MOSFET -> 5V Solenoid pulls trapdoor open -> Hornet drops into Catch Box -> Spring snaps gate flat!
"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(REPO_DIR, "docs", "images", "apissentry-how-it-works.gif")
PREVIEW_PNG = os.path.join(REPO_DIR, "docs", "images", "apissentry-animation-preview.png")

W, H = 1200, 675


def load_font(size, bold=False):
    candidates = (
        [r"C:\Windows\Fonts\segoeuib.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
        if bold
        else [r"C:\Windows\Fonts\segoeui.ttf", r"C:\Windows\Fonts\arial.ttf"]
    )
    for fp in candidates:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


F_TITLE = load_font(26, bold=True)
F_SUB = load_font(17, bold=False)
F_BANNER = load_font(20, bold=True)
F_LBL_B = load_font(15, bold=True)
F_LBL = load_font(14, bold=False)
F_SM = load_font(13, bold=False)
F_SM_B = load_font(13, bold=True)


def draw_bug(d, cx, cy, kind="bee", angle_deg=0):
    """Draw a clear, kid-friendly side-view honeybee or predatory hornet."""
    if kind == "bee":
        # Honeybee: compact golden-amber fuzzy body with dark stripes
        d.ellipse([cx - 22, cy - 11, cx + 16, cy + 11], fill=(245, 185, 35), outline=(40, 30, 10), width=2)
        for sx in (-12, -3, 6):
            d.line([(cx + sx, cy - 9), (cx + sx, cy + 9)], fill=(45, 35, 15), width=4)
        # Head
        d.ellipse([cx + 12, cy - 8, cx + 26, cy + 8], fill=(55, 42, 20), outline=(30, 20, 10), width=2)
        d.ellipse([cx + 19, cy - 5, cx + 23, cy - 1], fill=(255, 255, 255))
        # Wings
        d.ellipse([cx - 10, cy - 24, cx + 12, cy - 6], fill=(225, 240, 255), outline=(120, 150, 185), width=2)
    else:
        # Hornet: longer, sleek dark thorax + high-contrast orange/black pointed abdomen
        # Pointed abdomen
        d.polygon([(cx - 34, cy), (cx - 18, cy - 11), (cx + 2, cy - 9), (cx + 2, cy + 9), (cx - 18, cy + 11)],
                  fill=(40, 32, 28), outline=(20, 15, 12))
        d.polygon([(cx - 26, cy - 8), (cx - 14, cy - 10), (cx - 14, cy + 10), (cx - 26, cy + 8)],
                  fill=(245, 130, 20))
        # Pinched waist + dark velvety thorax
        d.ellipse([cx + 2, cy - 10, cx + 22, cy + 10], fill=(45, 35, 30), outline=(20, 15, 12), width=2)
        # Large head with orange face
        d.ellipse([cx + 19, cy - 9, cx + 34, cy + 9], fill=(235, 140, 25), outline=(30, 20, 10), width=2)
        d.ellipse([cx + 26, cy - 5, cx + 31, cy - 1], fill=(30, 20, 15))
        # Longer wings
        d.ellipse([cx - 18, cy - 26, cx + 16, cy - 7], fill=(235, 220, 200), outline=(130, 105, 80), width=2)


def render_frame(scene, step_text, status_color, bug_kind, bug_x, bug_y,
                 flap_angle_deg=0, scan_active=False, signal_active=False, badge_text=""):
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)

    # Top title bar
    d.rectangle([0, 0, W, 68], fill=(15, 41, 92))
    d.rectangle([0, 68, W, 74], fill=(217, 119, 6))
    d.text((28, 12), "How ApisSentry Works — Real-Time On-Device AI Gatekeeper", fill=(255, 255, 255), font=F_TITLE)
    d.text((28, 43), "Step-by-step cross-section view: 1) Optical Camera Scan  ->  2) Chip AI Decision  ->  3) Downstream Trapdoor Gate",
           fill=(219, 234, 254), font=F_SM)

    # Scene status pill banner
    pill_bg = (220, 252, 231) if status_color == "green" else (254, 226, 226) if status_color == "red" else (239, 246, 255)
    pill_fg = (21, 128, 61) if status_color == "green" else (185, 28, 28) if status_color == "red" else (29, 78, 216)
    d.rounded_rectangle([28, 88, W - 28, 134], radius=10, fill=pill_bg, outline=pill_fg, width=2)
    d.text((46, 98), f"{scene}:  {step_text}", fill=pill_fg, font=F_BANNER)

    # --- Beehive box on right (x=940..1165, y=215..485) ---
    d.rounded_rectangle([940, 215, 1165, 485], radius=6, fill=(238, 212, 168), outline=(120, 88, 48), width=3)
    d.rectangle([932, 200, 1173, 222], fill=(185, 194, 204), outline=(90, 100, 112), width=2)
    d.text((985, 250), "LANGSTROTH", fill=(92, 64, 30), font=F_LBL_B)
    d.text((995, 271), "BEEHIVE", fill=(92, 64, 30), font=F_LBL_B)
    d.text((972, 298), "(Safe Colony Inside)", fill=(120, 88, 48), font=F_SM)
    # Hive entrance doorway opening (y=360..428)
    d.rectangle([938, 360, 962, 428], fill=(55, 42, 25))
    d.text((975, 385), "Hive Doorway ->", fill=(92, 64, 30), font=F_LBL_B)

    # --- Solar Panel on hive roof (cleanly below status banner) ---
    d.polygon([(985, 198), (1045, 160), (1125, 160), (1065, 198)], fill=(29, 78, 216), outline=(30, 41, 59), width=2)
    d.text((985, 140), "1.5W Solar Panel (Roof)", fill=(15, 41, 92), font=F_SM_B)
    # Power line from solar panel to TP4056
    d.line([(985, 185), (905, 185)], fill=(220, 38, 38), width=2)

    # --- Main White PLA Flight Tunnel Cross-Section (x=130..940, ceiling y=295..315, floor y=428..448) ---
    # Tunnel interior background
    d.rectangle([130, 315, 940, 428], fill=(248, 250, 252))

    # Light cone under Optical Chimney (x=310..450)
    cone_fill = (254, 249, 195) if not scan_active else (253, 224, 71)
    d.polygon([(345, 285), (415, 285), (465, 428), (295, 428)], fill=cone_fill)

    # Tunnel ceiling (with chimney opening x=320..440)
    d.rectangle([130, 295, 320, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([440, 295, 940, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    # Rear mounting flange
    d.rectangle([922, 265, 942, 475], fill=(203, 213, 225), outline=(71, 85, 105), width=2)

    # Optical Chimney walls (x=310..450, y=185..315)
    d.rectangle([305, 185, 325, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([435, 185, 455, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    # 5V Cool White LED Ring
    d.rounded_rectangle([326, 268, 434, 286], radius=4, fill=(255, 241, 118), outline=(202, 138, 4), width=2)
    d.text((155, 266), "5V White LED Ring ->", fill=(161, 98, 7), font=F_SM_B)
    # Arduino Nicla Vision PCB on top of chimney
    d.rounded_rectangle([318, 192, 442, 222], radius=4, fill=(22, 101, 52), outline=(15, 23, 42), width=2)
    d.rectangle([368, 222, 392, 236], fill=(30, 41, 59))  # camera lens pointing down
    d.text((330, 199), "Nicla Vision AI", fill=(255, 255, 255), font=F_SM_B)
    d.text((248, 162), "1. SENSING ZONE (45 mm Height)", fill=(15, 41, 92), font=F_LBL_B)

    # Tunnel floor (with downstream trapdoor gap x=600..760!)
    d.rectangle([130, 428, 600, 448], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([760, 428, 940, 448], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.text((40, 362), "ENTRANCE ->", fill=(15, 41, 92), font=F_LBL_B)

    # --- Ventilated Predator Catch Box under downstream trapdoor (x=585..775, y=495..635) ---
    d.rounded_rectangle([585, 500, 775, 638], radius=8, fill=(241, 245, 249), outline=(100, 116, 139), width=2)
    for vx in range(605, 760, 22):
        d.line([(vx, 528), (vx, 615)], fill=(180, 192, 206), width=3)
    d.text((612, 643), "Ventilated Catch Box", fill=(51, 65, 85), font=F_SM_B)

    # --- Downstream Hinged Trapdoor Flap (hinged at right x=760, y=434, length=160 px) ---
    hinge_x, hinge_y = 760, 435
    flap_len = 160
    rad = math.radians(flap_angle_deg)
    tip_x = hinge_x - flap_len * math.cos(rad)
    tip_y = hinge_y + flap_len * math.sin(rad)
    d.line([(hinge_x, hinge_y), (tip_x, tip_y)], fill=(220, 38, 38), width=10)
    d.ellipse([hinge_x - 6, hinge_y - 6, hinge_x + 6, hinge_y + 6], fill=(71, 85, 105), outline=(15, 23, 42), width=2)
    d.text((592, 272), "2. DOWNSTREAM TRAPDOOR", fill=(185, 28, 28), font=F_LBL_B)

    # --- Side Electronics Box + MOSFET + 5V Solenoid ---
    box_outline = (220, 38, 38) if signal_active else (100, 116, 139)
    d.rounded_rectangle([555, 176, 905, 264], radius=8, fill=(248, 250, 252), outline=box_outline, width=2)
    d.text((568, 181), "Side Electronics Box:", fill=(15, 41, 92), font=F_SM_B)
    # Mini blocks inside Side Electronics Box
    d.rounded_rectangle([568, 205, 672, 253], radius=5, fill=(224, 231, 255), outline=(79, 70, 229), width=1)
    d.text((575, 212), "TP4056 + 18650", fill=(30, 41, 59), font=F_SM)
    d.text((578, 230), "+ MT3608 (5V)", fill=(30, 41, 59), font=F_SM)

    mos_bg = (254, 215, 170) if signal_active else (243, 232, 255)
    d.rounded_rectangle([684, 205, 792, 253], radius=5, fill=mos_bg, outline=(124, 58, 237), width=2)
    d.text((692, 212), "IRF520 Switch", fill=(30, 41, 59), font=F_SM_B)
    d.text((692, 230), "+ 1N4007 Diode", fill=(71, 85, 105), font=F_SM)

    sol_bg = (254, 202, 202) if signal_active else (226, 232, 240)
    d.rounded_rectangle([802, 205, 895, 253], radius=5, fill=sol_bg, outline=(185, 28, 28), width=2)
    d.text((810, 212), "5V Solenoid", fill=(30, 41, 59), font=F_SM_B)
    d.text((812, 230), "(Magnet)", fill=(71, 85, 105), font=F_SM)

    # Yellow D0 signal wire from Nicla Vision (442, 207) -> IRF520 (738, 205)
    sig_col = (202, 138, 4) if not signal_active else (220, 38, 38)
    sig_w = 3 if not signal_active else 5
    d.line([(442, 207), (510, 207), (510, 163), (738, 163), (738, 205)], fill=sig_col, width=sig_w)
    d.text((518, 141), "Yellow Wire: Pin D0 (3.3V Trigger) -> MOSFET SIG", fill=sig_col, font=F_SM_B)

    # Z-linkage line from 5V Solenoid down to trapdoor
    mid_flap_x = (hinge_x + tip_x) / 2
    mid_flap_y = (hinge_y + tip_y) / 2
    d.line([(848, 253), (848, 468), (mid_flap_x, mid_flap_y)], fill=(100, 116, 139), width=2)

    # Scan crosshair & AI decision badge
    if scan_active:
        d.ellipse([bug_x - 36, bug_y - 30, bug_x + 36, bug_y + 30], outline=pill_fg, width=3)
    if badge_text:
        d.rounded_rectangle([240, 470, 560, 518], radius=8, fill=pill_bg, outline=pill_fg, width=2)
        d.text((255, 483), badge_text, fill=pill_fg, font=F_LBL_B)

    # Draw the insect!
    draw_bug(d, int(bug_x), int(bug_y), kind=bug_kind)

    return im


def build_gif():
    frames = []
    durations = []

    # =========================================================================
    # SCENE 1: HONEYBEE SAFE PASS (Gate stays flat!)
    # =========================================================================
    # 1A: Honeybee enters tunnel (x=150 -> 350)
    for x in range(150, 360, 35):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Foraging honeybee enters the brightly lit white tunnel...",
            "blue", "bee", x, 382, flap_angle_deg=0))
        durations.append(120)

    # 1B: Honeybee under camera -> FOMO AI scans in ~33 ms!
    for i in range(6):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Camera snaps 96x96 photo -> On-chip FOMO AI recognizes HONEYBEE (94% sure)!",
            "green", "bee", 380, 382, flap_angle_deg=0, scan_active=True,
            badge_text="AI: HONEYBEE (94%) -> KEEP GATE FLAT"))
        durations.append(180)

    # 1C: Honeybee walks/flies right across flat trapdoor into the hive!
    for x in range(415, 930, 42):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Pin D0 stays OFF -> Trapdoor stays flat -> Honeybee enters hive safely!",
            "green", "bee", x, 382, flap_angle_deg=0,
            badge_text="SAFE PASS: 0 Delay for Pollinators!"))
        durations.append(110)
    durations[-1] = 700  # brief pause at end of Scene 1

    # =========================================================================
    # SCENE 2: PREDATORY HORNET / WASP INTERCEPTED (< 100 ms!)
    # =========================================================================
    # 2A: Hornet enters tunnel (x=150 -> 350)
    for x in range(150, 360, 35):
        frames.append(render_frame(
            "SCENE 2 (PREDATOR)", "Attacking wasp / hornet enters the tunnel toward the hive...",
            "blue", "hornet", x, 382, flap_angle_deg=0))
        durations.append(120)

    # 2B: Hornet under camera -> FOMO AI triggers Pin D0!
    for i in range(6):
        frames.append(render_frame(
            "SCENE 2 (PREDATOR)", "AI spots HORNET (96% sure) in ~33 ms -> Pin D0 sends 3.3V to MOSFET switch!",
            "red", "hornet", 380, 382, flap_angle_deg=0, scan_active=True, signal_active=True,
            badge_text="ALERT: HORNET (96%) -> FIRE SOLENOID!"))
        durations.append(180)

    # 2C: Hornet moves toward downstream gate while solenoid yanks trapdoor open!
    angles = [12, 28, 45, 58, 58]
    xs = [445, 505, 565, 625, 660]
    ys = [382, 385, 392, 412, 445]
    for x, y, ang in zip(xs, ys, angles):
        frames.append(render_frame(
            "SCENE 2 (PREDATOR)", "5V Solenoid pulls Z-linkage -> Downstream trapdoor snaps open in < 55 ms!",
            "red", "hornet", x, y, flap_angle_deg=ang, signal_active=True,
            badge_text="TRAPDOOR OPEN -> BLOCKING HIVE DOOR!"))
        durations.append(140)

    # 2D: Hornet drops straight into the Ventilated Catch Box!
    for y in (485, 525, 565, 585):
        frames.append(render_frame(
            "SCENE 2 (PREDATOR)", "Hornet drops safely into the isolated Catch Box below (hive protected)!",
            "red", "hornet", 675, y, flap_angle_deg=58, signal_active=True,
            badge_text="PREDATOR CAUGHT! HIVE SAFE!"))
        durations.append(160)

    # 2E: Solenoid turns OFF -> Spring snaps trapdoor flat again!
    for ang in (40, 18, 0, 0, 0):
        frames.append(render_frame(
            "SCENE 2 (READY AGAIN)", "Solenoid turns OFF -> Return spring snaps trapdoor flat for the next honeybee!",
            "green", "hornet", 675, 588, flap_angle_deg=ang, signal_active=False,
            badge_text="GATE RESET -> READY FOR NEXT BEE!"))
        durations.append(160)
    durations[-1] = 900  # pause before looping

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    frames[0].save(
        OUT_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=False,
    )
    # Also save a crisp static keyframe preview (hornet dropping into catch box) for inspection
    frames[-7].save(PREVIEW_PNG)
    print(f"Saved animated GIF ({len(frames)} frames):", OUT_PATH)


if __name__ == "__main__":
    build_gif()

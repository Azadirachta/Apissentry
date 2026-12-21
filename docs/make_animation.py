"""Generate a smooth, high-resolution animated GIF (docs/images/apissentry-how-it-works.gif)
showing ApisSentry v2 with the FLIP-UP CEILING-SEALING DIVERTER GATE (\) + ONE-WAY V-FUNNEL:
  Scene 1: Honeybee flies/walks through -> FOMO AI says SAFE -> Gate stays FLAT (sealing catch box) -> Enters hive!
  Scene 2: Flying Hornet enters mid-air -> FOMO AI triggers D0 -> Solenoid pulls bottom lever -> Gate FLIPS UP 31 deg (\)
           to CEILING STOP LIP (100% blocking flying pests!) -> Deflects hornet DOWN through One-Way V-Funnel into Catch Box!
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


F_TITLE = load_font(25, bold=True)
F_BANNER = load_font(19, bold=True)
F_LBL_B = load_font(15, bold=True)
F_SM = load_font(13, bold=False)
F_SM_B = load_font(13, bold=True)


def draw_bug(d, cx, cy, kind="bee"):
    if kind == "bee":
        d.ellipse([cx - 22, cy - 11, cx + 16, cy + 11], fill=(245, 185, 35), outline=(40, 30, 10), width=2)
        for sx in (-12, -3, 6):
            d.line([(cx + sx, cy - 9), (cx + sx, cy + 9)], fill=(45, 35, 15), width=4)
        d.ellipse([cx + 12, cy - 8, cx + 26, cy + 8], fill=(55, 42, 20), outline=(30, 20, 10), width=2)
        d.ellipse([cx + 19, cy - 5, cx + 23, cy - 1], fill=(255, 255, 255))
        d.ellipse([cx - 10, cy - 24, cx + 12, cy - 6], fill=(225, 240, 255), outline=(120, 150, 185), width=2)
    else:
        d.polygon([(cx - 34, cy), (cx - 18, cy - 11), (cx + 2, cy - 9), (cx + 2, cy + 9), (cx - 18, cy + 11)],
                  fill=(40, 32, 28), outline=(20, 15, 12))
        d.polygon([(cx - 26, cy - 8), (cx - 14, cy - 10), (cx - 14, cy + 10), (cx - 26, cy + 8)],
                  fill=(245, 130, 20))
        d.ellipse([cx + 2, cy - 10, cx + 22, cy + 10], fill=(45, 35, 30), outline=(20, 15, 12), width=2)
        d.ellipse([cx + 19, cy - 9, cx + 34, cy + 9], fill=(235, 140, 25), outline=(30, 20, 10), width=2)
        d.ellipse([cx + 26, cy - 5, cx + 31, cy - 1], fill=(30, 20, 15))
        d.ellipse([cx - 18, cy - 26, cx + 16, cy - 7], fill=(235, 220, 200), outline=(130, 105, 80), width=2)


def render_frame(scene, step_text, status_color, bug_kind, bug_x, bug_y,
                 flap_up_deg=0, scan_active=False, signal_active=False, badge_text=""):
    """flap_up_deg: 0 = flat on floor (covering chute), +43 deg = flipped UP (\) sealing against ceiling stop lip!"""
    im = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)

    # Top title bar
    d.rectangle([0, 0, W, 68], fill=(15, 41, 92))
    d.rectangle([0, 68, W, 74], fill=(217, 119, 6))
    d.text((28, 12), "How ApisSentry v2 Works — Flip-Up Ceiling-Sealing Diverter Gate", fill=(255, 255, 255), font=F_TITLE)
    d.text((28, 43), "1) Camera + White LED Scan  ->  2) On-Chip FOMO AI  ->  3) Gate Flips UP to Ceiling (Blocks Flying Pests & Deflects Down!)",
           fill=(219, 234, 254), font=F_SM)

    # Scene status pill banner
    pill_bg = (220, 252, 231) if status_color == "green" else (254, 226, 226) if status_color == "red" else (239, 246, 255)
    pill_fg = (21, 128, 61) if status_color == "green" else (185, 28, 28) if status_color == "red" else (29, 78, 216)
    d.rounded_rectangle([28, 88, W - 28, 134], radius=10, fill=pill_bg, outline=pill_fg, width=2)
    d.text((44, 98), f"{scene}:  {step_text}", fill=pill_fg, font=F_BANNER)

    # --- Beehive box on right (x=940..1165, y=215..485) ---
    d.rounded_rectangle([940, 215, 1165, 485], radius=6, fill=(238, 212, 168), outline=(120, 88, 48), width=3)
    d.rectangle([932, 200, 1173, 222], fill=(185, 194, 204), outline=(90, 100, 112), width=2)
    d.text((985, 250), "LANGSTROTH", fill=(92, 64, 30), font=F_LBL_B)
    d.text((995, 271), "BEEHIVE", fill=(92, 64, 30), font=F_LBL_B)
    d.text((972, 298), "(Safe Colony Inside)", fill=(120, 88, 48), font=F_SM)
    d.rectangle([938, 345, 962, 428], fill=(55, 42, 25))
    d.text((975, 378), "Hive Doorway ->", fill=(92, 64, 30), font=F_LBL_B)

    # --- Solar Panel on hive roof ---
    d.polygon([(985, 198), (1045, 160), (1125, 160), (1065, 198)], fill=(29, 78, 216), outline=(30, 41, 59), width=2)
    d.text((985, 140), "1.5W Solar Panel (Roof)", fill=(15, 41, 92), font=F_SM_B)
    d.line([(985, 185), (905, 185)], fill=(220, 38, 38), width=2)

    # --- Main White PLA 200mm Flight Tunnel Cross-Section (x=115..940, ceiling y=295..315, floor y=428..448) ---
    d.rectangle([115, 315, 940, 428], fill=(248, 250, 252))

    # Light cone under Optical Chimney (x=285..425)
    cone_fill = (254, 249, 195) if not scan_active else (253, 224, 71)
    d.polygon([(320, 285), (390, 285), (440, 428), (270, 428)], fill=cone_fill)

    # Tunnel ceiling (with chimney opening x=295..415)
    d.rectangle([115, 295, 295, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([415, 295, 940, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    # Ceiling Stop Lip at x=642 (where flip-up gate seals 100% against the ceiling!)
    d.rectangle([638, 315, 650, 326], fill=(148, 163, 184), outline=(51, 65, 85), width=2)
    d.text((598, 273), "2. FLIP-UP GATE + CEILING STOP", fill=(185, 28, 28), font=F_LBL_B)

    # Rear mounting flange
    d.rectangle([922, 265, 942, 475], fill=(203, 213, 225), outline=(71, 85, 105), width=2)

    # Optical Chimney walls (x=280..430)
    d.rectangle([280, 185, 300, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([410, 185, 430, 315], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rounded_rectangle([301, 268, 409, 286], radius=4, fill=(255, 241, 118), outline=(202, 138, 4), width=2)
    d.text((130, 266), "5V White LED Ring ->", fill=(161, 98, 7), font=F_SM_B)
    d.rounded_rectangle([293, 192, 417, 222], radius=4, fill=(22, 101, 52), outline=(15, 23, 42), width=2)
    d.rectangle([343, 222, 367, 236], fill=(30, 41, 59))
    d.text((305, 199), "Nicla Vision AI", fill=(255, 255, 255), font=F_SM_B)
    d.text((228, 162), "1. SENSING ZONE (45 mm Height)", fill=(15, 41, 92), font=F_LBL_B)

    # Tunnel floor (with downstream chute opening x=615..780 -> 80 mm runway from camera!)
    d.rectangle([115, 428, 615, 448], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.rectangle([780, 428, 940, 448], fill=(226, 232, 240), outline=(71, 85, 105), width=2)
    d.text((28, 362), "ENTRANCE ->", fill=(15, 41, 92), font=F_LBL_B)

    # --- One-Way V-Funnel Baffle + Ventilated Predator Catch Box (x=598..795, y=448..642) ---
    d.rounded_rectangle([598, 492, 795, 640], radius=8, fill=(241, 245, 249), outline=(100, 116, 139), width=2)
    for vx in range(618, 780, 22):
        d.line([(vx, 535), (vx, 622)], fill=(180, 192, 206), width=3)
    # One-Way V-Funnel walls tapering down from floor edges (615, 448) & (780, 448) into narrow throat (668..724, 515)
    d.polygon([(612, 448), (626, 448), (670, 516), (658, 516)], fill=(186, 230, 253), outline=(2, 132, 199), width=2)
    d.polygon([(768, 448), (782, 448), (736, 516), (724, 516)], fill=(186, 230, 253), outline=(2, 132, 199), width=2)
    d.text((462, 488), "One-Way V-Funnel ->", fill=(3, 105, 161), font=F_SM_B)
    d.text((626, 645), "Ventilated Catch Box", fill=(51, 65, 85), font=F_SM_B)

    # --- Downstream FLIP-UP Diverter Gate (hinged at REAR floor x=776, y=434, length=162 px) ---
    # When flap_up_deg == 0: tip at (614, 434) -> lies FLAT on floor, sealing the catch box!
    # When flap_up_deg == 43: tip at (657, 323) -> hits Ceiling Stop Lip (\), 100% sealing ceiling-to-floor!
    hinge_x, hinge_y = 776, 434
    flap_len = 162
    rad = math.radians(flap_up_deg)
    tip_x = hinge_x - flap_len * math.cos(rad)
    tip_y = hinge_y - flap_len * math.sin(rad)  # MINUS sin(rad) -> flips UPWARD toward ceiling!
    d.line([(hinge_x, hinge_y), (tip_x, tip_y)], fill=(220, 38, 38), width=10)

    # Small bottom lever horn below rear hinge (pulled right/backward by 5V solenoid to flip gate UP!)
    horn_len = 26
    horn_x = hinge_x + horn_len * math.sin(rad)
    horn_y = hinge_y + horn_len * math.cos(rad)
    d.line([(hinge_x, hinge_y), (horn_x, horn_y)], fill=(185, 28, 28), width=6)
    d.ellipse([hinge_x - 6, hinge_y - 6, hinge_x + 6, hinge_y + 6], fill=(71, 85, 105), outline=(15, 23, 42), width=2)

    # --- Side Electronics Box (Power + MOSFET) + Under-Floor 5V Solenoid ---
    box_outline = (220, 38, 38) if signal_active else (100, 116, 139)
    d.rounded_rectangle([555, 176, 905, 258], radius=8, fill=(248, 250, 252), outline=box_outline, width=2)
    d.text((568, 181), "Side Electronics Box:", fill=(15, 41, 92), font=F_SM_B)
    d.rounded_rectangle([568, 203, 725, 249], radius=5, fill=(224, 231, 255), outline=(79, 70, 229), width=1)
    d.text((578, 209), "TP4056 + 18650 Battery", fill=(30, 41, 59), font=F_SM)
    d.text((592, 227), "+ MT3608 (5.0V)", fill=(30, 41, 59), font=F_SM)

    mos_bg = (254, 215, 170) if signal_active else (243, 232, 255)
    d.rounded_rectangle([738, 203, 892, 249], radius=5, fill=mos_bg, outline=(124, 58, 237), width=2)
    d.text((752, 209), "IRF520 Switch", fill=(30, 41, 59), font=F_SM_B)
    d.text((752, 227), "+ 1N4007 Diode", fill=(71, 85, 105), font=F_SM)

    # 5V Solenoid mounted right behind the bottom lever horn (x=825..912, y=452..492)
    sol_bg = (254, 202, 202) if signal_active else (226, 232, 240)
    d.rounded_rectangle([825, 452, 916, 492], radius=5, fill=sol_bg, outline=(185, 28, 28), width=2)
    d.text((831, 457), "5V Solenoid", fill=(30, 41, 59), font=F_SM_B)
    d.text((835, 473), "(Pulls UP!)", fill=(185, 28, 28), font=F_SM)
    # Horizontal pull link from solenoid plunger to bottom lever horn!
    d.line([(horn_x, horn_y), (825, 466)], fill=(71, 85, 105), width=3)
    # 5V power wire from MOSFET down to Solenoid
    pwr_col = (220, 38, 38) if signal_active else (148, 163, 184)
    d.line([(872, 249), (872, 452)], fill=pwr_col, width=3 if signal_active else 2)

    # Yellow D0 signal wire from Nicla Vision (417, 207) -> IRF520 (815, 203)
    sig_col = (202, 138, 4) if not signal_active else (220, 38, 38)
    sig_w = 3 if not signal_active else 5
    d.line([(417, 207), (495, 207), (495, 163), (815, 163), (815, 203)], fill=sig_col, width=sig_w)
    d.text((505, 141), "Yellow Wire: Pin D0 (3.3V Trigger) -> MOSFET SIG", fill=sig_col, font=F_SM_B)

    if scan_active:
        d.ellipse([bug_x - 36, bug_y - 30, bug_x + 36, bug_y + 30], outline=pill_fg, width=3)
    if badge_text:
        d.rounded_rectangle([155, 535, 565, 585], radius=8, fill=pill_bg, outline=pill_fg, width=2)
        d.text((172, 549), badge_text, fill=pill_fg, font=F_LBL_B)

    draw_bug(d, int(bug_x), int(bug_y), kind=bug_kind)
    return im


def build_gif():
    frames = []
    durations = []

    # SCENE 1: HONEYBEE SAFE PASS (Flies/walks through while gate stays FLAT sealing catch box!)
    for x in range(135, 345, 35):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Foraging honeybee flies into the brightly lit white tunnel...",
            "blue", "bee", x, 370, flap_up_deg=0))
        durations.append(120)

    for _ in range(6):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Camera snaps 96x96 photo -> On-chip FOMO AI recognizes HONEYBEE (94% sure)!",
            "green", "bee", 355, 370, flap_up_deg=0, scan_active=True,
            badge_text="AI: HONEYBEE (94%) -> KEEP GATE FLAT"))
        durations.append(180)

    for x in range(395, 930, 42):
        frames.append(render_frame(
            "SCENE 1 (HONEYBEE)", "Gate lies FLAT (covering catch box) -> Honeybee enters hive safely!",
            "green", "bee", x, 370, flap_up_deg=0,
            badge_text="SAFE PASS: Catch Box Covered & Sealed!"))
        durations.append(110)
    durations[-1] = 700

    # SCENE 2: FLYING HORNET BLOCKED BY FLIP-UP CEILING GATE & DEFLECTED DOWN!
    # Notice hornet flies HIGH in the tunnel (y=350) — proving it CANNOT fly over the flip-up gate!
    for x in range(135, 345, 35):
        frames.append(render_frame(
            "SCENE 2 (FLYING HORNET)", "Attacking hornet flies HIGH through the tunnel toward the hive...",
            "blue", "hornet", x, 350, flap_up_deg=0))
        durations.append(120)

    for _ in range(6):
        frames.append(render_frame(
            "SCENE 2 (FLYING HORNET)", "AI spots HORNET (96% sure) in ~33 ms -> Pin D0 sends 3.3V to MOSFET switch!",
            "red", "hornet", 355, 350, flap_up_deg=0, scan_active=True, signal_active=True,
            badge_text="ALERT: HORNET (96%) -> FLIP GATE UP!"))
        durations.append(180)

    # Gate flips UP to ceiling BEFORE flying hornet reaches it!
    angles = [14, 30, 43, 43, 43]
    xs = [415, 475, 535, 595, 645]
    ys = [350, 350, 350, 352, 368]
    for x, y, ang in zip(xs, ys, angles):
        frames.append(render_frame(
            "SCENE 2 (FLYING HORNET)", "Solenoid flips gate UP 31° to CEILING STOP -> 100% seals hive doorway!",
            "red", "hornet", x, y, flap_up_deg=ang, signal_active=True,
            badge_text="HIVE 100% SEALED FLOOR-TO-CEILING!"))
        durations.append(145)

    # Flying hornet hits angled \ shield and deflects straight DOWN through One-Way V-Funnel!
    for x, y in [(668, 410), (688, 462), (696, 518), (696, 568), (696, 592)]:
        frames.append(render_frame(
            "SCENE 2 (FLYING HORNET)", "Angled gate bounces flying hornet DOWN through One-Way V-Funnel into Catch Box!",
            "red", "hornet", x, y, flap_up_deg=43, signal_active=True,
            badge_text="DEFLECTED DOWN! ONE-WAY FUNNEL TRAPS PEST!"))
        durations.append(160)

    # Gravity + Spring snap gate back flat, locking catch box 100% shut!
    for ang in (28, 12, 0, 0, 0):
        frames.append(render_frame(
            "SCENE 2 (LOCKED & RESET)", "Gravity + spring snap gate FLAT -> Locks catch box shut & ready for next bee!",
            "green", "hornet", 696, 594, flap_up_deg=ang, signal_active=False,
            badge_text="CATCH BOX SEALED -> READY FOR NEXT BEE!"))
        durations.append(160)
    durations[-1] = 900

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    frames[0].save(
        OUT_PATH,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        optimize=False,
    )
    frames[-8].save(PREVIEW_PNG)
    print(f"Saved v2 Flip-Up animated GIF ({len(frames)} frames):", OUT_PATH)


if __name__ == "__main__":
    build_gif()

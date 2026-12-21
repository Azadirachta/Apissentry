"""Build the SIMSEF Project Presentation (12-slide 16:9 PowerPoint) for ApisSentry (JR-ROBO-094)."""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(REPO_DIR, "docs", "images")
OUT_DIR = os.path.join(REPO_DIR, "presentation")
os.makedirs(OUT_DIR, exist_ok=True)

IMG_3D = os.path.join(IMG_DIR, "apissentry-3d-render.png")
if not os.path.exists(IMG_3D):
    IMG_3D = os.path.join(IMG_DIR, "apissentry-assembly-diagram.png")
IMG_ARCH = os.path.join(IMG_DIR, "system-architecture.png")
IMG_WIRING = os.path.join(IMG_DIR, "apissentry-wiring-diagram.png")
IMG_HIVE = os.path.join(IMG_DIR, "apissentry-beehive-mount.png")
IMG_TRACK = os.path.join(IMG_DIR, "apissentry-test-track.png")
IMG_TEST = os.path.join(IMG_DIR, "test-track-and-matrix.png")

NAVY = RGBColor(0x0F, 0x29, 0x5C)
BLUE = RGBColor(0x1D, 0x4E, 0xD8)
AMBER = RGBColor(0xD9, 0x77, 0x06)
GREEN = RGBColor(0x15, 0x80, 0x3D)
RED = RGBColor(0xB9, 0x1C, 0x1C)
SLATE = RGBColor(0x33, 0x41, 0x55)
DARK = RGBColor(0x0F, 0x17, 0x2A)
LIGHT_BG = RGBColor(0xF8, 0xFA, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)


def add_header(slide, title, subtitle="", slide_num=None):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.05))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.05), Inches(13.333), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = AMBER
    accent.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.14), Inches(11.6), Inches(0.82))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.bold = True
    r.font.size = Pt(24)
    r.font.color.rgb = WHITE
    if subtitle:
        p2 = tf.add_paragraph()
        r2 = p2.add_run()
        r2.text = subtitle
        r2.font.size = Pt(12)
        r2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    if slide_num is not None:
        ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(12.23), Inches(0.28))
        fp = ft.text_frame.paragraphs[0]
        fr = fp.add_run()
        fr.text = f"ApisSentry (JR-ROBO-094)  |  Parth Rakshit  |  Cope Middle School  |  SIMSEF 2026–2027"
        fr.font.size = Pt(9.5)
        fr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        fp2 = slide.shapes.add_textbox(Inches(12.1), Inches(7.12), Inches(0.7), Inches(0.28)).text_frame.paragraphs[0]
        fp2.alignment = PP_ALIGN.RIGHT
        fr2 = fp2.add_run()
        fr2.text = str(slide_num)
        fr2.font.bold = True
        fr2.font.size = Pt(10)
        fr2.font.color.rgb = NAVY


def add_card(slide, x, y, w, h, title, bullets, title_color=NAVY, bg=LIGHT_BG, border_color=BORDER, font_size=13.5):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = border_color
    card.line.width = Pt(1.2)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.18)
    tf.margin_right = Inches(0.18)
    tf.margin_top = Inches(0.14)
    tf.margin_bottom = Inches(0.10)

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(6)
    r0 = p0.add_run()
    r0.text = title
    r0.font.bold = True
    r0.font.size = Pt(15.5)
    r0.font.color.rgb = title_color

    for lead, body in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(5)
        rb = p.add_run()
        rb.text = "• "
        rb.font.bold = True
        rb.font.size = Pt(font_size)
        rb.font.color.rgb = title_color
        if lead:
            rl = p.add_run()
            rl.text = lead + " "
            rl.font.bold = True
            rl.font.size = Pt(font_size)
            rl.font.color.rgb = DARK
        rt = p.add_run()
        rt.text = body
        rt.font.size = Pt(font_size)
        rt.font.color.rgb = SLATE


def add_table(slide, x, y, w, h, data, col_widths=None, font_size=11.5):
    rows, cols = len(data), len(data[0])
    shape = slide.shapes.add_table(rows, cols, x, y, w, h)
    tbl = shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = cw
    for r_idx, row in enumerate(data):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if c_idx > 0 or r_idx == 0 else PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val
            run.font.size = Pt(font_size)
            if r_idx == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = NAVY
                run.font.bold = True
                run.font.color.rgb = WHITE
            else:
                cell.fill.solid()
                if "Pending" in val or "Enter" in val:
                    cell.fill.fore_color.rgb = RGBColor(0xFE, 0xF3, 0xC7)
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)
                else:
                    cell.fill.fore_color.rgb = LIGHT_BG if r_idx % 2 == 1 else WHITE
                    run.font.color.rgb = DARK if c_idx == 0 else SLATE
                    if c_idx == 0:
                        run.font.bold = True
    return tbl


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # --- SLIDE 1: TITLE ---
    s1 = prs.slides.add_slide(blank)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    stripe = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(5.35), Inches(13.333), Inches(0.12))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = AMBER
    stripe.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.85), Inches(1.05), Inches(11.6), Inches(4.1))
    tf = tb.text_frame
    tf.word_wrap = True
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "SIMSEF 2026–2027  |  PROJECT ID: JR-ROBO-094"
    r0.font.bold = True
    r0.font.size = Pt(15)
    r0.font.color.rgb = RGBColor(0xFB, 0xBF, 0x24)

    p1 = tf.add_paragraph()
    p1.space_before = Pt(14)
    r1 = p1.add_run()
    r1.text = "ApisSentry"
    r1.font.bold = True
    r1.font.size = Pt(52)
    r1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = p2.add_run()
    r2.text = "Can an Arduino with an AI Camera Protect Honeybees\nfrom Local Wasps and Invasive Hornets?"
    r2.font.size = Pt(24)
    r2.font.color.rgb = RGBColor(0xDB, 0xEA, 0xFE)

    tb2 = s1.shapes.add_textbox(Inches(0.85), Inches(5.75), Inches(11.6), Inches(1.2))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    pm = tf2.paragraphs[0]
    rm = pm.add_run()
    rm.text = "Parth Rakshit  •  Grade 7 (Junior Division)  •  Cope Middle School, Redlands USD"
    rm.font.bold = True
    rm.font.size = Pt(17)
    rm.font.color.rgb = WHITE
    pm2 = tf2.add_paragraph()
    pm2.space_before = Pt(6)
    rm2 = pm2.add_run()
    rm2.text = "Category 19: Robotics and Intelligent Machines (Engineering Project)  |  Advisor: Angela Vasquez"
    rm2.font.size = Pt(13.5)
    rm2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
    set_notes(s1, "Hello judges, my name is Parth Rakshit from Cope Middle School. My engineering project is ApisSentry—a solar-powered AI entrance gate for beehives built with an Arduino Nicla Vision.")

    # --- SLIDE 2: PROBLEM & LOCAL RELEVANCE ---
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "1. The Problem: Hive Predators in California",
               "Why honeybees need a selective, off-grid defense right at the hive entrance", 2)
    add_card(s2, Inches(0.55), Inches(1.4), Inches(5.9), Inches(5.4),
             "Why This Matters Locally & Globally",
             [
                 ("Food Supply:", "Honeybees (Apis mellifera) pollinate ~1 out of every 3 bites of food we eat."),
                 ("Active Local Raiders:", "Native Western yellowjackets and invasive European paper wasps attack Southern California beehives every summer and fall."),
                 ("Invasive Threat:", "Yellow-legged hornets (Vespa velutina) reached the U.S. in 2023 and are closely monitored by California agricultural inspectors."),
                 ("Why Focus on the Entrance:", "Every bee and attacking predator must pass through one narrow landing-board doorway."),
             ], title_color=NAVY)
    add_card(s2, Inches(6.85), Inches(1.4), Inches(5.9), Inches(5.4),
             "Why Current Solutions Fall Short",
             [
                 ("Pesticide Sprays:", "Harm honey harvests, hive health, and surrounding ecosystems."),
                 ("Sugar & Pheromone Traps:", "Non-selective—accidentally drown harmless native insects and honeybees."),
                 ("Cloud Security Cameras:", "Orchards rarely have Wi-Fi or wall power, and cloud round-trip delays (>500 ms) are too slow to catch fast-moving predators."),
                 ("My Focused Question:", "Others have built hornet detectors (like VespAI) and hive-gate concepts—can a cheap, standalone solar AI camera protect a hive from both local wasps and invasive hornets, and how fast?"),
             ], title_color=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), border_color=RGBColor(0xFC, 0xA5, 0xA5))
    set_notes(s2, "Honeybees pollinate a third of our food. In Southern California, yellowjackets and European paper wasps already raid hives, and invasive yellow-legged hornets are a major threat. Existing traps kill helpful insects, and orchards lack Wi-Fi or wall power.")

    # --- SLIDE 3: ENGINEERING GOAL & HYPOTHESIS ---
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "2. Engineering Goal, Hypothesis & Design Criteria",
               "Measurable targets defined before building and testing", 3)
    add_card(s3, Inches(0.55), Inches(1.35), Inches(12.23), Inches(2.25),
             "Engineering Question & Testable Hypothesis",
             [
                 ("Question:", "Can a small, solar-powered Arduino camera tell a honeybee from three hive predators (Western yellowjackets, European paper wasps, and yellow-legged hornets) fast enough to close a trapdoor before they enter?"),
                 ("Hypothesis:", "If I train a small on-device FOMO model on an Arduino Nicla Vision inside a tunnel lit by a steady LED ring, then the gate will close on >= 90% of predators within 100 ms (stretch goal: 60 ms) and block < 5 of 100 honeybees, because inference runs on the chip with no Wi-Fi delay."),
             ], title_color=BLUE, font_size=13)
    add_table(s3, Inches(0.55), Inches(3.82), Inches(12.23), Inches(3.05),
              [
                  ["Design Criterion", "Target Goal", "How It Is Verified"],
                  ["Predator Catch Rate (3 species)", ">= 90% intercepted", "60 blind predator passes (20 per species)"],
                  ["Pollinator Safety (Honeybees)", "< 5% lockout (< 3 of 60)", "60 blind honeybee passes (gate stays open)"],
                  ["End-to-End Reaction Speed", "< 100 ms (Stretch: 60 ms)", "Timestamped Serial log + slow-motion video"],
                  ["Baseline Comparison", "Outperform No-AI rule", "Same trials vs. simple dark-blob threshold"],
                  ["Off-Grid Solar Operation", "3-day autonomous run", "1.5W solar + 18650 battery voltage log"],
              ],
              col_widths=[Inches(3.6), Inches(3.2), Inches(5.43)], font_size=12)
    set_notes(s3, "Because ApisSentry is an engineering project, I set five measurable criteria up front: at least 90% predator catch rate, under 5% honeybee lockout, under 100 ms reaction time with a 60 ms stretch goal, beating a simple no-AI rule, and running on solar power.")

    # --- SLIDE 4: BROADENED SPECIES SCOPE ---
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "3. Target Species Scope: Local Raiders + Invasive Threat",
               "4 insect classes + empty tunnel background in 96x96 grayscale", 4)
    add_table(s4, Inches(0.55), Inches(1.45), Inches(12.23), Inches(4.25),
              [
                  ["AI Class", "Species", "Role in California", "Gate Action", "Key Visual Features (Top-Down)"],
                  ["honeybee", "Western Honeybee\n(Apis mellifera)", "Essential pollinator", "STAY OPEN\n(Safe Pass)", "12–15 mm, fuzzy thorax, thicker waist, duller stripes, wings flat"],
                  ["yellowjacket", "Western Yellowjacket\n(Vespula pensylvanica)", "#1 local hive raider\n(summer/fall)", "DROP GATE\n(Intercept)", "12–16 mm, smooth body, sharp high-contrast dark/bright stripes"],
                  ["paper_wasp", "European Paper Wasp\n(Polistes dominula)", "Established invasive\norchard predator", "DROP GATE\n(Intercept)", "14–18 mm, slender body, narrow pinched waist, long hind legs"],
                  ["hornet", "Yellow-Legged Hornet\n(Vespa velutina)", "Top CDFA invasive\nbiosecurity threat", "DROP GATE\n(Intercept)", "20–25 mm, larger silhouette, dark thorax, bright band near tail"],
              ],
              col_widths=[Inches(1.5), Inches(2.5), Inches(2.2), Inches(1.65), Inches(4.38)], font_size=11.5)
    add_card(s4, Inches(0.55), Inches(5.92), Inches(12.23), Inches(1.05),
             "Why 4 Classes Don't Slow Down the Arduino",
             [("Shared Features:", "FOMO extracts image features once and classifies on the final 1x1 output grid—adding local wasps adds < 0.5 ms while making the gate useful in Southern California today.")],
             title_color=GREEN, bg=RGBColor(0xEC, 0xFD, 0xF5), border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=12)
    set_notes(s4, "True invasive hornets are not established in California yet, so I expanded the model to also catch Western yellowjackets and European paper wasps that attack Redlands hives every fall.")

    # --- SLIDE 5: 3D MECHANICAL DESIGN ---
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "4. Mechanical & 3D-Printed Prototype Design",
               "Sensing zone first -> downstream trapdoor second, with internal wiring & benchtop towing sled", 5)
    if os.path.exists(IMG_3D):
        s5.shapes.add_picture(IMG_3D, Inches(0.40), Inches(1.58), width=Inches(8.15))
    add_card(s5, Inches(8.70), Inches(1.30), Inches(4.15), Inches(5.65),
             "Key Mechanical & Layout Details",
             [
                 ("1. Optical Zone First:", "Chimney holds Nicla Vision 45 mm above floor + 5V LED ring so the AI classifies before the insect reaches the gate."),
                 ("2. Downstream Trapdoor:", "50x38 mm hinged flap sits behind the chimney over the removable catch box; 5V solenoid drops it via Z-linkage."),
                 ("3. Internal Wiring:", "Red/Black +5V/GND from LED ring & camera + Yellow D0->SIG wire route neatly to the side electronics tray."),
                 ("4. Hive Mount Flanges:", "Rear screw flanges bolt flat to a Langstroth hive entrance."),
                 ("5. Towing Sled (Bench Test):", "10x15 mm white PLA sled pulls preserved specimens safely through the tunnel (see Slide 8)."),
             ], title_color=NAVY, font_size=11.2)
    set_notes(s5, "Here is the cutaway 3D assembly of ApisSentry. Notice the sequence: the insect first passes under the optical chimney so the camera and LED ring can classify it, and then reaches the downstream hinged trapdoor behind the chimney. Color-coded wires connect the camera and LED ring to the side electronics tray. The small white towing sled at the front is used only for safe benchtop speed tests—detailed on Slide 8.")

    # --- SLIDE 6: SYSTEM ARCHITECTURE & WIRING ---
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "5. Complete Wiring & Pin-to-Pin Electronics Diagram",
               "Off-grid solar power + 3.3V-to-5V solenoid switching with flyback protection", 6)
    wiring_img = IMG_WIRING if os.path.exists(IMG_WIRING) else IMG_ARCH
    if os.path.exists(wiring_img):
        s6.shapes.add_picture(wiring_img, Inches(2.83), Inches(1.22), height=Inches(4.32))
    add_card(s6, Inches(0.55), Inches(5.72), Inches(12.23), Inches(1.25),
             "Critical Electrical Engineering Details",
             [
                 ("3.3V Logic Fix:", "Nicla Vision defaults to 1.8V I/O; calling nicla::enable3V3LDO() raises pin D0 to 3.3V so the IRF520 MOSFET switches reliably."),
                 ("Flyback & Battery Safety:", "1N4007 diode across solenoid blocks inductive spikes; TP4056 protects the 18650 cell; optional MT3608 holds a crisp 5.0V rail."),
             ], title_color=BLUE, font_size=12)
    set_notes(s6, "Power comes from a 1.5W 5V solar panel through a TP4056 charger into a 2600 mAh 18650 battery. A key engineering detail was enabling the 3.3V LDO on the Nicla Vision so pin D0 can drive the MOSFET, plus adding a 1N4007 flyback diode across the solenoid.")

    # --- SLIDE 7: TINYML AI PIPELINE ---
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "6. On-Device TinyML: Edge Impulse FOMO Pipeline",
               "Real-time insect classification on a microcontroller with zero Wi-Fi", 7)
    add_card(s7, Inches(0.55), Inches(1.4), Inches(5.9), Inches(5.4),
             "Why FOMO (Faster Objects, More Objects)?",
             [
                 ("Tiny Footprint:", "Standard models like YOLO need megabytes of RAM; FOMO predicts object centroids on a compact grid, fitting inside the Nicla Vision's STM32H7 memory."),
                 ("Fast Local Inference:", "Processes 96x96 grayscale frames right on the chip (~28–30 FPS, ~33 ms inference), leaving room for mechanical actuation under 100 ms."),
                 ("Decision Rule:", "Confidence >= 80% for yellowjacket, paper_wasp, or hornet triggers Pin D0 HIGH for 250 ms; honeybee keeps gate flush."),
                 ("No-AI Baseline Toggle:", "Firmware includes a toggleable dark-pixel blob rule to test whether AI actually beats a simple optical sensor."),
             ], title_color=GREEN)
    add_card(s7, Inches(6.85), Inches(1.4), Inches(5.9), Inches(5.4),
             "~800-Image Hybrid Training Dataset",
             [
                 ("200 Honeybee Images:", "100 dorsal online photos + 100 real tunnel frames."),
                 ("150 Western Yellowjacket:", "Local California species (iNaturalist + tunnel frames)."),
                 ("150 European Paper Wasp:", "Top-down Insect Detect dataset + tunnel frames."),
                 ("150 Yellow-Legged Hornet:", "Roboflow / VespAI dorsal images + tunnel frames."),
                 ("150 Empty Tunnel Frames:", "Varying external lamp angles to teach light immunity."),
                 ("80/20 Split + Augmentation:", "Edge Impulse rotates, flips, and shifts brightness to prevent overfitting."),
             ], title_color=NAVY)
    set_notes(s7, "Instead of heavy cloud vision, I use Edge Impulse FOMO quantized to 8-bit integers. I combined public dorsal insect images with real video frames captured inside my white 3D-printed tunnel so the model learns the exact lighting.")

    # --- SLIDE 8: BENCHTOP SPEED TEST TRACK & PULLEY/WINCH SYSTEM ---
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "7. Calibrated Speed Test Track & Towing / Pulley System",
               "How the towing sled, monofilament line, spool-winch & gravity pulley deliver repeatable speeds", 8)
    if os.path.exists(IMG_TRACK):
        s8.shapes.add_picture(IMG_TRACK, Inches(0.40), Inches(1.25), width=Inches(8.20))
    add_card(s8, Inches(8.75), Inches(1.28), Inches(4.10), Inches(3.25),
             "How the Towing & Pulley System Works",
             [
                 ("White PLA Towing Sled:", "10x15x1 mm sled blends into white floor; 1–4 rear notches enable blind ID without dark ink."),
                 ("Open U-Hook Release:", "Clear 10 lb fishing line pulls the sled; when the downstream trapdoor drops, the open U-hook unhooks so the predator falls cleanly into the catch box."),
                 ("Winch or Gravity Pulley:", "3–6V TT motor winds 32/64 mm spools—or a table-edge roller pulley + coin counterweight cup achieves zero-motor pulls."),
             ], title_color=NAVY, font_size=10.8)
    add_table(s8, Inches(8.75), Inches(4.65), Inches(4.10), Inches(2.25),
              [
                  ["Speed", "50 cm Time", "Spool + Power"],
                  ["0.2 m/s", "2.50 s", "32 mm + 3V (2xAA)"],
                  ["0.5 m/s", "1.00 s", "32 mm + 6V (4xAA)"],
                  ["1.0 m/s", "0.50 s", "64 mm + 6V (4xAA)"],
              ],
              col_widths=[Inches(1.10), Inches(1.15), Inches(1.85)], font_size=10.2)
    add_card(s8, Inches(0.40), Inches(5.96), Inches(8.20), Inches(0.95),
             "Controlled Variables (120 Blind Trials)",
             [("Controls:", "Level tunnel, 50 cm tape runway (v = d/t), 45 mm camera height, steady LED ring, 80% AI threshold, 3 ambient light levels (dim, normal, bright).")],
             title_color=AMBER, bg=RGBColor(0xFF, 0xFB, 0xEB), border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=10.8)
    set_notes(s8, "To test fairly at exact speeds without live stinging insects, I built a calibrated towing track. Each preserved specimen is glued to a tiny white PLA sled with rear tactile notches for blind trials and an open U-shaped breakaway hook in front. Clear 10-pound fishing line pulls the sled across a 50 cm tape runway using either a 3–6V TT gear motor with 3D-printed 32 mm and 64 mm spools, or a zero-motor gravity pulley rig with a counterweight cup. When the downstream trapdoor drops on a predator, the open U-hook lets the sled unhook cleanly into the catch box.")

    # --- SLIDE 9: RESULTS - ACCURACY & LATENCY (TEMPLATE) ---
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "8. Results: Accuracy, Latency & Baseline Comparison",
               "UPDATE THIS SLIDE AFTER COMPLETING THE 120 BLIND TRIALS (BEFORE 2/16/2027)", 9)
    if os.path.exists(IMG_TEST):
        s9.shapes.add_picture(IMG_TEST, Inches(1.25), Inches(1.28), height=Inches(4.32))
    add_table(s9, Inches(0.55), Inches(5.72), Inches(12.23), Inches(1.22),
              [
                  ["Mode", "Honeybee Pass (60)", "Yellowjacket (20)", "Paper Wasp (20)", "Hornet (20)", "Mean Latency (ms)"],
                  ["FOMO AI (On-Device)", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter Mean +/- SD]"],
                  ["No-AI Baseline Rule", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter Mean +/- SD]"],
              ],
              col_widths=[Inches(2.4), Inches(2.0), Inches(1.95), Inches(1.95), Inches(1.7), Inches(2.23)], font_size=11)
    set_notes(s9, "NOTE FOR PARTH: After you finish running your 120 blind trials and logging them in data/blind_trials_template.csv, replace the yellow [Pending] and [Enter] cells with your real measured numbers and paste your confusion matrix chart here.")

    # --- SLIDE 10: RESULTS - SOLAR ENDURANCE (TEMPLATE) ---
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "9. Results: 3-Day Solar Battery Endurance",
               "UPDATE THIS SLIDE AFTER COMPLETING THE 3-DAY OUTDOOR/WINDOW SOLAR LOG", 10)
    add_table(s10, Inches(0.55), Inches(1.45), Inches(7.4), Inches(3.85),
              [
                  ["Day & Time", "Weather / Light", "Battery Voltage (V)", "Charging LED", "System Status"],
                  ["Day 1 — Morning", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
                  ["Day 1 — Evening", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
                  ["Day 2 — Morning", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
                  ["Day 2 — Evening", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
                  ["Day 3 — Morning", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
                  ["Day 3 — Evening", "[Enter]", "[Enter V]", "[On/Off]", "[Running]"],
              ],
              col_widths=[Inches(1.65), Inches(1.45), Inches(1.65), Inches(1.3), Inches(1.35)], font_size=11)
    add_card(s10, Inches(8.25), Inches(1.45), Inches(4.53), Inches(5.35),
             "Power Subsystem Notes",
             [
                 ("Solar Panel:", "1.5W 5V polycrystalline (100x100 mm), angled south on hive roof."),
                 ("Energy Storage:", "2600 mAh 3.7V 18650 Li-ion cell (~9.6 Wh) with TP4056 overcharge/discharge protection."),
                 ("What to Check:", "Does voltage recover during daylight hours and stay above 3.5V overnight without wall power?"),
                 ("Chart Slot:", "Insert your 3-day voltage line graph from Google Sheets/Excel here after logging."),
             ], title_color=BLUE, font_size=12.5)
    add_card(s10, Inches(0.55), Inches(5.52), Inches(7.4), Inches(1.28),
             "Engineering Observation (Fill In After Test)",
             [("Summary:", "[Enter total runtime hours, min/max voltage, and whether 1.5W solar sustained continuous operation.]")],
             title_color=AMBER, bg=RGBColor(0xFF, 0xFB, 0xEB), border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=11.5)
    set_notes(s10, "NOTE FOR PARTH: Log your battery voltage twice a day for 3 days with a multimeter and replace the placeholder cells with your real readings.")

    # --- SLIDE 11: ENGINEERING ITERATIONS & SAFETY ---
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "10. Engineering Refinements & Safety Compliance",
               "Solving real hardware bottlenecks and keeping every test 100% safe", 11)
    add_card(s11, Inches(0.55), Inches(1.4), Inches(6.0), Inches(5.4),
             "Key Design Iterations & Fixes",
             [
                 ("1. Logic Voltage Mismatch:", "Nicla Vision pins default to 1.8V—added nicla::enable3V3LDO() so D0 switches the MOSFET cleanly."),
                 ("2. Inductive Kickback:", "Added a 1N4007 flyback diode across the solenoid coil to protect the microcontroller from voltage spikes."),
                 ("3. Shadow Elimination:", "Switched to white PLA interior + diffused 5V LED ring so outdoor sunlight changes don't trigger false alarms."),
                 ("4. Wing Clearance:", "Spread-wing specimens can reach ~45 mm; planned gentle wing tucking and optional MT3608 5V boost for crisp trapdoor snap."),
             ], title_color=NAVY, font_size=13)
    add_card(s11, Inches(6.85), Inches(1.4), Inches(5.93), Inches(5.4),
             "Safety, Ethics & Disposal",
             [
                 ("Zero Live Stinging Insects:", "Only dried, preserved invertebrate specimens and 1:1 scale models are used—zero sting risk."),
                 ("Low-Voltage Electronics:", "3.7V–5V DC only, TP4056 battery protection, battery switched OFF while wiring."),
                 ("Workshop PPE & Supervision:", "Safety glasses, closed-toe shoes, and direct adult supervision during soldering, hot gluing, and 3D printing."),
                 ("Clean Disposal:", "No chemicals or biohazards; PLA scraps recycled; worn 18650 cells taken to e-waste recycling."),
             ], title_color=GREEN, bg=RGBColor(0xEC, 0xFD, 0xF5), border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=13)
    set_notes(s11, "Engineering is about solving problems as you build. I addressed the 1.8V-to-3.3V logic level, flyback diode protection, shadow control, and tunnel wing clearance—all while keeping safety first using only preserved specimens.")

    # --- SLIDE 12: CONCLUSIONS, APPLICATIONS & REFERENCES ---
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "11. Conclusions, Field Installation & References",
               "From benchtop prototype to real-world Langstroth beehive biosecurity", 12)
    if os.path.exists(IMG_HIVE):
        s12.shapes.add_picture(IMG_HIVE, Inches(0.45), Inches(1.30), width=Inches(6.45))
    add_card(s12, Inches(0.45), Inches(5.05), Inches(6.45), Inches(1.85),
             "Real-World Impact & Future Upgrades",
             [
                 ("Field Use:", "Clamps onto Langstroth hive landing boards; roof solar panel + under-porch catch box."),
                 ("Future:", "Weatherproof PETG housing, night sleep mode, and optional LoRa hornet alert."),
             ], title_color=NAVY, font_size=11.5)
    add_card(s12, Inches(7.10), Inches(1.35), Inches(5.70), Inches(5.55),
             "Key References",
             [
                 ("1.", "O'Shea-Wheller, T. A., et al. (2024). VespAI: A deep learning-based system for the detection of invasive hornets. Communications Biology, 7, 396."),
                 ("2.", "Monceau, K., Bonnard, O., & Thiéry, D. (2014). Vespa velutina: A new invasive predator of honeybees in Europe. Journal of Pest Science, 87(1), 1–16."),
                 ("3.", "UC Agriculture & Natural Resources (UC IPM). (2024). Yellowjackets and Other Social Wasps. ipm.ucanr.edu"),
                 ("4.", "Arduino Documentation. (2025). Getting Started with Arduino Nicla Vision & Object Detection."),
                 ("5.", "Edge Impulse Documentation. (2025). Object Detection with FOMO (Faster Objects, More Objects)."),
             ], title_color=BLUE, font_size=11.2)
    set_notes(s12, "In a real apiary, ApisSentry clamps onto the hive's landing board with the solar panel on the roof. Thank you for listening—I'd be happy to answer any questions about my hardware, AI model, or testing plan!")

    out_path = os.path.join(OUT_DIR, "ApisSentry_Presentation_JR-ROBO-094.pptx")
    candidates = [out_path] + [out_path.replace(".pptx", f"_v{i}.pptx") for i in range(2, 10)]
    for path in candidates:
        try:
            prs.save(path)
            print("Saved Presentation:", path)
            break
        except PermissionError:
            continue


if __name__ == "__main__":
    build_presentation()

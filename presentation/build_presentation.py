"""Build the upgraded 17-slide 16:9 SIMSEF PowerPoint Presentation for ApisSentry (JR-ROBO-094)
written in natural, crystal-clear 7th-grade human language while explaining all technical,
electrical, and AI/ML details thoroughly.
"""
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
IMG_GIF = os.path.join(IMG_DIR, "apissentry-how-it-works.gif")
IMG_WIRING = os.path.join(IMG_DIR, "apissentry-wiring-diagram.png")
IMG_PARTS_1 = os.path.join(IMG_DIR, "electronics-anatomy-power.png")
IMG_PARTS_2 = os.path.join(IMG_DIR, "electronics-anatomy-ai-actuator.png")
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


def add_header(slide, title, subtitle="", slide_num=None, total_slides=17):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.02))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.02), Inches(13.333), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = AMBER
    accent.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.50), Inches(0.12), Inches(12.2), Inches(0.82))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.bold = True
    r.font.size = Pt(23)
    r.font.color.rgb = WHITE
    if subtitle:
        p2 = tf.add_paragraph()
        r2 = p2.add_run()
        r2.text = subtitle
        r2.font.size = Pt(11.5)
        r2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    if slide_num is not None:
        ft = slide.shapes.add_textbox(Inches(0.50), Inches(7.14), Inches(11.4), Inches(0.28))
        fp = ft.text_frame.paragraphs[0]
        fr = fp.add_run()
        fr.text = "ApisSentry (JR-ROBO-094)  |  Parth Rakshit (Grade 7)  |  Cope Middle School  |  SIMSEF 2026–2027"
        fr.font.size = Pt(9.5)
        fr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        fp2 = slide.shapes.add_textbox(Inches(11.8), Inches(7.14), Inches(1.05), Inches(0.28)).text_frame.paragraphs[0]
        fp2.alignment = PP_ALIGN.RIGHT
        fr2 = fp2.add_run()
        fr2.text = f"{slide_num} / {total_slides}"
        fr2.font.bold = True
        fr2.font.size = Pt(10)
        fr2.font.color.rgb = NAVY


def add_card(slide, x, y, w, h, title, bullets, title_color=NAVY, bg=LIGHT_BG, border_color=BORDER, font_size=13.0):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = border_color
    card.line.width = Pt(1.2)
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.16)
    tf.margin_right = Inches(0.16)
    tf.margin_top = Inches(0.12)
    tf.margin_bottom = Inches(0.08)

    p0 = tf.paragraphs[0]
    p0.space_after = Pt(5)
    r0 = p0.add_run()
    r0.text = title
    r0.font.bold = True
    r0.font.size = Pt(15)
    r0.font.color.rgb = title_color

    for lead, body in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(4.5)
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


def add_table(slide, x, y, w, h, data, col_widths=None, font_size=11.0, center_cols_from=1):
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
            p.alignment = PP_ALIGN.CENTER if (c_idx >= center_cols_from or r_idx == 0) else PP_ALIGN.LEFT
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
    TOTAL = 17

    # =========================================================================
    # SLIDE 1: TITLE
    # =========================================================================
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
    set_notes(s1, "Hi, my name is Parth Rakshit, a 7th grader at Cope Middle School. My project is ApisSentry—a solar-powered smart AI camera tunnel that guards honeybee hives from attacking wasps and hornets.")

    # =========================================================================
    # SLIDE 2: THE PROBLEM IN PLAIN LANGUAGE
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "1. The Problem: Protecting Honeybees in California",
               "Why beehives need a smart, off-grid guard right at the front door", 2, TOTAL)
    add_card(s2, Inches(0.50), Inches(1.35), Inches(6.0), Inches(5.5),
             "Why Honeybees Need Help Right Now",
             [
                 ("Our Food Depends on Bees:", "Honeybees pollinate about 1 out of every 3 bites of food we eat."),
                 ("Local Wasps Attack Today:", "Every summer and fall in Southern California, native Western yellowjackets and invasive European paper wasps raid hives to steal honey and kill bees."),
                 ("New Hornet Threat:", "Invasive yellow-legged hornets (Vespa velutina) reached the U.S. in 2023, and California farm inspectors are working hard to keep them out of our orchards."),
                 ("One Front Door:", "Every bee and attacking pest has to walk or fly through the hive's narrow front entrance slot."),
             ], title_color=NAVY)
    add_card(s2, Inches(6.80), Inches(1.35), Inches(6.0), Inches(5.5),
             "Why Current Solutions Don't Work Well",
             [
                 ("Poison Sprays:", "Can harm the honeybees and ruin the honey."),
                 ("Sugar & Sticky Traps:", "Cannot tell bugs apart—they accidentally trap and drown helpful native bees."),
                 ("Normal Wi-Fi Cameras:", "Orchards usually have no Wi-Fi and no wall outlets, and sending video to the cloud takes over half a second—too slow to stop a fast wasp."),
                 ("My Project Question:", "Scientists have built hornet detectors (like VespAI) and hive-gate patents—can one low-cost, solar-powered AI camera protect a hive from both local wasps and invasive hornets all by itself, and how fast?"),
             ], title_color=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), border_color=RGBColor(0xFC, 0xA5, 0xA5))
    set_notes(s2, "Honeybees pollinate a third of our food, but local yellowjackets and paper wasps raid Southern California hives every fall, and invasive yellow-legged hornets threaten our orchards. Traps kill good bees by mistake, and orchards don't have Wi-Fi or wall outlets.")

    # =========================================================================
    # SLIDE 3: ENGINEERING GOAL, HYPOTHESIS & PLAIN-ENGLISH TARGETS
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "2. My Engineering Goal, Hypothesis & Design Targets",
               "Clear, measurable goals I set before building the prototype", 3, TOTAL)
    add_card(s3, Inches(0.50), Inches(1.30), Inches(12.33), Inches(2.25),
             "Engineering Question & Hypothesis",
             [
                 ("Question:", "Can a small, solar-powered Arduino camera tell a honeybee apart from three hive predators (Western yellowjackets, European paper wasps, and yellow-legged hornets) fast enough to flip a ceiling-sealing diverter gate before they fly inside?"),
                 ("Hypothesis:", "If I train a small AI model (FOMO) on an Arduino Nicla Vision inside a tunnel lit by a steady white LED ring, then the gate will flip UP to seal the ceiling on >= 90% of wasps and hornets in under 100 milliseconds (stretch goal: 60 ms) and block < 5 of 100 honeybees, because the AI runs right on the chip with zero Wi-Fi delay."),
             ], title_color=BLUE, font_size=12.8)
    add_table(s3, Inches(0.50), Inches(3.75), Inches(12.33), Inches(3.15),
              [
                  ["Design Goal", "My Target", "How I Test It (In Plain English)"],
                  ["Catch Attacking Pests", ">= 90% caught", "60 blind runs with real preserved predators (20 of each species)"],
                  ["Let Honeybees In Safely", "< 5% blocked (< 3 of 60)", "60 blind honeybee runs (trapdoor stays flat like a bridge)"],
                  ["Reaction Speed", "< 100 ms (Stretch: 60 ms)", "Arduino timer in milliseconds + phone slow-motion video"],
                  ["Why Use AI? (AI vs. Size Rule)", "AI beats a 'No-AI Size Rule'", "Compare smart AI against a basic rule that drops the gate on ANY big dark shape (which gets fooled because bees & yellowjackets are the same size!)"],
                  ["Run on Solar Power", "3 days off-grid", "Measure battery voltage morning & night with a multimeter"],
              ],
              col_widths=[Inches(2.9), Inches(2.5), Inches(6.93)], font_size=11.2, center_cols_from=1)
    set_notes(s3, "Notice row 4 in my table: a judge might ask, 'Why use AI instead of a simple motion or shadow sensor that closes on big bugs?' Because yellowjackets and honeybees are almost the exact same size! So I compare my AI against a simple 'No-AI Size Rule' to prove AI is really needed.")

    # =========================================================================
    # SLIDE 4: THE 4 BUGS MY CAMERA LEARNS
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "3. The 4 Insects My AI Camera Learns to Tell Apart",
               "Protecting hives from local Southern California wasps today AND invasive hornets tomorrow", 4, TOTAL)
    add_table(s4, Inches(0.50), Inches(1.38), Inches(12.33), Inches(4.25),
              [
                  ["AI Label", "Insect Name", "Why It Matters in CA", "What the Gate Does", "How the Camera Tells Them Apart (Top View)"],
                  ["honeybee", "Western Honeybee\n(Apis mellifera)", "Helpful crop pollinator", "KEEP GATE FLAT\n(Safe Pass Into Hive)", "12–15 mm, fuzzy body, thicker waist, softer dull stripes"],
                  ["yellowjacket", "Western Yellowjacket\n(Vespula pensylvanica)", "#1 local wasp raiding\nSoCal hives right now", "FLIP GATE UP (31°)\n(Seals Hive & Deflects Down)", "12–16 mm (same size as a bee!), smooth shiny body, super sharp bright/dark stripes"],
                  ["paper_wasp", "European Paper Wasp\n(Polistes dominula)", "Invasive wasp common\nin CA yards & groves", "FLIP GATE UP (31°)\n(Seals Hive & Deflects Down)", "14–18 mm, skinny body, super thin pinched waist, long back legs"],
                  ["hornet", "Yellow-Legged Hornet\n(Vespa velutina)", "High-alert invasive pest\nwatched by CA officials", "FLIP GATE UP (31°)\n(Seals Hive & Deflects Down)", "20–25 mm (much bigger), dark chest, bright band near tail tip"],
              ],
              col_widths=[Inches(1.45), Inches(2.4), Inches(2.2), Inches(1.95), Inches(4.33)], font_size=11.2)
    add_card(s4, Inches(0.50), Inches(5.82), Inches(12.33), Inches(1.15),
             "Does Checking 4 Bugs Instead of 2 Slow Down the Camera?",
             [("No — It Stays Just as Fast!", "Once the Arduino scans a photo, checking for 4 insect types instead of 2 takes less than half a thousandth of a second (< 0.0005 seconds) extra. That lets ApisSentry stop local Redlands wasps right away without losing speed!")],
             title_color=GREEN, bg=RGBColor(0xEC, 0xFD, 0xF5), border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=12.0)
    set_notes(s4, "Checking for 4 bugs instead of 2 adds less than half a millisecond—basically zero extra time—because the AI scans the picture once and checks all 4 bug shapes in the same step.")

    # =========================================================================
    # SLIDE 5: 3D MECHANICAL DESIGN & CUTAWAY ASSEMBLY
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "4. 3D-Printed Tunnel & Flip-Up Diverter Design (v2)",
               "Camera scans first -> 80 mm runway -> gate flips UP 31° to seal ceiling & bounce flying pests down", 5, TOTAL)
    if os.path.exists(IMG_3D):
        s5.shapes.add_picture(IMG_3D, Inches(0.40), Inches(1.52), width=Inches(8.15))
    add_card(s5, Inches(8.70), Inches(1.28), Inches(4.15), Inches(5.65),
             "How the Physical Tunnel Works",
             [
                 ("1. Camera Tower First:", "Holds the Arduino camera 45 mm above the white floor with a bright white LED ring for shadow-free photos."),
                 ("2. Flip-Up Diverter Gate (v2):", "Instead of dropping down (where flying hornets could fly over the hole!), the red gate flips UP 31° to the ceiling—100% sealing the hive AND bouncing pests down!"),
                 ("3. One-Way V-Funnel:", "Pests slide down through a V-shaped funnel into the ventilated catch box so they can't fly back out."),
                 ("4. Side Electronics Box:", "Holds battery, charger, 5V booster, and MOSFET switch neatly on the side."),
                 ("5. White Towing Sled:", "Pulls preserved bugs safely on fishing line during bench testing."),
             ], title_color=NAVY, font_size=11.0)
    set_notes(s5, "Here is my Version 2 3D design. At first I planned a downward-dropping trapdoor, but I realized a flying hornet could just fly right over a hole in the floor! So I redesigned the gate to flip UP 31 degrees all the way to the ceiling—sealing 100% of the hive doorway while deflecting flying pests downward through a one-way V-funnel into the catch box.")

    # =========================================================================
    # SLIDE 6: ANIMATED HOW-IT-WORKS SLIDE (PLAYS LIVE IN SLIDE SHOW!)
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "5. Live Animation: How ApisSentry Protects the Hive",
               "Press F5 (Slide Show Mode) to watch both a safe Honeybee pass and a Hornet interception!", 6, TOTAL)
    if os.path.exists(IMG_GIF):
        s6.shapes.add_picture(IMG_GIF, Inches(0.45), Inches(1.22), width=Inches(8.65))
    add_card(s6, Inches(9.25), Inches(1.25), Inches(3.62), Inches(2.70),
             "Scene 1: Honeybee (Safe!)",
             [
                 ("Step 1:", "Bee enters under the white LED ring."),
                 ("Step 2:", "AI recognizes honeybee in ~33 ms."),
                 ("Step 3:", "Pin D0 stays OFF -> gate lies flat (sealing catch box) -> bee flies/walks into hive!"),
             ], title_color=GREEN, bg=RGBColor(0xEC, 0xFD, 0xF5), border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=11.2)
    add_card(s6, Inches(9.25), Inches(4.12), Inches(3.62), Inches(2.85),
             "Scene 2: Flying Hornet (Blocked!)",
             [
                 ("Step 1:", "Flying hornet enters high in tunnel."),
                 ("Step 2:", "AI is >=80% sure -> D0 sends 3.3V -> 5V solenoid flips gate UP 31° to ceiling stop!"),
                 ("Step 3:", "Hive is 100% sealed! Angled gate bounces hornet down through One-Way V-Funnel -> snaps flat!"),
             ], title_color=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), border_color=RGBColor(0xFC, 0xA5, 0xA5), font_size=11.0)
    set_notes(s6, "In Slide Show mode, this animation loops through both cases: first, a honeybee walks under the camera, the AI recognizes it, and the red trapdoor stays flat so the bee walks right into the hive. Second, a hornet enters, Pin D0 sends a 3.3-volt signal to the switch, the 5-volt magnet pulls the trapdoor open, the hornet falls into the catch box, and the spring snaps the floor flat again.")

    # =========================================================================
    # SLIDE 7: COMPLETE WIRING DIAGRAM (WITH SIMPLE HUMAN-LANGUAGE LABELS)
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "6. Complete Wiring Diagram (What Every Wire & Part Does)",
               "Red = +5V Power  |  Black = Ground (GND)  |  Yellow = 3.3V 'Drop the Gate!' Trigger Signal", 7, TOTAL)
    if os.path.exists(IMG_WIRING):
        s7.shapes.add_picture(IMG_WIRING, Inches(2.65), Inches(1.18), height=Inches(4.35))
    add_card(s7, Inches(0.50), Inches(5.62), Inches(12.33), Inches(1.38),
             "3 Smart Wiring Tricks I Learned While Designing This Circuit (In Plain English)",
             [
                 ("1. Turning Up the Trigger Pin (1.8V -> 3.3V):", "By default, the Arduino's signal pin only puts out 1.8 volts (too weak to flip our MOSFET switch), so one line of code (enable3V3LDO) turns it up to 3.3 volts."),
                 ("2. One-Way Spark Blocker (1N4007 Diode):", "When an electromagnet shuts off, leftover electricity tries to bounce backward—this tiny one-way valve blocks that spark so it can't fry the Arduino."),
                 ("3. Steady 5-Volt Booster (MT3608):", "As a 3.7V battery drains, a magnet pulls slower—the booster holds power at a steady 5.0V so the trapdoor always snaps fast."),
             ], title_color=BLUE, font_size=11.0)
    set_notes(s7, "Every part on this wiring diagram shows its plain-English job right underneath its name. And at the bottom are three real electronics tricks I learned: turning the Arduino trigger pin up from 1.8 volts to 3.3 volts, adding a one-way diode across the magnet to stop reverse sparks, and using a 5-volt booster so the trapdoor never gets sluggish.")

    # =========================================================================
    # SLIDE 8: PLAIN-LANGUAGE PARTS TABLE (WHAT EACH PART MEANS)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "7. Every Part in ApisSentry — Explained in Simple Language",
               "What each component is, which exact model we use, and its job in everyday words", 8, TOTAL)
    add_table(s8, Inches(0.45), Inches(1.25), Inches(12.43), Inches(5.70),
              [
                  ["Everyday Nickname", "Exact Part We Use", "What It Does in Plain Human Language"],
                  ["The AI Brain & Eye", "Arduino Nicla Vision (ABX00051)", "A tiny computer with a built-in camera that takes 96x96 photos and runs our AI bug-detector right on the chip (no Wi-Fi needed)."],
                  ["Shadow-Free Light", "Adafruit 5V Cool White LED Ring (#5138)", "A circle of bright white LEDs around the camera lens so the tunnel looks the exact same day, night, or in shade."],
                  ["Electronic Power Switch", "IRF520 MOSFET Driver Module", "Acts like a super-fast light switch: lets the Arduino's tiny 3.3V trigger pin turn on the heavy-duty 5V magnet."],
                  ["Electric Magnet Puller", "5V Mini Push-Pull Solenoid (#412)", "A copper coil magnet with a metal plunger and spring—when 5V hits it, it pulls a bottom lever tab to flip the diverter gate UP to the ceiling, then gravity + spring snap it flat."],
                  ["One-Way Spark Valve", "1N4007 Flyback Diode", "A tiny one-way gate wired across the magnet wires (silver stripe toward +5V) that absorbs reverse electric kickback when the magnet turns off."],
                  ["Roof Solar Generator", "1.5W 5V Solar Panel (100x100 mm)", "Sits on top of the beehive roof and turns sunlight into 5-volt electricity to recharge the battery all day."],
                  ["Smart Battery Guard", "TP4056 USB-C Charger Module", "Safely feeds solar power into our rechargeable battery and automatically stops overcharging or draining too low."],
                  ["Backup Fuel Tank", "3.7V 18650 Li-Ion Battery (2600 mAh)", "A rechargeable flashlight-style battery that stores enough energy to run the gate overnight and on cloudy days."],
                  ["5-Volt Pressure Booster", "MT3608 5V Step-Up Boost Converter", "Steps the battery's 3.7V up to a steady 5.0V (adjusted with a tiny brass screw) so the magnet always snaps at full speed."],
              ],
              col_widths=[Inches(2.35), Inches(3.25), Inches(6.83)], font_size=10.3, center_cols_from=3)
    set_notes(s8, "This table translates every electronic part name into everyday language—from the AI Brain and Shadow-Free Light to the Electronic Power Switch, One-Way Spark Valve, Smart Battery Guard, and 5-Volt Booster.")

    # =========================================================================
    # SLIDE 9: INSIDE OUR ELECTRONICS (PART 1 — SOLAR & BATTERY PARTS)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "8. Close-Up Part Guide (1 of 2): Solar Power & Battery Boards",
               "Green 'WE USE' tags mark the exact pads, wires, and tuning screw used in ApisSentry", 9, TOTAL)
    if os.path.exists(IMG_PARTS_1):
        s9.shapes.add_picture(IMG_PARTS_1, Inches(1.30), Inches(1.16), height=Inches(5.85))
    set_notes(s9, "Here is a close-up look at the four power parts we use. Notice on Card 4 (the MT3608 5V Booster), there is a tiny brass screw—before plugging in the Arduino, we turn that screw while checking with a multimeter until the output reads exactly 5.0 volts.")

    # =========================================================================
    # SLIDE 10: INSIDE OUR ELECTRONICS (PART 2 — AI CAMERA, LIGHT & SWITCH)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, "9. Close-Up Part Guide (2 of 2): AI Camera, Light & Magnet Switch",
               "Exact pins we connect (VIN, GND, Pin D0, SIG, V+/V-) and the 1N4007 silver-stripe direction", 10, TOTAL)
    if os.path.exists(IMG_PARTS_2):
        s10.shapes.add_picture(IMG_PARTS_2, Inches(1.30), Inches(1.16), height=Inches(5.85))
    set_notes(s10, "And here are the four detection and trapdoor parts. On the Arduino Nicla Vision, we only need three pins: VIN for 5V power, GND, and Pin D0 to send the 3.3V trigger signal. And on Card 8, you can see the 1N4007 diode wired across the two solenoid wires with its silver stripe facing the red +5V wire.")

    # =========================================================================
    # SLIDE 11: HOW THE AI THINKING WORKS (IN SIMPLE HUMAN LANGUAGE)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, "10. How Our On-Chip AI Works (And Why a Simple Sensor Fails)",
               "Understanding TinyML, FOMO center-dot tracking, and our 'No-AI Size Rule' comparison", 11, TOTAL)
    add_card(s11, Inches(0.50), Inches(1.35), Inches(6.05), Inches(5.5),
             "Why We Use FOMO Instead of Normal AI (Like YOLO)",
             [
                 ("Big AI Won't Fit on a Tiny Chip:", "Famous AI models like YOLO draw full 4-corner boxes and need huge computer memory—they cannot fit inside a tiny battery-powered Arduino."),
                 ("How FOMO Works (Center-Dot Heatmap):", "FOMO stands for Faster Objects, More Objects. Instead of heavy boxes, it splits the 96x96 photo into a tiny grid and finds the center dot of each bug!"),
                 ("30x Lighter & Super Fast:", "Shrinking the numbers to 8-bit whole numbers (INT8) makes our whole AI brain under 200 KB—so it thinks in ~33 milliseconds (~28–30 frames per second) with zero Wi-Fi!"),
                 ("80% Confidence Rule:", "The trapdoor only drops when the AI is at least 80% sure it sees a yellowjacket, paper wasp, or hornet."),
             ], title_color=GREEN, font_size=12.2)
    add_card(s11, Inches(6.80), Inches(1.35), Inches(6.03), Inches(5.5),
             "What Is Our 'No-AI Size Rule' Comparison?",
             [
                 ("The Judge Question:", "A fair question is: 'Do you really need AI? Couldn't a simple camera rule just drop the gate whenever ANY big dark bug walks over the white floor?'"),
                 ("How My No-AI Test Switch Works:", "I added a switch in my Arduino code that turns AI OFF and simply counts dark pixels on the white floor—if a dark shape is bigger than a set cutoff, it drops the gate."),
                 ("Why the Simple Rule Gets Fooled:", "A giant hornet is bigger than a bee, BUT a local Western yellowjacket (12–16 mm) is the EXACT same size as a honeybee (12–15 mm)!"),
                 ("What AI Sees That Size Misses:", "FOMO AI looks at stripe sharpness, fuzzy vs. shiny bodies, and thin pinched waists—not just size!"),
             ], title_color=BLUE, font_size=12.2)
    set_notes(s11, "This slide answers two huge questions in simple terms: First, why FOMO? Because it tracks the center dot of a bug instead of heavy bounding boxes, so it fits in under 200 kilobytes on our Arduino. Second, what is the No-AI Size Rule? It's a simple test mode in my code that just drops the gate on big dark shapes—proving why a dumb size sensor fails when yellowjackets and honeybees are the exact same size!")

    # =========================================================================
    # SLIDE 12: COMPLETE AI / ML DEEP DIVE (MODEL, DATA SOURCES, TRAINING, ACCURACY)
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, "11. AI / ML Deep Dive: Model Specs, Dataset Sources & Training",
               "Complete details on which ML model we use, where the ~800 images come from, and how we measure accuracy", 12, TOTAL)
    add_table(s12, Inches(0.45), Inches(1.28), Inches(5.95), Inches(5.62),
              [
                  ["AI / ML Setting", "Exact Choice in ApisSentry"],
                  ["Platform & Framework", "Edge Impulse Studio -> TensorFlow Lite Micro (C++)"],
                  ["Object Detection Model", "FOMO (Faster Objects, More Objects)"],
                  ["Base Feature Network", "MobileNetV2 (alpha = 0.35, lightweight vision backbone)"],
                  ["Image Input Format", "96 x 96 pixels, Grayscale (focuses on stripes & shape)"],
                  ["Model Compression", "8-bit Integer Quantization (INT8) — < 200 KB RAM"],
                  ["Classes (4 Bugs + Empty)", "honeybee, yellowjacket, paper_wasp, hornet (+ empty)"],
                  ["Train / Test Split", "80% Training (~640 photos) / 20% Testing (~160 held-out)"],
                  ["Training Settings", "60 Epochs, Learning Rate = 0.001, Data Augmentation ON"],
                  ["Trigger Threshold", ">= 0.80 (80% sure) on any predator -> Drop Trapdoor"],
                  ["Speed & Target Accuracy", "~33 ms (~28–30 FPS) | Goal: >=90% catch, <5% bee block"],
              ],
              col_widths=[Inches(2.25), Inches(3.70)], font_size=10.3, center_cols_from=2)
    add_card(s12, Inches(6.60), Inches(1.28), Inches(6.28), Inches(3.48),
             "Where We Got the ~800 Photos (50/50 Hybrid Dataset)",
             [
                 ("Why Mix Online + Real Tunnel Photos?", "Online photos teach variety in bug poses, while real tunnel photos teach our exact white PLA floor and 5V LED ring brightness!"),
                 ("~400 Public Science Photos (Top-Down Only):", "• Hornets: Roboflow Universe & VespAI Open Dataset (2024)\n  • Bees & Paper Wasps: Zenodo 'Insect Detect' overhead dataset\n  • CA Yellowjackets: iNaturalist Research-Grade (Vespula pensylvanica)"),
                 ("~400 Real Tunnel Frames (My Nicla Vision):", "10-second USB-C video clips sliding preserved bugs through my tunnel (100 bee, 50 yellowjacket, 50 paper wasp, 50 hornet) + 150 empty-tunnel frames with shifting outside light."),
             ], title_color=NAVY, font_size=10.8)
    add_card(s12, Inches(6.60), Inches(4.90), Inches(6.28), Inches(2.00),
             "Two Ways We Measure AI Accuracy",
             [
                 ("1. Computer Test Accuracy (20% Held-Out Set):", "Edge Impulse F1-Score & Confusion Matrix on ~160 unseen test photos -> [Enter % after training]."),
                 ("2. Real Physical Tunnel Accuracy (120 Blind Runs):", "Actual catch % on moving sleds at 0.2, 0.5, and 1.0 m/s -> [Enter % after bench testing] (Target: >= 90% pests caught, > 95% bees safe)."),
             ], title_color=AMBER, bg=RGBColor(0xFF, 0xFB, 0xEB), border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=10.8)
    set_notes(s12, "This slide has every AI and Machine Learning detail judges look for: we use Edge Impulse FOMO built on MobileNetV2 0.35, quantized to INT8 on 96x96 grayscale images. We built an 800-image hybrid dataset—half from public top-down science datasets (Roboflow/VespAI, Zenodo Insect Detect, and iNaturalist) and half recorded inside our own 3D-printed tunnel—split 80% for training and 20% for testing with data augmentation.")

    # =========================================================================
    # SLIDE 13: BENCHTOP SPEED TEST TRACK & PULLEY / WINCH SYSTEM
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header(s13, "12. Benchtop Speed Test Track & Towing / Pulley System",
               "How we pull preserved bugs safely at exact flight/crawling speeds (0.2, 0.5, and 1.0 m/s)", 13, TOTAL)
    if os.path.exists(IMG_TRACK):
        s13.shapes.add_picture(IMG_TRACK, Inches(0.40), Inches(1.25), width=Inches(8.20))
    add_card(s13, Inches(8.75), Inches(1.28), Inches(4.10), Inches(3.25),
             "How the Towing & Pulley Rig Works",
             [
                 ("White PLA Towing Sled:", "10x15x1 mm sled blends into the white floor; 1–4 tiny notches on the back let us run blind tests without dark ink labels."),
                 ("Open U-Hook Release:", "Clear 10 lb fishing line passes through a tiny 1.5 mm notch; when the gate flips UP, the sled hits the angled shield, unhooks, and slides into the catch box!"),
                 ("Motor Winch or Gravity Pulley:", "A 3–6V TT motor winds 32/64 mm spools—or a table-edge roller pulley + coin cup pulls with zero motor."),
             ], title_color=NAVY, font_size=10.8)
    add_table(s13, Inches(8.75), Inches(4.65), Inches(4.10), Inches(2.25),
              [
                  ["Speed", "50 cm Time", "Spool + Power"],
                  ["0.2 m/s", "2.50 s", "32 mm + 3V (2xAA)"],
                  ["0.5 m/s", "1.00 s", "32 mm + 6V (4xAA)"],
                  ["1.0 m/s", "0.50 s", "64 mm + 6V (4xAA)"],
              ],
              col_widths=[Inches(1.10), Inches(1.15), Inches(1.85)], font_size=10.2)
    add_card(s13, Inches(0.40), Inches(5.96), Inches(8.20), Inches(0.95),
             "What Stays Constant in Every Trial (Controlled Variables)",
             [("Controls:", "Flat tunnel, 50 cm painter's-tape runway (Speed = Distance / Time), 45 mm camera height, steady white LED ring, 80% AI cutoff.")],
             title_color=AMBER, bg=RGBColor(0xFF, 0xFB, 0xEB), border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=10.8)
    set_notes(s13, "Here is how my speed test track works. Each preserved bug rides on a tiny white 3D-printed sled pulled by clear fishing line across a 50 cm tape runway. An open U-hook on the front lets the sled unhook and drop cleanly into the catch box whenever the trapdoor opens.")

    # =========================================================================
    # SLIDE 14: RESULTS - ACCURACY & REACTION SPEED (DATA TEMPLATE)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_header(s14, "13. Results: Catch Accuracy, Speed & AI vs. Size Rule",
               "FILL IN AFTER RUNNING THE 120 BLIND TRIALS (BEFORE 2/16/2027)", 14, TOTAL)
    if os.path.exists(IMG_TEST):
        s14.shapes.add_picture(IMG_TEST, Inches(1.25), Inches(1.25), height=Inches(4.30))
    add_table(s14, Inches(0.50), Inches(5.68), Inches(12.33), Inches(1.25),
              [
                  ["Test Mode", "Honeybees Safe (60)", "Yellowjackets (20)", "Paper Wasps (20)", "Hornets (20)", "Avg Reaction (ms)"],
                  ["Smart FOMO AI (On-Chip)", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter Avg +/- SD]"],
                  ["Simple No-AI Size Rule", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter %]", "[Enter Avg +/- SD]"],
              ],
              col_widths=[Inches(2.5), Inches(2.0), Inches(1.95), Inches(1.95), Inches(1.7), Inches(2.23)], font_size=10.8)
    set_notes(s14, "NOTE FOR PARTH: Once you run your 120 blind trials, type your real percentages and millisecond times into these yellow boxes!")

    # =========================================================================
    # SLIDE 15: RESULTS - 3-DAY SOLAR BATTERY TEST (DATA TEMPLATE)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_header(s15, "14. Results: 3-Day Off-Grid Solar Battery Test",
               "FILL IN AFTER LOGGING BATTERY VOLTAGE MORNING & EVENING FOR 3 DAYS", 15, TOTAL)
    add_table(s15, Inches(0.50), Inches(1.42), Inches(7.45), Inches(3.85),
              [
                  ["Day & Time", "Sunlight / Weather", "Battery Voltage (V)", "Charger LED", "Gate Working?"],
                  ["Day 1 — Morning", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
                  ["Day 1 — Evening", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
                  ["Day 2 — Morning", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
                  ["Day 2 — Evening", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
                  ["Day 3 — Morning", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
                  ["Day 3 — Evening", "[Enter]", "[Enter V]", "[Red/Blue]", "[Yes]"],
              ],
              col_widths=[Inches(1.65), Inches(1.55), Inches(1.65), Inches(1.3), Inches(1.3)], font_size=11)
    add_card(s15, Inches(8.20), Inches(1.42), Inches(4.63), Inches(5.38),
             "How We Check Solar Endurance",
             [
                 ("Full Battery:", "About 4.1V to 4.2V right after sunny charging."),
                 ("Healthy Range:", "Stays between 3.6V and 4.2V across day and night while MT3608 boosts output to a steady 5.0V."),
                 ("TP4056 Safety Cutoff:", "Automatically protects the battery if it ever drops near 3.0V."),
                 ("Graph Slot:", "Paste your 3-day voltage line chart here after testing!"),
             ], title_color=BLUE, font_size=12.2)
    add_card(s15, Inches(0.50), Inches(5.48), Inches(7.45), Inches(1.32),
             "My 3-Day Solar Summary (Fill In After Test)",
             [("Result:", "[Write lowest voltage overnight, highest daytime voltage, and confirm continuous operation with no wall plug.]")],
             title_color=AMBER, bg=RGBColor(0xFF, 0xFB, 0xEB), border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=11.5)
    set_notes(s15, "NOTE FOR PARTH: Measure across the battery leads with a multimeter twice a day for 3 days and record the voltages here.")

    # =========================================================================
    # SLIDE 16: ENGINEERING PROBLEMS SOLVED & SAFETY
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    add_header(s16, "15. Problems I Solved While Designing & Safety Rules",
               "Real hardware challenges fixed during engineering + 100% safe benchtop testing", 16, TOTAL)
    add_card(s16, Inches(0.50), Inches(1.38), Inches(6.05), Inches(5.45),
             "4 Engineering Problems & How I Fixed Them",
             [
                 ("1. Major Redesign (v1 Drop-Down -> v2 Flip-Up Gate):", "In v1, the floor swung down—meaning a flying hornet could fly right over the hole into the hive! In v2, I lengthened the tunnel to 200 mm and made the gate flip UP 31° to seal the ceiling and deflect flying pests into a One-Way V-Funnel!"),
                 ("2. Weak Trigger Signal (1.8V -> 3.3V):", "Turned on the Arduino's 3.3V mode (enable3V3LDO) so Pin D0 switches the MOSFET reliably."),
                 ("3. Reverse Magnet Sparks:", "Added a 1N4007 one-way diode across the magnet wires to block turn-off spikes."),
                 ("4. Shadows & 44 mm Wing Width:", "White PLA + 5V LED ring stop shadow errors; tucked specimen wings slightly to clear the 44 mm walls."),
             ], title_color=NAVY, font_size=11.6)
    add_card(s16, Inches(6.80), Inches(1.38), Inches(6.03), Inches(5.45),
             "How I Kept Everything Safe",
             [
                 ("Zero Live Stinging Bugs:", "I only use dried, non-living preserved insect specimens and 1:1 models—zero chance of stings!"),
                 ("Safe Low Voltage Only:", "Everything runs on 3.7V to 5V DC (like a USB power bank) with a TP4056 battery protection chip."),
                 ("Adult Supervision & Gear:", "Safety glasses, closed-toe shoes, battery switched OFF while wiring, and parent supervision for soldering & 3D printing."),
                 ("Eco-Friendly Cleanup:", "No chemicals or biohazards; PLA scraps recycled; old batteries go to e-waste recycling."),
             ], title_color=GREEN, bg=RGBColor(0xEC, 0xFD, 0xF5), border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=12.3)
    set_notes(s16, "Judges love seeing real problems solved along the way—like fixing the 1.8V trigger level, blocking reverse magnet sparks with a diode, stopping shadow errors, and checking 44 mm wing clearance—all with zero live stinging insects.")

    # =========================================================================
    # SLIDE 17: CONCLUSIONS, BEEHIVE INSTALLATION & REFERENCES
    # =========================================================================
    s17 = prs.slides.add_slide(blank)
    add_header(s17, "16. Real-World Beehive Installation, Conclusions & References",
               "How ApisSentry mounts onto a real Langstroth beehive in an orchard or backyard", 17, TOTAL)
    if os.path.exists(IMG_HIVE):
        s17.shapes.add_picture(IMG_HIVE, Inches(0.45), Inches(1.28), width=Inches(6.45))
    add_card(s17, Inches(0.45), Inches(5.02), Inches(6.45), Inches(1.92),
             "Where It Installs & Future Upgrades",
             [
                 ("Front Porch Mount:", "Screws right onto a Langstroth hive's front landing board; solar panel sits on the roof and trapped pests fall into the under-porch catch box."),
                 ("Next Upgrades:", "Weatherproof PETG shell for rain, nighttime sleep mode to save battery, and optional radio alert when a hornet is caught."),
             ], title_color=NAVY, font_size=11.0)
    add_card(s17, Inches(7.10), Inches(1.30), Inches(5.73), Inches(5.64),
             "Bibliography & Data Sources",
             [
                 ("1.", "O'Shea-Wheller, T. A., et al. (2024). VespAI: A deep learning-based system for the detection of invasive hornets. Communications Biology, 7, 396."),
                 ("2.", "Monceau, K., Bonnard, O., & Thiéry, D. (2014). Vespa velutina: A new invasive predator of honeybees in Europe. Journal of Pest Science, 87(1), 1–16."),
                 ("3.", "UC Agriculture & Natural Resources (UC IPM). (2024). Yellowjackets and Other Social Wasps. ipm.ucanr.edu"),
                 ("4.", "Arduino Documentation. (2025). Getting Started with Arduino Nicla Vision & Object Detection."),
                 ("5.", "Edge Impulse Documentation. (2025). Object Detection with FOMO (Faster Objects, More Objects)."),
                 ("6.", "Public Training Datasets: Roboflow Universe / VespAI, Zenodo 'Insect Detect' (2023), and iNaturalist Research-Grade Exports."),
             ], title_color=BLUE, font_size=10.8)
    set_notes(s17, "In the field, ApisSentry bolts right onto the front landing board of a standard Langstroth beehive, with the solar panel on the roof and the ventilated catch box hanging underneath. Thank you, and I would love to answer your questions!")

    out_path = os.path.join(OUT_DIR, "ApisSentry_Presentation_JR-ROBO-094.pptx")
    candidates = [out_path] + [out_path.replace(".pptx", f"_v{i}.pptx") for i in range(2, 12)]
    for path in candidates:
        try:
            prs.save(path)
            print("Saved Presentation:", path)
            break
        except PermissionError:
            continue


if __name__ == "__main__":
    build_presentation()

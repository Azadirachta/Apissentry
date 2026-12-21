"""Build the SIMSEF Engineering Quad Chart (PDF + editable 1-slide PPTX)
written in clear, natural 7th-grade human language while including all required
technical details (key hardware parts + complete AI/ML model, data sources,
training settings, and testing matrix) inside Q2.
"""
import os
from PIL import Image
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(REPO_DIR, "docs", "images")
OUT_DIR = os.path.join(REPO_DIR, "presentation")
os.makedirs(OUT_DIR, exist_ok=True)

IMG_HIVE = os.path.join(IMG_DIR, "apissentry-beehive-mount.png")
IMG_3D = os.path.join(IMG_DIR, "apissentry-3d-render.png")
IMG_WIRE = os.path.join(IMG_DIR, "apissentry-wiring-diagram.png")
IMG_TEST = os.path.join(IMG_DIR, "test-track-and-matrix.png")
IMG_ARCH = os.path.join(IMG_DIR, "system-architecture.png")

TITLE = "ApisSentry: Can an Arduino with an AI Camera Protect Honeybees from Local Wasps and Invasive Hornets?"
PROJECT_ID = "JR-ROBO-094"
SUBTITLE = "Parth Rakshit (Grade 7) | Cope Middle School, Redlands USD | Category 19: Robotics & Intelligent Machines (Engineering Project)"


def build_pdf():
    pdf_path = os.path.join(OUT_DIR, "ApisSentry_Quad_Chart_JR-ROBO-094.pdf")
    W, H = landscape(letter)  # 792 x 612 pt (11 x 8.5 in)
    c = canvas.Canvas(pdf_path, pagesize=(W, H))

    margin = 16
    header_h = 44
    top_y = H - margin
    grid_top = top_y - header_h
    grid_bot = margin
    grid_h = grid_top - grid_bot
    mid_y = grid_bot + grid_h / 2.0
    mid_x = W / 2.0
    col_w = (W - 2 * margin) / 2.0
    row_h = grid_h / 2.0

    # Header bar
    c.setFillColor(colors.HexColor("#1E3A8A"))
    c.rect(margin, grid_top, W - 2 * margin, header_h, fill=1, stroke=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 11.0)
    c.drawCentredString(W / 2.0, top_y - 17, f"{TITLE} – {PROJECT_ID}")
    c.setFont("Helvetica", 8.3)
    c.setFillColor(colors.HexColor("#DBEAFE"))
    c.drawCentredString(W / 2.0, top_y - 32, SUBTITLE)

    # Outer border & quadrant dividers
    c.setStrokeColor(colors.HexColor("#1E293B"))
    c.setLineWidth(1.2)
    c.rect(margin, grid_bot, W - 2 * margin, grid_h, fill=0, stroke=1)
    c.line(mid_x, grid_bot, mid_x, grid_top)
    c.line(margin, mid_y, W - margin, mid_y)

    q_hdr_h = 17
    quads = [
        (margin, grid_top - q_hdr_h, "#EFF6FF", "#1E3A8A", "Q1: INTRODUCTION – Engineering Problem & Goal"),
        (margin, mid_y - q_hdr_h, "#F0FDF4", "#166534", "Q2: Methodology – Hardware Design, AI/ML Training & Testing"),
        (mid_x, grid_top - q_hdr_h, "#FEFCE8", "#854D0E", "Q3: Data Analysis & Results – Criteria & 120-Trial Matrix"),
        (mid_x, mid_y - q_hdr_h, "#FAF5FF", "#6B21A8", "Q4: Discussion & Conclusions – Why It Works & Real-World Use"),
    ]
    for qx, qy, bg, fg, label in quads:
        c.setFillColor(colors.HexColor(bg))
        c.setStrokeColor(colors.HexColor("#94A3B8"))
        c.setLineWidth(0.6)
        c.rect(qx + 0.6, qy, col_w - 1.2, q_hdr_h, fill=1, stroke=1)
        c.setFillColor(colors.HexColor(fg))
        c.setFont("Helvetica-Bold", 9.0)
        c.drawString(qx + 6, qy + 5.0, label)

    body = ParagraphStyle("body", fontName="Helvetica", fontSize=7.05, leading=8.65,
                          textColor=colors.HexColor("#0F172A"), spaceAfter=2.3)
    small = ParagraphStyle("small", fontName="Helvetica", fontSize=6.8, leading=8.3,
                           textColor=colors.HexColor("#334155"), spaceAfter=1.8)

    # --- Q1: INTRODUCTION (Simple 7th-grade human language) ---
    q1_items = [
        Paragraph("<b>The Problem:</b> Honeybees pollinate ~1 out of every 3 bites of food we eat, so losing beehives hurts local farmers and our food supply. Every summer and fall in Southern California, native <b>Western yellowjackets</b> (<i>Vespula pensylvanica</i>) and invasive <b>European paper wasps</b> (<i>Polistes dominula</i>) raid beehives, while agricultural inspectors work to keep invasive <b>yellow-legged hornets</b> (<i>Vespa velutina</i>) out of California orchards. Pesticide sprays and sugar traps accidentally kill helpful bees, and orchards have no Wi-Fi or wall outlets for normal cameras.", body),
        Paragraph("<b>Prior Research:</b> Scientists have built hornet cameras (like VespAI, 2024) and hive-gate ideas, so my question is practical: can one low-cost, solar-powered AI camera gate protect a hive from both local wasps and invasive hornets all by itself?", body),
        Paragraph("<b>My Goal &amp; Hypothesis:</b> Build a solar-powered entrance tunnel using an Arduino Nicla Vision camera that runs its AI model right on the chip (no Wi-Fi lag) to <b>flip a diverter gate UP to the ceiling</b> on <b>&gt;= 90%</b> of yellowjackets, paper wasps, and hornets in <b>under 100 ms</b> (stretch goal: <b>60 ms</b>)—sealing the hive 100% against flying pests while blocking <b>fewer than 5%</b> of honeybees.", body),
    ]
    Frame(margin + 5, mid_y + 108, col_w - 10, row_h - q_hdr_h - 110,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q1_items, c)
    if os.path.exists(IMG_HIVE):
        c.drawImage(IMG_HIVE, margin + 8, mid_y + 4, width=col_w - 16, height=102,
                    preserveAspectRatio=True, anchor="c")

    # --- Q2: DESIGN, PARTS, AI/ML MODEL & TESTING (All woven cleanly into prose!) ---
    q2_items = [
        Paragraph("<b>Hardware &amp; Flip-Up Gate (v2):</b> A 3D-printed white PLA tunnel (200x50x32 mm) mounts an <b>Arduino Nicla Vision</b> 45 mm above the floor with an always-on <b>5V white LED ring</b>. An 80 mm runway leads to a 50x38 mm rear-hinged <b>Flip-Up Diverter Gate</b> pulled UP 31&deg; to a ceiling stop by a <b>5V solenoid</b> (via <b>IRF520 MOSFET</b> + <b>1N4007 diode</b>), sealing the hive floor-to-ceiling and deflecting flying pests down through a <b>One-Way V-Funnel</b>. A roof <b>1.5W solar panel</b> + <b>TP4056</b> + <b>2600 mAh 18650</b> + <b>MT3608 5V booster</b> power it off-grid.", body),
        Paragraph("<b>AI / ML Model &amp; ~800-Image Hybrid Dataset:</b> Uses <b>Edge Impulse FOMO</b> (MobileNetV2 0.35, 8-bit INT8 quantized to &lt;200 KB RAM, ~33 ms per 96x96 grayscale frame) to find bug centers 30x lighter than YOLO. Trained (80/20 train/test split, 60 epochs, data augmentation, 80% confidence cutoff) on ~400 top-down public photos (<b>Roboflow/VespAI</b> hornets, <b>Zenodo Insect Detect</b> bees &amp; paper wasps, <b>iNaturalist</b> CA yellowjackets) + ~400 real tunnel frames (preserved bugs + 150 empty-tunnel frames).", body),
        Paragraph("<b>120 Blind Trials:</b> 60 honeybees &amp; 60 predators (20 each) towed on notched white sleds across a 50 cm calibrated track (0.2, 0.5, 1.0 m/s; 3 light levels), compared against a simple <b>No-AI Size Rule</b> (closes gate on any big dark shape) + 3-day solar log.", body),
    ]
    Frame(margin + 5, grid_bot + 100, col_w - 10, row_h - q_hdr_h - 102,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q2_items, c)
    half_w = (col_w - 14) / 2.0
    if os.path.exists(IMG_3D):
        c.drawImage(IMG_3D, margin + 5, grid_bot + 4, width=half_w, height=94,
                    preserveAspectRatio=True, anchor="c")
    if os.path.exists(IMG_WIRE):
        c.drawImage(IMG_WIRE, margin + 9 + half_w, grid_bot + 4, width=half_w, height=94,
                    preserveAspectRatio=True, anchor="c")

    # --- Q3: DATA ANALYSIS & RESULTS ---
    q3_items = [
        Paragraph("<b>How I Measure Performance:</b> Across all 120 blind runs, I measure: (1) <b>Edge Impulse 20% Test Accuracy</b> &amp; real-tunnel <b>Confusion Matrix</b> (% of each predator caught vs. % of honeybees accidentally blocked), (2) <b>Average +/- SD Reaction Time (ms)</b> at 0.2, 0.5, and 1.0 m/s, (3) <b>Smart FOMO AI vs. Simple No-AI Size Rule</b> (proving why AI is needed when yellowjackets and bees are almost the same size), and (4) <b>3-Day Solar Battery Voltage</b>.", body),
        Paragraph("<i>Status: Hardware &amp; AI pipeline ready; measured numbers will fill the [Pending] cells below once all 120 trials finish before 2/16/2027.</i>", small),
    ]
    Frame(mid_x + 5, mid_y + 148, col_w - 10, row_h - q_hdr_h - 150,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q3_items, c)
    if os.path.exists(IMG_TEST):
        c.drawImage(IMG_TEST, mid_x + 6, mid_y + 6, width=col_w - 12, height=140,
                    preserveAspectRatio=True, anchor="c")

    # --- Q4: DISCUSSION & CONCLUSIONS ---
    q4_items = [
        Paragraph("<b>Q4: Discussion – Key Design Iterations (v1 -&gt; v2):</b> In <b>Prototype v1</b>, the floor trapdoor swung <i>down</i>, leaving the upper airway open for flying hornets to fly straight into the hive! In <b>Prototype v2</b>, I reversed the hinge leverage so the gate <b>flips UP 31&deg; against the ceiling</b>—sealing 100% of the hive doorway and bouncing flying pests down through a One-Way V-Funnel, while gravity helps hold the floor flat for bees! I also boosted Pin D0 from 1.8V to 3.3V (<font name=\"Courier\" size=\"6.7\">enable3V3LDO()</font>) and added a 1N4007 diode to block magnet sparks.", body),
        Paragraph("<b>Q4: Conclusions – Real-World Beehive Use:</b> ApisSentry bolts onto a standard Langstroth beehive landing board like a front porch, with the solar panel on the roof and a ventilated catch box underneath—protecting California hives from local wasps today while standing ready against invasive yellow-legged hornets.", body),
    ]
    Frame(mid_x + 5, grid_bot + 104, col_w - 10, row_h - q_hdr_h - 106,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q4_items, c)
    if os.path.exists(IMG_ARCH):
        c.drawImage(IMG_ARCH, mid_x + 8, grid_bot + 4, width=col_w - 16, height=98,
                    preserveAspectRatio=True, anchor="c")

    c.save()
    print("Saved PDF:", pdf_path)


def add_fit_picture(slide, img_path, x, y, max_w, max_h):
    if not os.path.exists(img_path):
        return
    with Image.open(img_path) as im:
        iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    pw, ph = int(iw * scale), int(ih * scale)
    px = x + (max_w - pw) // 2
    py = y + (max_h - ph) // 2
    slide.shapes.add_picture(img_path, px, py, width=pw, height=ph)


def build_pptx():
    pptx_path = os.path.join(OUT_DIR, "ApisSentry_Quad_Chart_JR-ROBO-094.pptx")
    prs = Presentation()
    prs.slide_width = Inches(11.0)
    prs.slide_height = Inches(8.5)
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    NAVY = RGBColor(0x1E, 0x3A, 0x8A)
    DARK = RGBColor(0x0F, 0x17, 0x2A)
    MUTED = RGBColor(0x33, 0x41, 0x55)
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.22), Inches(0.20), Inches(10.56), Inches(0.64))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = NAVY
    hdr.line.color.rgb = NAVY
    tf = hdr.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = f"{TITLE} – {PROJECT_ID}"
    r1.font.bold = True
    r1.font.size = Pt(11.0)
    r1.font.color.rgb = WHITE
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = SUBTITLE
    r2.font.size = Pt(8.3)
    r2.font.color.rgb = RGBColor(0xDB, 0xEA, 0xFE)

    def add_quad(x, y, w, h, title, bg_rgb, fg_rgb, paragraphs, imgs=None, img_h=Inches(1.40)):
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        box.line.width = Pt(1.0)

        qh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Inches(0.25))
        qh.fill.solid()
        qh.fill.fore_color.rgb = bg_rgb
        qh.line.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
        qtf = qh.text_frame
        qp = qtf.paragraphs[0]
        qr = qp.add_run()
        qr.text = title
        qr.font.bold = True
        qr.font.size = Pt(9.0)
        qr.font.color.rgb = fg_rgb

        text_h = h - Inches(0.28) - (img_h + Inches(0.08) if imgs else Inches(0.05))
        tb = slide.shapes.add_textbox(x + Inches(0.07), y + Inches(0.27), w - Inches(0.14), text_h)
        ttf = tb.text_frame
        ttf.word_wrap = True
        for idx, (lead, txt) in enumerate(paragraphs):
            p = ttf.paragraphs[0] if idx == 0 else ttf.add_paragraph()
            p.space_after = Pt(2.0)
            if lead:
                rl = p.add_run()
                rl.text = lead + " "
                rl.font.bold = True
                rl.font.size = Pt(7.4)
                rl.font.color.rgb = DARK
            rt = p.add_run()
            rt.text = txt
            rt.font.size = Pt(7.3)
            rt.font.color.rgb = MUTED

        if imgs:
            n = len(imgs)
            gap = Inches(0.06)
            slot_w = int((w - Inches(0.16) - gap * (n - 1)) / n)
            img_y = y + h - img_h - Inches(0.05)
            for idx, ip in enumerate(imgs):
                ix = x + Inches(0.08) + idx * (slot_w + gap)
                add_fit_picture(slide, ip, ix, img_y, slot_w, img_h)

    qw, qh = Inches(5.28), Inches(3.72)
    add_quad(Inches(0.22), Inches(0.84), qw, qh,
             "Q1: INTRODUCTION – Engineering Problem & Goal",
             RGBColor(0xEF, 0xF6, 0xFF), NAVY,
             [
                 ("The Problem:", "Honeybees pollinate ~1 in 3 bites of food. In Southern California, Western yellowjackets and European paper wasps raid hives every summer/fall, while invasive yellow-legged hornets threaten California orchards. Sprays/traps hurt bees, and orchards lack Wi-Fi or outlets."),
                 ("Prior Research:", "Builds on hornet cameras (VespAI, 2024) and hive-gate ideas to test one standalone solar AI gate against both local wasps and invasive hornets."),
                 ("Goal & Hypothesis:", "Run on-chip AI (no Wi-Fi lag) to flip a diverter gate UP to the ceiling on >=90% of predators in <100 ms (stretch: 60 ms), sealing out flying pests while blocking <5% of honeybees."),
             ],
             imgs=[IMG_HIVE], img_h=Inches(1.45))

    add_quad(Inches(0.22), Inches(4.56), qw, qh,
             "Q2: Methodology – Hardware Design, AI/ML Training & Testing",
             RGBColor(0xF0, 0xFD, 0xF4), RGBColor(0x16, 0x65, 0x34),
             [
                 ("Hardware & Flip-Up Gate (v2):", "White PLA tunnel (200x50x32 mm) holds Nicla Vision 45 mm up + 5V LED ring. 80 mm downstream, a 50x38 mm gate flips UP 31 deg to the ceiling via 5V solenoid + IRF520 MOSFET + 1N4007 diode, deflecting flying pests into a One-Way V-Funnel. Powered by 1.5W solar + TP4056 + 18650 + MT3608 5V."),
                 ("AI/ML Training:", "Edge Impulse FOMO (MobileNetV2 0.35, INT8 <200 KB, ~33 ms on 96x96 grayscale; 80/20 split, 60 epochs, 80% cutoff) trained on ~400 public photos (Roboflow/VespAI, Zenodo, iNaturalist) + ~400 real tunnel frames."),
                 ("120 Blind Trials:", "60 bees & 60 predators on notched white sleds (0.2, 0.5, 1.0 m/s; 3 light levels) vs. a simple No-AI Size Rule + 3-day solar log."),
             ],
             imgs=[IMG_3D, IMG_WIRE], img_h=Inches(1.32))

    add_quad(Inches(5.50), Inches(0.84), qw, qh,
             "Q3: Data Analysis & Results – Criteria & 120-Trial Matrix",
             RGBColor(0xFE, 0xFC, 0xE8), RGBColor(0x85, 0x4D, 0x0E),
             [
                 ("What I Measure:", "(1) Edge Impulse 20% test accuracy & 120-trial confusion matrix, (2) Average +/- SD reaction time (ms), (3) Smart FOMO AI vs. Simple No-AI Size Rule, and (4) 3-day solar voltage."),
                 ("Status:", "Editable template — enter real measured numbers after testing (before 2/16/2027)."),
             ],
             imgs=[IMG_TEST], img_h=Inches(2.12))

    add_quad(Inches(5.50), Inches(4.56), qw, qh,
             "Q4: Discussion & Conclusions – Why It Works & Real-World Use",
             RGBColor(0xFA, 0xF5, 0xFF), RGBColor(0x6B, 0x21, 0xA8),
             [
                 ("Q4: Discussion (v1 -> v2):", "v1's drop-down flap let flying hornets fly over the hole; v2 flips UP 31 deg to seal the ceiling 100% and bounce flying pests into a One-Way V-Funnel! Also boosted D0 1.8V->3.3V (enable3V3LDO) and added a 1N4007 spark-blocking diode."),
                 ("Q4: Conclusions:", "Bolts onto Langstroth hive landing boards with a roof solar panel & under-porch catch box to protect California hives from local wasps today and invasive hornets tomorrow."),
             ],
             imgs=[IMG_ARCH], img_h=Inches(1.38))

    candidates = [pptx_path] + [pptx_path.replace(".pptx", f"_v{i}.pptx") for i in range(2, 10)]
    for path in candidates:
        try:
            prs.save(path)
            print("Saved PPTX:", path)
            break
        except PermissionError:
            continue


if __name__ == "__main__":
    build_pdf()
    build_pptx()

"""Build the SIMSEF Engineering Quad Chart (PDF + editable 1-slide PPTX)
strictly following Page 3 of the SIMSEF Quad Chart Guidelines (ENGINEERING PROJECT):
- Header: [PROJECT TITLE] - [PROJECT ID Number]
- Q1: INTRODUCTION - What is your engineering problem and goal? (+ Beehive Field Installation image)
- Q2: Methodology - Prototype Design & Testing (+ 3D Assembly & Pin-to-Pin Wiring images; NO materials list)
- Q3: Data Analysis & Results (+ 120-Trial Matrix & Engineering Criteria table)
- Q4: Discussion & Q4: Conclusions (+ System Architecture diagram)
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

    # Quadrant header strips matching Page 3 Engineering Project template
    q_hdr_h = 17
    quads = [
        (margin, grid_top - q_hdr_h, "#EFF6FF", "#1E3A8A", "Q1: INTRODUCTION – Engineering Problem & Goal"),
        (margin, mid_y - q_hdr_h, "#F0FDF4", "#166534", "Q2: Methodology – Prototype Design & Testing Protocol"),
        (mid_x, grid_top - q_hdr_h, "#FEFCE8", "#854D0E", "Q3: Data Analysis & Results – Criteria & 120-Trial Matrix"),
        (mid_x, mid_y - q_hdr_h, "#FAF5FF", "#6B21A8", "Q4: Discussion & Conclusions – Interpretation & Applications"),
    ]
    for qx, qy, bg, fg, label in quads:
        c.setFillColor(colors.HexColor(bg))
        c.setStrokeColor(colors.HexColor("#94A3B8"))
        c.setLineWidth(0.6)
        c.rect(qx + 0.6, qy, col_w - 1.2, q_hdr_h, fill=1, stroke=1)
        c.setFillColor(colors.HexColor(fg))
        c.setFont("Helvetica-Bold", 9.0)
        c.drawString(qx + 6, qy + 5.0, label)

    body = ParagraphStyle("body", fontName="Helvetica", fontSize=7.4, leading=9.2,
                          textColor=colors.HexColor("#0F172A"), spaceAfter=2.8)
    small = ParagraphStyle("small", fontName="Helvetica", fontSize=7.0, leading=8.6,
                           textColor=colors.HexColor("#334155"), spaceAfter=2.0)

    # --- Q1: INTRODUCTION ---
    q1_items = [
        Paragraph("<b>Engineering Problem:</b> Honeybees pollinate ~1 in 3 bites of food, yet Southern California hives are raided every summer/fall by native <b>Western yellowjackets</b> (<i>Vespula pensylvanica</i>) and invasive <b>European paper wasps</b> (<i>Polistes dominula</i>), while invasive <b>yellow-legged hornets</b> (<i>Vespa velutina</i>) threaten California orchards. Pesticide sprays and sugar traps kill non-target pollinators, and orchards lack Wi-Fi or wall power.", body),
        Paragraph("<b>Prior Work:</b> Builds on hornet-detection studies (VespAI, 2024) and hive-gate concepts to test whether a low-cost, standalone solar AI camera tunnel can protect a hive from multiple local and invasive pests in real time.", body),
        Paragraph("<b>Engineering Goal &amp; Hypothesis:</b> Design a solar-powered Arduino Nicla Vision tunnel running on-device FOMO TinyML to close a trapdoor on <b>&gt;= 90%</b> of yellowjackets, paper wasps, and hornets within <b>100 ms</b> (stretch: <b>60 ms</b>) while blocking <b>&lt; 5%</b> of honeybees, with zero Wi-Fi delay.", body),
    ]
    Frame(margin + 5, mid_y + 114, col_w - 10, row_h - q_hdr_h - 116,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q1_items, c)
    if os.path.exists(IMG_HIVE):
        c.drawImage(IMG_HIVE, margin + 8, mid_y + 4, width=col_w - 16, height=108,
                    preserveAspectRatio=True, anchor="c")

    # --- Q2: METHODOLOGY (NO separate list of materials per Page 3 rule) ---
    q2_items = [
        Paragraph("<b>Prototype Design:</b> 3D-printed white PLA flight tunnel (160x50x32 mm; 44x26 mm interior) with a 45 mm optical chimney, constant 5V white LED ring for shadow-free lighting, face-down Arduino Nicla Vision (STM32H7 + 2MP cam), and a 50x38 mm hinged trapdoor driven by a 5V solenoid via MOSFET + 1N4007 flyback diode, powered off-grid by a 1.5W solar panel, TP4056 charger, 18650 cell, and MT3608 5V boost.", body),
        Paragraph("<b>AI Training &amp; Blind Testing:</b> Trained a 4-class INT8 FOMO model in Edge Impulse (~800 images: 200 honeybee, 150 each predator, 150 empty tunnel). Evaluating <b>120 randomized blind trials</b> (60 honeybee, 20 per predator) using non-living preserved specimens on notched white sleds towed on a 50 cm calibrated track (0.2, 0.5, 1.0 m/s) across 3 light levels, benchmarked against a No-AI dark-blob baseline; plus 3-day solar voltage logging.", body),
    ]
    Frame(margin + 5, grid_bot + 118, col_w - 10, row_h - q_hdr_h - 120,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q2_items, c)
    half_w = (col_w - 14) / 2.0
    if os.path.exists(IMG_3D):
        c.drawImage(IMG_3D, margin + 5, grid_bot + 4, width=half_w, height=112,
                    preserveAspectRatio=True, anchor="c")
    if os.path.exists(IMG_WIRE):
        c.drawImage(IMG_WIRE, margin + 9 + half_w, grid_bot + 4, width=half_w, height=112,
                    preserveAspectRatio=True, anchor="c")

    # --- Q3: DATA ANALYSIS & RESULTS ---
    q3_items = [
        Paragraph("<b>Verification &amp; Statistical Analysis:</b> Prototype performance is evaluated against 5 quantitative criteria across 120 blind trials: per-species <b>confusion matrix</b> (predator catch rate &amp; honeybee lockout %), <b>mean +/- SD reaction time (ms)</b> across speeds (0.2, 0.5, 1.0 m/s), <b>FOMO AI vs. No-AI baseline</b> accuracy, and <b>3-day solar battery voltage</b>.", body),
        Paragraph("<i>Note: Testing is scheduled prior to the 2/16/2027 freeze; real measured values will replace the [Pending] cells below once all 120 trials are logged.</i>", small),
    ]
    Frame(mid_x + 5, mid_y + 150, col_w - 10, row_h - q_hdr_h - 152,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q3_items, c)
    if os.path.exists(IMG_TEST):
        c.drawImage(IMG_TEST, mid_x + 6, mid_y + 6, width=col_w - 12, height=142,
                    preserveAspectRatio=True, anchor="c")

    # --- Q4: DISCUSSION & CONCLUSIONS ---
    q4_items = [
        Paragraph("<b>Q4: Discussion – Interpretation &amp; Iterations:</b> Running quantized FOMO directly on the STM32H7 eliminates cloud latency and cellular power draw, while the white PLA tunnel and diffused LED ring remove outdoor shadows. Key engineering fixes include enabling the 3.3V LDO (<font name=\"Courier\" size=\"6.9\">nicla::enable3V3LDO()</font>) for reliable MOSFET switching, adding a 1N4007 flyback diode across the solenoid, and sizing the 44 mm tunnel for specimen wing clearance. Unlike chemical sprays or passive traps, ApisSentry is non-chemical, pollinator-safe, off-grid, and detects both active local California wasps and invasive hornets (~$100-$140 build).", body),
        Paragraph("<b>Q4: Conclusions – Applications &amp; Next Steps:</b> Clamps onto standard Langstroth hive landing boards with a roof solar panel and under-porch catch box to protect backyard/commercial apiaries and provide CDFA-ready early biosecurity against <i>Vespa velutina</i>. Next: complete all 120 blind trials and 3-day solar log, then update Q3 &amp; Q4 with final measured results.", body),
    ]
    Frame(mid_x + 5, grid_bot + 106, col_w - 10, row_h - q_hdr_h - 108,
          leftPadding=2, rightPadding=2, topPadding=2, bottomPadding=0).addFromList(q4_items, c)
    if os.path.exists(IMG_ARCH):
        c.drawImage(IMG_ARCH, mid_x + 8, grid_bot + 4, width=col_w - 16, height=100,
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

    # Header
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

    def add_quad(x, y, w, h, title, bg_rgb, fg_rgb, paragraphs, imgs=None, img_h=Inches(1.50)):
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
        qr.font.size = Pt(9.2)
        qr.font.color.rgb = fg_rgb

        text_h = h - Inches(0.28) - (img_h + Inches(0.08) if imgs else Inches(0.05))
        tb = slide.shapes.add_textbox(x + Inches(0.07), y + Inches(0.27), w - Inches(0.14), text_h)
        ttf = tb.text_frame
        ttf.word_wrap = True
        for idx, (lead, txt) in enumerate(paragraphs):
            p = ttf.paragraphs[0] if idx == 0 else ttf.add_paragraph()
            p.space_after = Pt(2.5)
            if lead:
                rl = p.add_run()
                rl.text = lead + " "
                rl.font.bold = True
                rl.font.size = Pt(7.8)
                rl.font.color.rgb = DARK
            rt = p.add_run()
            rt.text = txt
            rt.font.size = Pt(7.6)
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
                 ("Engineering Problem:", "Honeybees pollinate ~1 in 3 bites of food, yet Southern California hives are raided by Western yellowjackets and European paper wasps, while invasive yellow-legged hornets threaten California orchards. Traps kill pollinators and orchards lack Wi-Fi/power."),
                 ("Prior Work:", "Builds on VespAI (2024) and hive-gate concepts to test a standalone solar AI tunnel against local and invasive pests."),
                 ("Goal & Hypothesis:", "Close a trapdoor on >=90% of predators in <100 ms (stretch: 60 ms) and block <5% of honeybees using on-device FOMO TinyML."),
             ],
             imgs=[IMG_HIVE], img_h=Inches(1.52))

    add_quad(Inches(0.22), Inches(4.56), qw, qh,
             "Q2: Methodology – Prototype Design & Testing Protocol",
             RGBColor(0xF0, 0xFD, 0xF4), RGBColor(0x16, 0x65, 0x34),
             [
                 ("Prototype Design:", "3D-printed white PLA tunnel (160x50x32 mm, 44x26 mm inside), 45 mm chimney, 5V white LED ring, Arduino Nicla Vision, 50x38 mm hinged trapdoor + 5V solenoid (MOSFET + 1N4007 diode), 1.5W solar + TP4056 + 18650 + MT3608 5V boost."),
                 ("AI & Blind Tests:", "4-class INT8 FOMO (~800 images). 120 blind trials (60 bee, 20 per predator) on notched white sleds towed on a 50 cm track (0.2, 0.5, 1.0 m/s) across 3 light levels, vs. No-AI baseline; plus 3-day solar log."),
             ],
             imgs=[IMG_3D, IMG_WIRE], img_h=Inches(1.62))

    add_quad(Inches(5.50), Inches(0.84), qw, qh,
             "Q3: Data Analysis & Results – Criteria & 120-Trial Matrix",
             RGBColor(0xFE, 0xFC, 0xE8), RGBColor(0x85, 0x4D, 0x0E),
             [
                 ("Verification Plan:", "Per-species confusion matrix (catch rate & honeybee lockout %), mean +/- SD latency (ms) across 3 speeds, FOMO AI vs. No-AI baseline, and 3-day solar voltage."),
                 ("Status:", "Editable template — enter final 120-trial results before the 2/16/2027 freeze."),
             ],
             imgs=[IMG_TEST], img_h=Inches(2.15))

    add_quad(Inches(5.50), Inches(4.56), qw, qh,
             "Q4: Discussion & Conclusions – Interpretation & Applications",
             RGBColor(0xFA, 0xF5, 0xFF), RGBColor(0x6B, 0x21, 0xA8),
             [
                 ("Q4: Discussion:", "On-device FOMO removes cloud lag; white tunnel + diffused LED remove shadows. Key fixes: 3.3V LDO enable (nicla::enable3V3LDO()), 1N4007 flyback diode, 44 mm wing clearance. Non-chemical, selective, off-grid (~$100-$140)."),
                 ("Q4: Conclusions:", "Clamps onto Langstroth hive landing boards with roof solar panel & under-porch catch box for apiaries and CDFA early-detection biosecurity. Next: complete 120 blind trials + 3-day solar log."),
             ],
             imgs=[IMG_ARCH], img_h=Inches(1.42))

    try:
        prs.save(pptx_path)
        print("Saved PPTX:", pptx_path)
    except PermissionError:
        alt_path = pptx_path.replace(".pptx", "_v2.pptx")
        prs.save(alt_path)
        print("Original locked; saved PPTX:", alt_path)


if __name__ == "__main__":
    build_pdf()
    build_pptx()

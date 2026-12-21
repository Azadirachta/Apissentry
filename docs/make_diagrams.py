"""Generate clean, high-resolution engineering diagrams for ApisSentry Quad Chart & Presentation."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = os.path.join(os.path.dirname(__file__), "images")
os.makedirs(OUT_DIR, exist_ok=True)


def draw_box(ax, x, y, w, h, title, subtitle="", fc="#E8F0FE", ec="#1A73E8",
             title_color="#0F172A", sub_color="#334155", title_size=11, sub_size=8.5, lw=1.6):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                         facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color)
        ax.text(x + w / 2, y + h * 0.30, subtitle, ha="center", va="center",
                fontsize=sub_size, color=sub_color, linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color)


def arrow(ax, x1, y1, x2, y2, label="", color="#334155", lw=1.8, rad=0.0, label_offset=(0, 0.03)):
    arr = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle="-|>,head_length=7,head_width=4.5",
                          connectionstyle=f"arc3,rad={rad}",
                          color=color, linewidth=lw)
    ax.add_patch(arr)
    if label:
        mx, my = (x1 + x2) / 2 + label_offset[0], (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", fontsize=8.2,
                fontweight="bold", color=color,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))


def make_system_architecture():
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    # Title bar
    ax.text(6.0, 5.88, "ApisSentry System Architecture: Solar Power, Edge-AI Vision & Trapdoor Actuation",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#0F172A")

    # Section bands
    ax.add_patch(FancyBboxPatch((0.2, 3.85), 11.6, 1.65, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1.0, ls="--"))
    ax.text(0.42, 5.32, "1. OFF-GRID SOLAR POWER SUBSYSTEM (3.7V - 5.0V DC)",
            fontsize=8.5, fontweight="bold", color="#0369A1")

    ax.add_patch(FancyBboxPatch((0.2, 0.30), 11.6, 3.30, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=1.0, ls="--"))
    ax.text(0.42, 3.42, "2. ON-DEVICE TINYML VISION & HIGH-SPEED ACTUATION (< 100 ms GOAL | 60 ms STRETCH)",
            fontsize=8.5, fontweight="bold", color="#15803D")

    # Top row: Power
    draw_box(ax, 0.45, 4.10, 2.25, 0.98, "1.5W 5V Solar Panel", "100 x 100 mm\nMounted on hive roof",
             fc="#DBEAFE", ec="#2563EB")
    draw_box(ax, 3.30, 4.10, 2.35, 0.98, "TP4056 Charger", "1A Li-ion charge &\nover-discharge protection",
             fc="#CCFBF1", ec="#0D9488")
    draw_box(ax, 6.25, 4.10, 2.25, 0.98, "18650 Li-Ion Cell", "3.7V 2600 mAh\nMulti-day cloudy reserve",
             fc="#E0E7FF", ec="#4F46E5")
    draw_box(ax, 9.10, 4.10, 2.45, 0.98, "MT3608 5V Rail", "Optional step-up to 5.0V\nPowers MCU, LED, Solenoid",
             fc="#FEF3C7", ec="#D97706")

    arrow(ax, 2.72, 4.59, 3.28, 4.59, "5V IN", "#2563EB", label_offset=(0, 0.22))
    arrow(ax, 5.67, 4.59, 6.23, 4.59, "B+/B-", "#0D9488", label_offset=(0, 0.22))
    arrow(ax, 8.52, 4.59, 9.08, 4.59, "OUT+/-", "#4F46E5", label_offset=(0, 0.22))

    # Bottom row: Vision -> AI -> Decision -> Actuator
    draw_box(ax, 0.35, 1.95, 2.30, 1.18, "Optical Tunnel (200mm)", "White PLA 44x26 mm\n5V Cool White LED Ring\n80 mm runway to gate",
             fc="#FEF9C3", ec="#CA8A04", title_size=10.2, sub_size=8.1)
    draw_box(ax, 3.25, 1.95, 2.70, 1.18, "Arduino Nicla Vision", "STM32H747 + 2MP Cam\n96x96 Grayscale FOMO\n(No Wi-Fi / Cloud Delay)",
             fc="#DCFCE7", ec="#16A34A", title_size=10.5, sub_size=8.2)
    draw_box(ax, 6.60, 2.10, 2.15, 1.03, "IRF520 MOSFET", "D0 (3.3V LDO) -> SIG\n+ 1N4007 flyback diode",
             fc="#F3E8FF", ec="#7C3AED", title_size=10.5, sub_size=8.2)
    draw_box(ax, 9.45, 2.10, 2.20, 1.03, "5V Solenoid + Gate", "Flips flap UP 31° to ceiling\nSeals hive & deflects down",
             fc="#FEE2E2", ec="#DC2626", title_size=10.2, sub_size=8.0)

    # Decision outcomes
    draw_box(ax, 2.00, 0.48, 4.30, 0.98, "SAFE PASS: Honeybee (Apis mellifera)",
             "Gate stays flat (sealing catch box) -> Safe hive entry",
             fc="#ECFDF5", ec="#059669", title_size=9.5, sub_size=8.2)
    draw_box(ax, 6.75, 0.48, 4.90, 0.98, "INTERCEPT (>=80% conf): 3 Predators",
             "Yellowjacket | Paper Wasp | Yellow-Legged Hornet\nGate flips UP -> Seals ceiling & deflects into V-funnel",
             fc="#FEF2E2", ec="#DC2626", title_size=9.5, sub_size=8.0)

    arrow(ax, 2.67, 2.54, 3.23, 2.54, "Frame", "#334155", label_offset=(0, 0.24))
    arrow(ax, 5.97, 2.62, 6.58, 2.62, "D0 HIGH", "#DC2626", label_offset=(0, 0.24))
    arrow(ax, 8.77, 2.62, 9.43, 2.62, "5V", "#7C3AED", label_offset=(0, 0.24))

    # Vertical branch arrows
    arrow(ax, 4.50, 1.93, 4.50, 1.48, "Honeybee", "#059669", label_offset=(-0.62, 0))
    arrow(ax, 10.55, 2.08, 10.55, 1.48, "Drop", "#DC2626", label_offset=(0.40, 0))

    # Power drop line from 5V rail
    arrow(ax, 10.55, 4.08, 10.55, 3.15, "5V Rail", "#D97706", label_offset=(0.50, 0))

    out_path = os.path.join(OUT_DIR, "system-architecture.png")
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Saved:", out_path)


def make_test_matrix_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8), dpi=200, gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.patch.set_facecolor("white")

    # Left: 120 Blind Trials breakdown
    classes = ["Honeybee\n(Safe Pass)", "Western\nYellowjacket", "European\nPaper Wasp", "Yellow-Legged\nHornet"]
    counts = [60, 20, 20, 20]
    colors = ["#16A34A", "#F59E0B", "#EA580C", "#DC2626"]
    bars = ax1.bar(classes, counts, color=colors, width=0.58, edgecolor="#1E293B", linewidth=1.0)
    for b, c in zip(bars, counts):
        ax1.text(b.get_x() + b.get_width() / 2, c + 1.8, f"{c} trials",
                 ha="center", va="bottom", fontsize=10, fontweight="bold", color="#0F172A")
    ax1.set_ylim(0, 74)
    ax1.set_ylabel("Number of Blind Trials (Total = 120)", fontsize=10, fontweight="bold", color="#1E293B")
    ax1.set_title("120-Trial Blind Test Matrix\n(Randomized across 3 speeds & 3 light levels)",
                  fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.45)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.text(0.5, 0.86, "60 Safe Pollinator Runs vs. 60 Predator Runs\n+ No-AI Baseline Rule Comparison",
             transform=ax1.transAxes, ha="center", va="center", fontsize=8.8,
             bbox=dict(boxstyle="round,pad=0.35", fc="#F1F5F9", ec="#94A3B8"))

    # Right: Engineering Design Goals vs Pending Actuals
    ax2.axis("off")
    ax2.set_title("Engineering Design Criteria & Verification Plan",
                  fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)

    rows = [
        ["Metric", "Target Goal", "Measured Result"],
        ["Predator Catch Rate\n(3 species combined)", ">= 90%", "[Pending 120 Trials]"],
        ["Honeybee Lockout\n(False Positives)", "< 5%\n(< 3 of 60)", "[Pending 120 Trials]"],
        ["Reaction Latency\n(Entry -> Ceiling Seal)", "< 100 ms\n(Stretch: 60 ms)", "[Pending 120 Trials]"],
        ["Transit Speeds Tested\n(50 cm calibrated track)", "0.2, 0.5,\n1.0 m/s", "32 & 64 mm spools\n2.5s / 1.0s / 0.5s"],
        ["Off-Grid Solar Power\n(3-day voltage log)", "1.5W Solar +\n18650 Cell", "[Pending 3-Day Log]"],
    ]

    table = ax2.table(cellText=rows, loc="center", cellLoc="center", colWidths=[0.40, 0.28, 0.32])
    table.auto_set_font_size(False)
    table.set_fontsize(8.8)
    table.scale(1.0, 2.05)

    for (r, c), cell in table.get_celld().items():
        cell.set_edgecolor("#CBD5E1")
        if r == 0:
            cell.set_facecolor("#1E3A8A")
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#F8FAFC" if r % 2 == 1 else "white")
            if c == 2 and "Pending" in rows[r][c]:
                cell.set_facecolor("#FEF3C7")
                cell.set_text_props(color="#92400E", fontweight="bold")
            elif c == 1:
                cell.set_text_props(color="#0F766E", fontweight="bold")

    plt.tight_layout()
    out_path = os.path.join(OUT_DIR, "test-track-and-matrix.png")
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("Saved:", out_path)


if __name__ == "__main__":
    make_system_architecture()
    make_test_matrix_chart()

"""Draw the figures for the Geosciences 2019 and Scientific Reports 2025 pages.

Writes, for each figure, the desktop version (1200 x 595), the phone version
(1000 px wide, *-phone.webp) and the share image (assets/images/og/*.jpg).
Values are typed in from the papers (see the captions on the pages):
  bloom-timing:  Skyllas et al. (2019), Geosciences 9, 450: Fig. 5 and p. 10-11.
  emergence:     Tsakali et al. (2025), Scientific Reports 15, 12626: abstract, Fig. 1.
Prints the chart coordinates the hand-drawn annotations on the pages use.

Usage, from the repo root (needs matplotlib, Pillow and the DejaVu fonts):
    python tools/paper_figs.py            # writes into assets/images
    python tools/paper_figs.py OUT_DIR
"""
import io
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/images"
MONO = font_manager.FontProperties(fname="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
c = lambda *v: tuple(x / 255 for x in v)
BG, PAGE = c(32, 39, 41), c(24, 27, 29)
TITLE, TEXT, MUTED = c(232, 227, 218), c(232, 227, 218), c(173, 178, 178)
GRID, BAR, ACC, CREAM = c(86, 94, 96), c(127, 151, 145), c(232, 163, 123), c(240, 236, 226)


def canvas(w, h):
    fig = plt.figure(figsize=(w / 100, h / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, w), ylim=(h, 0), facecolor=BG)
    ax.axis("off")
    return fig, ax


def txt(ax, x, y, s, size, color=TEXT, **kw):
    ax.text(x, y, s, fontproperties=MONO, fontsize=size, color=color, va="center", **kw)


def save(fig, name, phone=False):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100, facecolor=fig.get_facecolor())
    plt.close(fig)
    img = Image.open(buf).convert("RGB")
    if phone:
        img.save(f"{OUT}/{name}-phone.webp", quality=88)
        return
    img.save(f"{OUT}/{name}.webp", quality=90)
    og = Image.new("RGB", (1200, 630), tuple(int(v * 255) for v in PAGE))
    og.paste(img, (0, 17))
    os.makedirs(f"{OUT}/og", exist_ok=True)
    og.save(f"{OUT}/og/{name}.jpg", quality=90)


def bars(ax, rows, x0, x1, lo, hi, ticks, top, step, label_x, lab_size, tick_size, bar_lw, fmt=str,
         label_above=False):
    """Horizontal range bars; rows are (label, start, end, open_end, highlight)."""
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    bottom = top + step * len(rows)
    for t in ticks:
        ax.plot([sx(t)] * 2, [top, bottom], color=GRID, lw=1)
        txt(ax, sx(t), bottom + 32, fmt(t), tick_size, MUTED, ha="center")
    ys = []
    for i, (lab, a, b, open_end, hl) in enumerate(rows):
        y = top + step * (i + 0.5)
        col = ACC if hl else BAR
        if label_above:
            txt(ax, label_x, y - step * 0.27, lab, lab_size)
            yb = y + step * 0.13
        else:
            txt(ax, label_x, y, lab, lab_size)
            yb = y
        ax.plot([sx(a), sx(b)], [yb, yb], color=col, lw=bar_lw, solid_capstyle="butt")
        if open_end:
            ax.annotate("", xy=(sx(b) + 26, yb), xytext=(sx(b), yb),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=2, mutation_scale=22))
        ys.append(yb)
    return sx, ys


# --- Geosciences 2019: month of the surface chlorophyll maximum, 55-63 N, 2009
MONTHS = ["Mar", "Apr", "May", "Jun", "Jul", "Aug"]
BLOOM = [("Model run 1", 4, 5, False, True),
         ("Model run 2", 5, 7, False, False),
         ("Satellite (MERIS)", 6, 8, False, False)]
# A month m is drawn as the span [m, m+1): run 1 = April, run 2 = May-June, satellite = June-July.


def bloom(phone):
    mfmt = lambda m: MONTHS[m - 3] if 3 <= m <= 8 else ""
    if not phone:
        fig, ax = canvas(1200, 595)
        txt(ax, 42, 46, "WHEN THE SPRING BLOOM PEAKS", 18, TITLE)
        txt(ax, 42, 89, "Month of maximal surface chlorophyll, 55–63° N, 2009", 14, MUTED)
        sx, ys = bars(ax, BLOOM, 330, 1140, 3, 9, range(3, 9), 160, 95, 42, 16, 13, 22,
                      fmt=lambda t: "")
        for m in range(3, 9):
            txt(ax, sx(m + 0.5), 160 + 95 * 3 + 32, MONTHS[m - 3], 13, MUTED, ha="center")
        txt(ax, 42, 548, "Model: EC-Earth-NEMO-PISCES   Satellite: ESA MERIS", 13, MUTED)
        print("bloom desktop: run1 bar", sx(4), sx(5), ys[0], "| run2", sx(5), sx(7), ys[1],
              "| sat", sx(6), sx(8), ys[2])
        save(fig, "bloom-timing")
    else:
        fig, ax = canvas(1000, 1060)
        txt(ax, 50, 70, "WHEN THE SPRING\nBLOOM PEAKS", 30, TITLE, linespacing=1.3)
        txt(ax, 50, 205, "Month of maximal surface\nchlorophyll, 55–63° N, 2009", 26, MUTED, linespacing=1.4)
        sx, ys = bars(ax, BLOOM, 100, 950, 3, 9, range(3, 9), 290, 180, 50, 27, 26, 30,
                      fmt=lambda t: "", label_above=True)
        for m in range(3, 9):
            txt(ax, sx(m + 0.5), 290 + 180 * 3 + 45, MONTHS[m - 3], 26, MUTED, ha="center")
        txt(ax, 50, 980, "Model: EC-Earth-NEMO-PISCES\nSatellite: ESA MERIS", 24, MUTED, linespacing=1.4)
        print("bloom phone: run1 bar", sx(4), sx(5), ys[0], "| sat", sx(6), sx(8), ys[2])
        save(fig, "bloom-timing", phone=True)


# --- Scientific Reports 2025: seasonal time of emergence, Arctic 70-90 N, SSP5-8.5
EMERGE = [("Air temperature", 2033, 2050, False, True),
          ("Sea ice thickness", 2036, 2051, False, False),
          ("Sea ice cover", 2039, 2074, False, False),
          ("Rainfall", 2077, 2096, False, False),
          ("Precipitation", 2090, 2100, True, True)]


def emergence(phone):
    ticks = [2020, 2040, 2060, 2080, 2100]
    if not phone:
        fig, ax = canvas(1200, 595)
        txt(ax, 42, 46, "WHEN ARCTIC CHANGE EMERGES", 18, TITLE)
        txt(ax, 42, 89, "Range of seasonal emergence years, 15 CMIP6 models, SSP5-8.5", 14, MUTED)
        sx, ys = bars(ax, EMERGE, 330, 1120, 2020, 2105, ticks, 140, 66, 42, 16, 13, 18)
        txt(ax, 42, 548, "Arctic 70–90° N · model medians · → after 2100", 13, MUTED)
        print("emergence desktop: temp", sx(2033), sx(2050), ys[0], "| precip", sx(2090), sx(2100), ys[4])
        save(fig, "emergence")
    else:
        fig, ax = canvas(1000, 1310)
        txt(ax, 50, 70, "WHEN ARCTIC\nCHANGE EMERGES", 30, TITLE, linespacing=1.3)
        txt(ax, 50, 205, "Seasonal emergence years,\n15 CMIP6 models, SSP5-8.5", 26, MUTED, linespacing=1.4)
        sx, ys = bars(ax, EMERGE, 100, 900, 2020, 2105, ticks, 290, 160, 50, 27, 26, 26, label_above=True)
        txt(ax, 50, 1235, "Arctic 70–90° N · model medians\n→ after 2100", 24, MUTED, linespacing=1.4)
        print("emergence phone: temp", sx(2033), sx(2050), ys[0], "| precip", sx(2090), sx(2100), ys[4])
        save(fig, "emergence", phone=True)


for f in (bloom, emergence):
    f(False)
    f(True)

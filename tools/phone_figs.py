"""Draw the phone versions of the site's four figures (assets/images/*-phone.webp).

Each is 1000 px wide with text of at least ~38 px, about 13 CSS px on a 343 px phone column.
Pages serve them below 620 px through <picture>; desktop keeps the original figures.
The data are typed in below, from each figure's alt text (published values).

Usage, from the repo root (needs matplotlib, numpy, Pillow and the DejaVu fonts):
    python tools/phone_figs.py            # writes into assets/images
    python tools/phone_figs.py OUT_DIR
"""
import sys, io
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/images"
MONO = font_manager.FontProperties(fname="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
SANS = font_manager.FontProperties(fname="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
c = lambda *v: tuple(x / 255 for x in v)
BG, BG_TERN = c(32, 39, 41), c(29, 33, 37)
TITLE, TEXT, MUTED = c(217, 216, 209), c(232, 227, 218), c(173, 178, 178)
GRID, BAR, ACC, CREAM = c(86, 94, 96), c(127, 151, 145), c(232, 163, 123), c(240, 236, 226)
L, S, T = 27, 26, 30  # label, small, title sizes in pt (dpi 100: 27 pt = 37.5 px)


def canvas(h, bg=BG):
    fig = plt.figure(figsize=(10, h / 100), dpi=100, facecolor=bg)
    return fig, fig.add_axes([0, 0, 1, 1], xlim=(0, 1000), ylim=(h, 0), facecolor=bg)


def save(fig, name):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=100, facecolor=fig.get_facecolor())
    plt.close(fig)
    Image.open(buf).convert("RGB").save(f"{OUT}/{name}-phone.webp", quality=88)


def txt(ax, x, y, s, size=L, color=TEXT, font=MONO, **kw):
    ax.text(x, y, s, fontproperties=font, fontsize=size, color=color, va="center", **kw)


def xaxis(ax, x0, x1, lo, hi, ticks, top, bottom, fmt=str):
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for t in ticks:
        ax.plot([sx(t)] * 2, [top, bottom], color=GRID, lw=1.5)
        txt(ax, sx(t), bottom + 45, fmt(t), size=S, color=MUTED, ha="center")
    return sx


def flyway():
    rows = [("Netherlands · spring", 334, 7), ("Svalbard · spring", 508, 19), ("Netherlands · autumn", 529, 36),
            ("Svalbard · autumn via America", 667, 71), ("Svalbard · autumn via Africa", 937, 55)]
    h = 1180; fig, ax = canvas(h); ax.axis("off")
    txt(ax, 50, 70, "ARCTIC TERN FLYWAY FIT", size=T, color=TITLE)
    txt(ax, 50, 150, "Mean error across the 20\nclosest simulations (km)", size=S, color=MUTED, linespacing=1.4)
    top, step = 250, 160
    sx = xaxis(ax, 60, 950, 0, 1000, [0, 250, 500, 750, 1000], top, top + step * len(rows))
    for i, (lab, v, sd) in enumerate(rows):
        y = top + 50 + i * step
        txt(ax, 50, y, lab); txt(ax, 950, y, str(v), ha="right")
        yb = y + 55
        ax.plot([sx(0), sx(v)], [yb, yb], color=BAR, lw=16, solid_capstyle="butt")
        ax.plot([sx(v - sd), sx(v + sd)], [yb, yb], color=CREAM, lw=3)
        for e in (v - sd, v + sd): ax.plot([sx(e)] * 2, [yb - 16, yb + 16], color=CREAM, lw=3)
        ax.plot(sx(v), yb, "o", ms=16, color=ACC)
    save(fig, "flyway-fit")


def snowmelt():
    rows = [("Canada", 140, 166), ("Taimyr", 145, 172)]
    h = 1060; fig, ax = canvas(h); ax.axis("off")
    txt(ax, 50, 105, "SPRING SNOWMELT\nIN ARCTIC TUNDRA", size=T, color=TITLE, linespacing=1.3)
    txt(ax, 50, 245, "Day of year in two EC-Earth\nequilibrium simulations", size=S, color=MUTED, linespacing=1.4)
    top, step = 340, 230
    sx = xaxis(ax, 90, 930, 130, 180, [130, 140, 150, 160, 170, 180], top, top + step * len(rows) + 10)
    for i, (lab, a, b) in enumerate(rows):
        y = top + 55 + i * step; yl = y + 110
        txt(ax, 50, y, lab)
        ax.plot([sx(a), sx(b)], [yl, yl], color=BAR, lw=4)
        ax.plot(sx(a), yl, "D", ms=20, color=ACC)
        ax.plot(sx(b), yl, "o", ms=22, mfc=BG, mec=CREAM, mew=3.5)
        txt(ax, sx(a), yl - 55, str(a), color=ACC, ha="center"); txt(ax, sx(b), yl - 55, str(b), ha="center")
    ly = top + step * len(rows) + 150
    txt(ax, 50, ly, "◆ 2×CO₂ simulation", color=TEXT); txt(ax, 50, ly + 70, "○ 1×CO₂ simulation", color=TEXT)
    save(fig, "arctic-snowmelt")


def tern():
    rows = [("Svalbard", 0.51, 0.18), ("Netherlands", 0.0, 0.31)]
    h = 900; fig, ax = canvas(h, BG_TERN); ax.axis("off")
    txt(ax, 50, 110, "Crosswind drift\nduring migration", size=34, color=TEXT, font=SANS, linespacing=1.25)
    top, step = 260, 220
    fmt = lambda v: {-0.5: "-0.5", 0: "0", 0.5: "0.5", 1: "1"}[v]
    sx = xaxis(ax, 120, 900, -0.5, 1, [-0.5, 0, 0.5, 1], top, top + step * len(rows) + 10, fmt)
    ax.plot([sx(0)] * 2, [top, top + step * len(rows) + 10], color=c(120, 128, 130), lw=2.5)
    for i, (lab, m, sd) in enumerate(rows):
        y = top + 55 + i * step; ye = y + 95
        txt(ax, 50, y, lab, font=SANS)
        ax.plot([sx(m - sd), sx(m + sd)], [ye, ye], color=ACC, lw=4)
        for e in (m - sd, m + sd): ax.plot([sx(e)] * 2, [ye - 20, ye + 20], color=ACC, lw=4)
        ax.plot(sx(m), ye, "o", ms=22, color=ACC)
    txt(ax, (sx(-0.5) + sx(1)) / 2, top + step * len(rows) + 125, "Drift ratio", size=S, color=MUTED, font=SANS, ha="center")
    save(fig, "arctic-tern-wind")


def kalymnos():
    BAND, MAP, LINE = c(30, 37, 39), c(36, 47, 50), c(110, 124, 122)
    h, my0, my1 = 1150, 150, 900
    fig, ax = canvas(h, BAND); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, my0), 1000, my1 - my0, color=MAP, zorder=0))
    txt(ax, 50, 75, "KALYMNOS / INVENTORY WORKFLOW", size=S, color=TEXT)
    gx, gy = np.meshgrid(np.linspace(0, 1000, 400), np.linspace(my0, my1, 300))
    z = (1.2 * np.exp(-(((gx - 560) / 260) ** 2 + ((gy - 420) / 170) ** 2)) + 0.6 * np.exp(-(((gx - 200) / 220) ** 2 + ((gy - 760) / 200) ** 2))
         + 0.35 * np.sin(gx / 140 + gy / 260) + 0.0006 * gy)
    ax.contour(gx, gy, z, levels=34, colors=[LINE], linewidths=0.9, alpha=0.75, zorder=1)
    for x in (180, 330, 480, 630, 780):  # parcel boundaries
        ax.plot([x + 40, x - 40], [300, 840], color=c(190, 200, 196), lw=1.8, alpha=0.8, zorder=2)
    path = [(170, 800), (290, 720), (390, 720), (470, 620), (560, 600), (640, 500), (760, 470)]
    ax.plot(*zip(*path), color=CREAM, lw=5, zorder=3, solid_joinstyle="round")
    ax.plot(170, 800, "s", ms=22, color=CREAM, zorder=4)
    ax.plot(760, 470, "o", ms=26, color=ACC, zorder=4)
    ax.plot([760, 760, 560], [470, 400, 400], color=ACC, lw=2.5, zorder=3)
    txt(ax, 560, 355, "Verified crag", ha="center", zorder=5)
    ax.plot(860, 290, "D", ms=20, mfc=MAP, mec=ACC, mew=3, zorder=4)
    ax.plot([860, 860, 980], [290, 230, 230], color=ACC, lw=2.5, zorder=3)
    txt(ax, 950, 190, "Unconfirmed\ncandidate", color=ACC, ha="right", linespacing=1.2, zorder=5)
    txt(ax, 50, 960, "Schematic", color=TEXT)
    txt(ax, 50, 1030, "■ Parking   ━ Approach", size=S, color=MUTED)
    txt(ax, 50, 1095, "◇ Inferred location", size=S, color=MUTED)
    save(fig, "kalymnos-inventory")


for f in (flyway, snowmelt, tern, kalymnos): f()

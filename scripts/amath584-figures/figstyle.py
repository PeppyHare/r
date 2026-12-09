"""Shared style and save helper for the AMATH 584 (Trefethen & Bau) figures.

Each lecNN_*.py script in this directory imports this module, draws its figures with
matplotlib, and calls save(fig, "name") to write static/img/amath584/name.svg.

Run a script from anywhere:  python3 scripts/amath584-figures/lec03_norms.py

Conventions
  - White background, black/grey line work, at most two accent colours (ACCENT, ACCENT2).
    The site inverts images in dark mode, so figures must read as black-on-white.
  - Text is converted to paths (no font dependency in the browser).
  - Output is deterministic (fixed hash salt, no date), and lightly minified.
"""
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(REPO, "static", "img", "amath584")
# Optional PNG previews for checking figures by eye; set FIG_PREVIEW_DIR to enable.
PREVIEW = os.environ.get("FIG_PREVIEW_DIR")

BLACK = "#000000"
GREY = "#777777"
LIGHT = "#bbbbbb"
ACCENT = "#1f5fbf"   # blue
ACCENT2 = "#c0392b"  # red

matplotlib.rcParams.update({
    "svg.fonttype": "path",
    "svg.hashsalt": "amath584",
    "font.size": 10,
    "mathtext.fontset": "cm",
    "axes.linewidth": 0.8,
    "axes.prop_cycle": matplotlib.cycler(color=[BLACK, ACCENT, ACCENT2, GREY]),
    "lines.linewidth": 1.2,
    "lines.markersize": 4,
    "legend.frameon": False,
    "figure.figsize": (5.4, 3.3),
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "path.simplify": True,
    "path.simplify_threshold": 0.2,
})


def _minify(svg: str) -> str:
    svg = re.sub(r"<\?xml[^>]*\?>\s*", "", svg)
    svg = re.sub(r"<!DOCTYPE[^>]*>\s*", "", svg)
    svg = re.sub(r"<metadata>.*?</metadata>\s*", "", svg, flags=re.S)
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    # Round long decimals to 2 places, but only in path data and point lists. Transforms
    # must keep full precision: glyph scales such as scale(0.015625) would otherwise change.
    def _round(m):
        return ("%.2f" % float(m.group())).rstrip("0").rstrip(".")

    def _attr(m):
        return m.group(1) + re.sub(r"-?\d+\.\d{3,}", _round, m.group(2)) + '"'

    svg = re.sub(r'(\s(?:d|points)=")([^"]*)"', _attr, svg)
    svg = re.sub(r">\s+<", "><", svg)
    svg = re.sub(r"\s*\n\s*", " ", svg)
    svg = re.sub(r" {2,}", " ", svg)
    return svg.strip() + "\n"


def save(fig, name: str, pad: float = 0.05) -> str:
    """Write static/img/amath584/<name>.svg (minified) and return its path."""
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".svg")
    fig.savefig(path, format="svg", bbox_inches="tight", pad_inches=pad, metadata={"Date": None})
    with open(path) as f:
        svg = _minify(f.read())
    with open(path, "w") as f:
        f.write(svg)
    if PREVIEW:
        os.makedirs(PREVIEW, exist_ok=True)
        fig.savefig(os.path.join(PREVIEW, name + ".png"), dpi=110, bbox_inches="tight", pad_inches=pad)
    plt.close(fig)
    print("%-45s %6.1f KB" % (name + ".svg", os.path.getsize(path) / 1024))
    return path

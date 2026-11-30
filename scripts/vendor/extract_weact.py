#!/usr/bin/env python3
"""WeAct MiniSTM32H743/H750 (HW V12) and STM32G474 CoreBoard (V10): header pin tables from vendor schematic PDFs.

Needs poppler's pdftotext. Usage: extract_weact.py <MiniSTM32H7xx checkout> <STM32G474CoreBoard checkout>

Pin tokens (PIP1nn / PIP2nn = connector pin nn) sit just below their net label in the
PDF word boxes; each token is matched to the label directly above it. Power pins that
are drawn as symbols (GND, 3V3, 5V) have no label word and are filled from the
rendered schematic, listed in OVERRIDES. Every table was also checked by eye against
a 300 dpi render of the header symbols.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import head_commit, write_curated  # noqa: E402

LABEL = re.compile(r"P[A-K]\d{1,2}(_BOOT0)?|GND|3\.3V|3V3|5V|VCC|VB|VBAT_Pin|NRST|VREF\+")


def words(pdf):
    html = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    out = []
    for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', html):
        x0, y0, x1, y1 = map(float, m.groups()[:4])
        out.append((x0, y0, x1, y1, m.group(5)))
    return out


def table(ws, tag, count, xlim, ylim, xtol, dymin=1.5, yslack=0):
    """tag is 'P1' or 'P2'; returns {pin: label or None}."""
    toks = {}
    for w in ws:
        m = re.fullmatch(r"PI" + tag + r"0?(\d{1,2})", w[4])
        if m and 1 <= int(m.group(1)) <= count and xlim[0] < w[0] < xlim[1] and ylim[0] < w[1] < ylim[1]:
            toks[int(m.group(1))] = w
    cands = [w for w in ws if LABEL.fullmatch(w[4]) and xlim[0] - 25 < w[0] < xlim[1] + 70 and ylim[0] - 12 < w[1] < ylim[1] + yslack]
    out = {}
    for n in range(1, count + 1):
        t = toks.get(n)
        best = None
        if t:
            for c in cands:
                dy = t[1] - c[1]
                dx = abs((c[0] + c[2]) / 2 - (t[0] + t[2]) / 2)
                if dymin < dy < 6 and dx < xtol and (best is None or dx < best[0]):
                    best = (dx, c[4])
        out[n] = best[1] if best else None
    return out


def headers(tables):
    return [{"name": name, "pins": [{"position": n, "pn": pins[n]} for n in sorted(pins)]} for name, pins in tables.items()]


h7_repo, g4_repo = Path(sys.argv[1]), Path(sys.argv[2])

# ---- WeAct MiniSTM32H7xx V12 (H743 and H750 share the PCB) ---------------
h7_rel = "Hardware/STM32H7xx SchDoc V12.pdf"
ws = words(h7_repo / h7_rel)
p1 = table(ws, "P1", 44, (500, 650), (80, 215), 22)
p2 = table(ws, "P2", 44, (650, 800), (80, 215), 22)
OVERRIDES = {  # symbol-drawn power pins and one label shadowed by a stray GND word
    "P1": {1: "GND", 2: "5V"},
    "P2": {1: "GND", 2: "3V3", 23: "PA6", 41: "3V3", 42: "5V", 43: "GND", 44: "GND"},
}
p1.update(OVERRIDES["P1"])
p2.update(OVERRIDES["P2"])
assert all(p1.values()) and all(p2.values()), "unresolved H7 pins"
h7_source = {
    "name": "WeActStudio/MiniSTM32H7xx",
    "url": "https://github.com/WeActStudio/MiniSTM32H7xx",
    "commit": head_commit(h7_repo),
    "license": "GPL-3.0 (repository LICENSE)",
    "files": [h7_rel, "Hardware/STM32H7xx_BoardShape Board Shape 外形 V12.pdf"],
}
for slug in ("weact-studio-ministm32h743vitx", "weact-studio-ministm32h750vbtx"):
    write_curated(slug, {
        "source": h7_source,
        "method": "schematic PDF word-box matching of P1/P2 pin tokens to net labels, checked against a rendered schematic",
        "headers": headers({"P1": p1, "P2": p2}),
        "physical": {
            "outline_mm": {"width": 40.64, "height": 66.88},
            "source": "vendor_drawing",
            "mounting_holes": [],
            "pads": [],
        },
        "notes": [
            "Outline from the vendor board-shape drawing dimensions (40.64 x 66.88 mm, 3.1 mm mounting holes).",
            "Pad coordinates and mounting hole positions are not extracted: the drawing does not state which header row carries odd versus even pins.",
        ],
    })

# ---- WeAct STM32G474 CoreBoard V10 (QFN48) -------------------------------
g4_rel = "Hardware/QFN48/WeAct-STM32G474CoreBoard_V10_SchDoc.pdf"
ws = words(g4_repo / g4_rel)
g1 = table(ws, "P1", 24, (200, 420), (180, 260), 45, dymin=-1, yslack=70)
g2 = table(ws, "P2", 24, (200, 420), (255, 340), 45, dymin=-1, yslack=70)
assert all(g1.values()) and all(g2.values()), "unresolved G474 pins"
write_curated("weact-studio-stm32g474-coreboard", {
    "source": {
        "name": "WeActStudio/WeActStudio.STM32G474CoreBoard",
        "url": "https://github.com/WeActStudio/WeActStudio.STM32G474CoreBoard",
        "commit": head_commit(g4_repo),
        "license": "none stated in repository",
        "files": [g4_rel, "Hardware/QFN48/WeAct-STM32G474CoreBoard_V10 Board Shape 外形.pdf"],
    },
    "method": "schematic PDF word-box matching of P1/P2 pin tokens to net labels, checked against a rendered schematic",
    "headers": headers({"P1": g1, "P2": g2}),
    "physical": {
        "outline_mm": {"width": 36.28, "height": 28.14},
        "source": "vendor_drawing",
        "mounting_holes": [],
        "pads": [],
    },
    "notes": [
        "Outline from the dimensioned vendor board-shape drawing (36.28 x 28.14 mm, 2.54 mm pitch headers).",
        "Pin 'VB' is the schematic net label, kept as written.",
        "No license is stated in the vendor repository; treat the derived data as unlicensed until confirmed with the vendor.",
        "Pad coordinates not extracted: the drawing does not state which header row carries odd versus even pins.",
    ],
})

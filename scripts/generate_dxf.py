#!/usr/bin/env python3
"""Generate deterministic DXF R12 board outlines and pad drills.

Where dimensions are unknown a 20 x 20 mm placeholder outline is emitted and
the board is recorded in gen/missing_dims.csv by scripts/report.py.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, DXF, GEN, load_json  # noqa: E402

PLACEHOLDER = 20.0


def line(x1, y1, x2, y2):
    return [
        "0", "LINE", "8", "OUTLINE",
        "10", f"{x1:.4f}", "20", f"{y1:.4f}", "30", "0.0",
        "11", f"{x2:.4f}", "21", f"{y2:.4f}", "31", "0.0",
    ]


def circle(x, y, radius):
    return [
        "0", "CIRCLE", "8", "PADS",
        "10", f"{x:.4f}", "20", f"{y:.4f}", "30", "0.0",
        "40", f"{radius:.4f}",
    ]


def emit_dxf(doc) -> str:
    physical = doc["physical"]
    outline = physical["outline_mm"]
    if outline:
        width, height = outline["width"], outline["height"]
    else:
        width = height = PLACEHOLDER

    body = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "0", "ENDSEC"]
    body += ["0", "SECTION", "2", "ENTITIES"]
    body += line(0, 0, width, 0)
    body += line(width, 0, width, height)
    body += line(width, height, 0, height)
    body += line(0, height, 0, 0)
    for pad in physical["pads"] or []:
        body += circle(pad["x"], pad["y"], 0.85)
    body += ["0", "ENDSEC", "0", "EOF"]
    return "\n".join(body) + "\n"


def main():
    DXF.mkdir(parents=True, exist_ok=True)
    count = 0
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        (DXF / f"{doc['identity']['slug']}.dxf").write_text(emit_dxf(doc), encoding="utf-8")
        count += 1
    print(f"generate_dxf: {count} DXF files in {DXF}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Parse piit79 Kicad-STM32 footprints/symbols for third-party card geometry.

Extracts through-hole pad coordinates, courtyard extents, 3D model references,
and legacy-symbol pin names. This is the only physical-dimension source for the
Batch 1 cards; anything unmatched stays null and is reported as missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import NORMALIZED, RAW, provenance, write_json  # noqa: E402

SRC = "Kicad-STM32"
PROV = provenance(SRC)

PAD_RE = re.compile(
    r"\(pad\s+(\S+)\s+(\S+)\s+(\S+)\s+\(at\s+([-\d.]+)\s+([-\d.]+)\)"
)
DRILL_RE = re.compile(r"\(drill\s+([-\d.]+)")
LINE_RE = re.compile(
    r"\(fp_line\s+\(start\s+([-\d.]+)\s+([-\d.]+)\)\s+\(end\s+([-\d.]+)\s+([-\d.]+)\)\s+\(layer\s+([\w.]+)\)"
)
MODEL_RE = re.compile(r"\(model\s+([^\s)]+)")
PIN_RE = re.compile(r"^X\s+(\S+)\s+(\S+)\s")


def card_key(stem: str) -> str:
    name = re.sub(r"^YAAJ_", "", stem)
    name = re.sub(r"_\d+$", "", name)
    return name.replace("_", " ")


def parse_footprint(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    pads = []
    for line in text.splitlines():
        match = PAD_RE.search(line)
        if not match:
            continue
        number, kind, _shape, x, y = match.groups()
        drill = DRILL_RE.search(line)
        pads.append(
            {
                "number": int(number) if number.isdigit() else number,
                "kind": kind,
                "x": float(x),
                "y": float(y),
                "drill_mm": float(drill.group(1)) if drill else None,
            }
        )

    coords = []
    for x1, y1, x2, y2, layer in LINE_RE.findall(text):
        if layer in {"F.CrtYd", "Edge.Cuts"}:
            coords.extend([(float(x1), float(y1)), (float(x2), float(y2))])

    outline = None
    if coords:
        xs = [point[0] for point in coords]
        ys = [point[1] for point in coords]
        outline = {"width": round(max(xs) - min(xs), 3), "height": round(max(ys) - min(ys), 3)}

    deltas = set()
    for axis in ("x", "y"):
        values = sorted({pad[axis] for pad in pads})
        for left, right in zip(values, values[1:]):
            delta = round(right - left, 3)
            if 1.0 <= delta <= 5.0:
                deltas.add(delta)

    pads.sort(key=lambda pad: (pad["x"], pad["y"]))
    return {
        "file": path.name,
        "outline_mm": outline,
        "pads": pads,
        "pitch_mm": min(deltas) if deltas else None,
        "models": sorted({Path(model).name for model in MODEL_RE.findall(text)}),
    }


def parse_symbol(path: Path) -> dict:
    pins = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = PIN_RE.match(raw)
        if match:
            name, number = match.group(1), match.group(2)
            pins[number] = name
    return {"file": path.name, "pins": pins}


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else RAW / SRC
    target = Path(argv[2]) if len(argv) > 2 else NORMALIZED

    footprints = {}
    for path in sorted((root / "Footprints").glob("*.kicad_mod")):
        key = card_key(path.stem)
        doc = parse_footprint(path)
        entry = footprints.setdefault(key, {"variants": [], "outline_mm": None, "pads": [], "pitch_mm": None, "models": []})
        entry["variants"].append(path.stem)
        if doc["pads"] and not entry["pads"]:
            entry.update(
                {
                    "outline_mm": doc["outline_mm"],
                    "pads": doc["pads"],
                    "pitch_mm": doc["pitch_mm"],
                    "models": doc["models"],
                }
            )

    symbols = {}
    for path in sorted((root / "Symbols").glob("*.lib")):
        key = card_key(path.stem)
        doc = parse_symbol(path)
        if doc["pins"] and key not in symbols:
            symbols[key] = doc

    write_json(
        target / "kicad.json",
        {
            "source": SRC,
            "commit": PROV["commit"],
            "license": PROV["license"],
            "footprints": footprints,
            "symbols": symbols,
        },
    )
    print(f"parse_kicad: {len(footprints)} cards with footprints, {len(symbols)} symbols")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

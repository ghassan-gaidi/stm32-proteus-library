#!/usr/bin/env python3
"""Generate KiCad `.kicad_mod` footprints from canonical board documents.

Physically measured cards emit their real pad ring. Cards without dimensions
emit a clearly labelled placeholder courtyard so the gap is visible rather than
mistaken for measured geometry.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, GEN, load_json  # noqa: E402

PLACEHOLDER = 20.0


def emit_footprint(name: str, doc) -> str:
    escape = name.replace('"', "")
    lines = [
        f'(footprint "{escape}" (version 20211014) (generator stm32_proteus)',
        '  (layer "F.Cu")',
        f'  (descr "{doc["identity"]["vendor"]} {escape}")',
        f'  (fp_text reference "REF**" (at 0 0) (layer "F.SilkS")',
        "    (effects (font (size 1 1) (thickness 0.15)))",
        "  )",
        f'  (fp_text value "{escape}" (at 0 2.54) (layer "F.Fab") hide',
        "    (effects (font (size 1 1) (thickness 0.15)))",
        "  )",
    ]

    physical = doc["physical"]
    outline = physical["outline_mm"]
    if outline:
        width = outline["width"]
        height = outline["height"]
    else:
        width = height = PLACEHOLDER
        lines.append('  (fp_text user "DIMS UNKNOWN - placeholder outline" (at 0 -2.54) (layer "F.Fab")')
        lines.append("    (effects (font (size 0.8 0.8)))")
        lines.append("  )")

    x0, y0 = 0.0, 0.0
    lines.extend(
        [
            f"  (fp_line (start {x0:.2f} {y0:.2f}) (end {x0 + width:.2f} {y0:.2f}) (layer \"F.SilkS\") (width 0.12))",
            f"  (fp_line (start {x0 + width:.2f} {y0:.2f}) (end {x0 + width:.2f} {y0 + height:.2f}) (layer \"F.SilkS\") (width 0.12))",
            f"  (fp_line (start {x0 + width:.2f} {y0 + height:.2f}) (end {x0:.2f} {y0 + height:.2f}) (layer \"F.SilkS\") (width 0.12))",
            f"  (fp_line (start {x0:.2f} {y0 + height:.2f}) (end {x0:.2f} {y0:.2f}) (layer \"F.SilkS\") (width 0.12))",
        ]
    )

    if physical["pads"]:
        for pad in physical["pads"]:
            drill = pad.get("drill_mm")
            drill_text = f" (drill {drill:g})" if drill else " (drill 1)"
            lines.append(
                f'  (pad "{pad["number"]}" thru_hole circle (at {pad["x"]:.2f} {pad["y"]:.2f})'
                f' (size 1.7 1.7){drill_text} (layers "*.Cu" "*.Mask"))'
            )

    lines.append(")")
    return "\n".join(lines) + "\n"


def main():
    out = GEN / "kicad"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    measured = 0
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        if doc["physical"]["outline_mm"]:
            measured += 1
        slug = doc["identity"]["slug"]
        (out / f"{slug}.kicad_mod").write_text(emit_footprint(doc["identity"]["name"], doc), encoding="utf-8")
        count += 1
    print(f"generate_kicad_mod: {count} footprints ({measured} measured, {count - measured} placeholder) in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

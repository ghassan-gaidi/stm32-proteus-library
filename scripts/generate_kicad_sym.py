#!/usr/bin/env python3
"""Generate KiCad 6+ `.kicad_sym` symbols from canonical board documents.

Symbols use header pins when physical pin data exists, otherwise the board's
documented used-pin list. Output is deterministic and requires no KiCad binary.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, GEN, load_json  # noqa: E402


def symbol_pins(doc):
    pins = []
    if doc["headers"]:
        for header in doc["headers"]:
            for pin in header["pins"]:
                pins.append((pin["pn"] or (pin["names"][0] if pin["names"] else ""), pin["position"], pin["power"]))
    else:
        for pin in doc["used_pins"]:
            if pin["kind"] == "virtual":
                continue
            pins.append((pin["pin"], pin["pin"], pin["kind"] == "power"))
    if not pins:
        pins = [(doc["mcu"]["part_number"] or "NC", "1", False)]
    return pins[:128]


def emit_symbol(name: str, doc) -> str:
    pins = symbol_pins(doc)
    half = (len(pins) + 1) // 2
    left = pins[:half]
    right = pins[half:]
    spacing = 2.54
    rows = max(len(left), len(right), 1)
    height = rows * spacing + spacing * 2
    width = 20.32
    escape = name.replace('"', "")

    lines = [
        "(kicad_symbol_lib (version 20211014) (generator stm32_proteus)",
        f'  (symbol "{escape}"',
        "    (pin_names (offset 1.016))",
        "    (in_bom yes) (on_board yes)",
        f'    (property "Reference" "U" (at 0 {height / 2 + 2.54:.2f} 0)',
        "      (effects (font (size 1.27 1.27)))",
        "    )",
        f'    (property "Value" "{escape}" (at 0 {-height / 2 - 2.54:.2f} 0)',
        "      (effects (font (size 1.27 1.27)))",
        "    )",
        f'    (property "Footprint" "{escape}" (at 0 0 0)',
        "      (effects (font (size 1.27 1.27)) hide)",
        "    )",
        f'    (property "Datasheet" "{doc["identity"]["url"] or ""}" (at 0 0 0)',
        "      (effects (font (size 1.27 1.27)) hide)",
        "    )",
        f'    (symbol "{escape}_0_1"',
        f"      (rectangle (start {-width / 2:.2f} {height / 2:.2f}) (end {width / 2:.2f} {-height / 2:.2f})",
        "        (stroke (width 0.254) (type default))",
        "        (fill (type background))",
        "      )",
        "    )",
        f'    (symbol "{escape}_1_1"',
    ]

    for index, (pin_name, number, power) in enumerate(left):
        y = height / 2 - spacing * (index + 1)
        lines.extend(
            pin_block(pin_name, number, "power_in" if power else "bidirectional", -width / 2 - 2.54, y, 0)
        )
    for index, (pin_name, number, power) in enumerate(right):
        y = height / 2 - spacing * (index + 1)
        lines.extend(
            pin_block(pin_name, number, "power_in" if power else "bidirectional", width / 2 + 2.54, y, 180)
        )

    lines.extend(["    )", "  )", ")"])
    return "\n".join(lines) + "\n"


def pin_block(pin_name, number, electrical, x, y, angle):
    name = str(pin_name or "NC").replace('"', "")
    num = str(number).replace('"', "")
    return [
        f'      (pin {electrical} line (at {x:.2f} {y:.2f} {angle}) (length 2.54)',
        f'        (name "{name}" (effects (font (size 1.27 1.27))))',
        f'        (number "{num}" (effects (font (size 1.27 1.27))))',
        "      )",
    ]


def main():
    out = GEN / "kicad"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        slug = doc["identity"]["slug"]
        (out / f"{slug}.kicad_sym").write_text(emit_symbol(doc["identity"]["name"], doc), encoding="utf-8")
        count += 1
    print(f"generate_kicad_sym: {count} symbols in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

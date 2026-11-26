#!/usr/bin/env python3
"""Parse the STM32 Arduino core: boards.txt entries and variant pin maps.

Variant headers map MCU port pins to Arduino pin names/numbers
(`#define PA5 PIN_A5`). These names are used for third-party cards only; they
never override ST signal names.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import NORMALIZED, RAW, provenance, write_json  # noqa: E402

SRC = "Arduino_Core_STM32"
PROV = provenance(SRC)

DEFINE_RE = re.compile(r"^\s*#define\s+([A-Z][A-Z0-9_]*)\s+(\S+)")


def parse_boards_txt(path: Path):
    entries = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        match = re.match(r"^[^.]+\.menu\.pnum\.([^.]+)(?:\.(.+))?$", key)
        if not match:
            continue
        board_id, prop = match.groups()
        entry = entries.setdefault(board_id, {"id": board_id, "props": {}})
        if prop is None:
            entry["name"] = value
        else:
            entry["props"][prop] = value
    return entries


def parse_variant_header(path: Path) -> dict:
    pins = {}
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = DEFINE_RE.match(raw)
        if not match:
            continue
        name, value = match.groups()
        if name.endswith(("_ALT1", "_ALT2", "_ALT3", "_ALT4")):
            continue
        if not re.match(r"^P[A-Z]\d+$", name):
            continue
        if value == "PIN_" + name[1:]:
            arduino = name[1:]
        elif value.isdigit():
            arduino = f"D{value}"
        elif value.startswith("PIN_"):
            arduino = value[4:]
        else:
            continue
        pins[name] = arduino
    return pins


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else RAW / SRC
    target = Path(argv[2]) if len(argv) > 2 else NORMALIZED

    boards_txt = root / "boards.txt"
    if not boards_txt.exists():
        print(f"parse_arduino: missing {boards_txt}", file=sys.stderr)
        return 1

    entries = parse_boards_txt(boards_txt)
    variants = {}
    for variant_dir in sorted((root / "variants").glob("*/*")):
        if not variant_dir.is_dir():
            continue
        headers = sorted(variant_dir.glob("variant_*.h"))
        if not headers:
            continue
        key = f"{variant_dir.parent.name}/{variant_dir.name}"
        merged = {}
        for header in headers:
            merged.update(parse_variant_header(header))
        if merged:
            variants[key] = {"pins": merged, "variants": [h.name for h in headers]}

    boards = {}
    for board_id, entry in sorted(entries.items()):
        props = entry["props"]
        boards[board_id] = {
            "id": board_id,
            "name": entry.get("name"),
            "variant": props.get("build.variant"),
            "variant_h": props.get("build.variant_h"),
            "product_line": props.get("build.product_line"),
            "max_size": props.get("upload.maximum_size"),
            "max_data_size": props.get("upload.maximum_data_size"),
        }

    write_json(
        target / "arduino.json",
        {
            "source": SRC,
            "commit": PROV["commit"],
            "license": "BSD-3-Clause (per-file)",
            "boards": boards,
            "variants": variants,
        },
    )
    print(
        f"parse_arduino: {len(boards)} boards.txt entries, "
        f"{len(variants)} variant pin maps"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

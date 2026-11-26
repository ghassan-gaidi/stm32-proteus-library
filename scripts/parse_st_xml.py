#!/usr/bin/env python3
"""Parse STM32_open_pin_data/mcu/*.xml into canonical MCU documents.

One document per XML file (package/part-group variant). Each document carries
the full pin list and signal names from ST, expanded part-number aliases, and
per-field provenance. Alternate-function numbers are attached later by
scripts/merge.py from the embassy overlay, because ST's open pin data does not
include AF indices.
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import (  # noqa: E402
    CANON_MCUS,
    RAW,
    expand_part_numbers,
    parse_int,
    pin_position,
    provenance,
    safe_filename,
    slugify,
    write_json,
)

SRC = "STM32_open_pin_data"
PROV = provenance(SRC)


def text_of(node, tag, default=None):
    child = node.find(f"{{*}}{tag}")
    return child.text.strip() if child is not None and child.text else default


def parse_file(path: Path) -> dict:
    root = ET.parse(path).getroot()
    stem = path.stem

    flash_kb = []
    for node in root.findall("{*}Flash"):
        value = parse_int(node.text)
        if value is not None:
            flash_kb.append(value)
    ram_kb = parse_int(text_of(root, "Ram"))
    frequency = text_of(root, "Frequency")
    frequency_mhz = float(frequency) if frequency else None
    if frequency_mhz is not None and frequency_mhz.is_integer():
        frequency_mhz = int(frequency_mhz)

    pins = []
    for node in root.findall("{*}Pin"):
        name = (node.get("Name") or "").strip()
        signals = []
        for signal in node.findall("{*}Signal"):
            signal_name = (signal.get("Name") or "").strip()
            if signal_name:
                signals.append({"name": signal_name, "af": None})
        pins.append(
            {
                "position": pin_position(node.get("Position")),
                "name": name,
                "name_base": name.split("-")[0],
                "type": node.get("Type"),
                "signals": signals,
            }
        )

    def sort_key(pin):
        pos = pin["position"]
        return (0, pos, "") if isinstance(pos, int) else (1, 0, str(pos))

    pins.sort(key=sort_key)
    flash_options = sorted({kb * 1024 for kb in flash_kb})

    return {
        "schema_version": "1.0",
        "identity": {
            "part_number": stem,
            "slug": slugify(safe_filename(stem)),
            "st_ref_name": stem,
            "family": root.get("Family"),
            "line": root.get("Line"),
            "package": root.get("Package"),
            "core": text_of(root, "Core"),
            "frequency_mhz": frequency_mhz,
            "part_aliases": expand_part_numbers(stem),
            "source": SRC,
        },
        "memory": {
            "flash_bytes": flash_options[0] if flash_options else None,
            "ram_bytes": ram_kb * 1024 if ram_kb is not None else None,
            "flash_options_bytes": flash_options,
        },
        "af": {},
        "pins": pins,
        "provenance": {
            "identity": PROV,
            "memory": PROV,
            "pins": PROV,
            "af": {"source": None, "commit": None, "license": None},
        },
        "licenses": {"data": ["BSD-3-Clause"]},
    }


def main(argv):
    source = Path(argv[1]) if len(argv) > 1 else RAW / SRC / "mcu"
    target = Path(argv[2]) if len(argv) > 2 else CANON_MCUS
    target.mkdir(parents=True, exist_ok=True)

    files = sorted(source.glob("*.xml"))
    if not files:
        print(f"parse_st_xml: no XML files under {source}", file=sys.stderr)
        return 1

    count = 0
    failures = 0
    for path in files:
        try:
            doc = parse_file(path)
        except ET.ParseError as exc:
            failures += 1
            print(f"parse_st_xml: {path.name}: {exc}", file=sys.stderr)
            continue
        write_json(target / f"{safe_filename(path.stem)}.json", doc)
        count += 1

    print(f"parse_st_xml: wrote {count} MCU documents to {target} ({failures} failures)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

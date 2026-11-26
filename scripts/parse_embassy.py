#!/usr/bin/env python3
"""Extract alternate-function numbers and the MCU union from embassy chips.

stm32-data-generated has one JSON per part. Most (but not all) carry an `af`
index on each peripheral pin entry; F1 parts instead rely on AFIO remapping and
therefore produce an empty AF map, which is recorded as missing rather than
invented. ST remains authoritative for the signal list.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import (  # noqa: E402
    CANON_MCUS,
    NORMALIZED,
    RAW,
    load_json,
    provenance,
    write_json,
)

SRC = "stm32-data-generated"
PROV = provenance(SRC)


def memory_totals(chip: dict):
    flash = 0
    ram = 0
    for group in chip.get("memory", []):
        for block in group:
            kind = block.get("kind")
            size = block.get("size") or 0
            if kind == "flash" and "BANK" in (block.get("name") or ""):
                flash += size
            elif kind == "ram":
                ram += size
    return flash or None, ram or None


def main(argv):
    source = Path(argv[1]) if len(argv) > 1 else RAW / SRC / "data" / "chips"
    target = Path(argv[2]) if len(argv) > 2 else NORMALIZED

    alias_to_slug = {}
    aliases = set()
    for path in sorted(CANON_MCUS.glob("*.json")):
        doc = load_json(path)
        for alias in doc["identity"]["part_aliases"]:
            alias_to_slug[alias] = doc["identity"]["slug"]
            aliases.add(alias)

    files = sorted(source.glob("*.json"))
    if not files:
        print(f"parse_embassy: no chip JSON under {source}", file=sys.stderr)
        return 1

    af_map = {}
    index = {}
    union = set(aliases)

    for path in files:
        chip = load_json(path)
        name = chip["name"].upper()
        union.add(name)
        flash, ram = memory_totals(chip)
        packages = [pkg.get("name") for pkg in chip.get("packages", [])]

        index[name] = {
            "family": chip.get("family"),
            "line": chip.get("line"),
            "packages": packages,
            "flash_bytes": flash,
            "ram_bytes": ram,
        }

        referenced = name in alias_to_slug or any(
            alias.startswith(name) for alias in aliases if len(alias) - len(name) <= 3
        )
        if not referenced:
            continue

        pins = {}
        for core in chip.get("cores", []):
            for peripheral in core.get("peripherals", []):
                for pin in peripheral.get("pins", []):
                    af = pin.get("af")
                    if af is None:
                        continue
                    pins.setdefault(pin["pin"], set()).add(
                        (peripheral["name"], pin.get("signal", ""), int(af))
                    )

        af_map[name] = {
            "family": chip.get("family"),
            "flash_bytes": flash,
            "ram_bytes": ram,
            "af": {
                pin: [list(entry) for entry in sorted(values)]
                for pin, values in sorted(pins.items())
            },
        }

    write_json(
        target / "embassy_af.json",
        {
            "source": SRC,
            "commit": PROV["commit"],
            "license": PROV["license"],
            "chips": af_map,
        },
    )
    write_json(
        target / "mcu_union.json",
        {
            "source": SRC,
            "commit": PROV["commit"],
            "st_part_aliases": len(aliases),
            "embassy_chips": len(index),
            "union": len(union),
            "chips": index,
        },
    )

    print(
        f"parse_embassy: {len(index)} chips, {len(af_map)} with AF overlay, "
        f"union with ST aliases {len(union)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

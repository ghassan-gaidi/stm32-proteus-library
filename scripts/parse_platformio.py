#!/usr/bin/env python3
"""Parse platform-ststm32 board metadata into a normalized index."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import NORMALIZED, RAW, load_json, provenance, write_json  # noqa: E402

SRC = "platform-ststm32"
PROV = provenance(SRC)


def cpu_hz(value):
    if value is None:
        return None
    match = re.search(r"\d+", str(value))
    return int(match.group(0)) if match else None


def main(argv):
    source = Path(argv[1]) if len(argv) > 1 else RAW / SRC / "boards"
    target = Path(argv[2]) if len(argv) > 2 else NORMALIZED

    files = sorted(source.glob("*.json"))
    if not files:
        print(f"parse_platformio: no board JSON under {source}", file=sys.stderr)
        return 1

    boards = {}
    for path in files:
        doc = load_json(path)
        build = doc.get("build", {})
        upload = doc.get("upload", {})
        vendor = doc.get("vendor") or "Unknown"
        boards[path.stem] = {
            "id": path.stem,
            "name": doc.get("name") or path.stem,
            "vendor": vendor,
            "url": doc.get("url"),
            "mcu": build.get("mcu"),
            "f_cpu_hz": cpu_hz(build.get("f_cpu")),
            "flash_bytes": upload.get("maximum_size"),
            "ram_bytes": upload.get("maximum_ram_size"),
            "debug": sorted((doc.get("debug") or {}).get("default_tools") or []),
            "variant": build.get("variant"),
            "variant_h": (build.get("arduino") or {}).get("variant_h"),
            "product_line": build.get("product_line"),
            "is_st": vendor == "ST",
        }

    write_json(
        target / "platformio.json",
        {
            "source": SRC,
            "commit": PROV["commit"],
            "license": PROV["license"],
            "boards": boards,
        },
    )
    st = sum(1 for board in boards.values() if board["is_st"])
    print(f"parse_platformio: {len(boards)} boards ({st} ST, {len(boards) - st} third-party)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""Generate per-board pinout CSV and Markdown from canonical board documents."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, GEN, load_json  # noqa: E402

HEADER = ["position", "pn", "silkscreen", "arduino", "morpho", "power", "af"]


def rows_for(doc):
    rows = []
    if doc["headers"]:
        for header in doc["headers"]:
            for pin in header["pins"]:
                names = pin["names"]
                rows.append(
                    {
                        "position": pin["position"],
                        "pn": pin["pn"] or "",
                        "silkscreen": " ".join(names),
                        "arduino": " ".join(n.split(":", 1)[1] for n in names if n.startswith("arduino:")),
                        "morpho": "",
                        "power": "yes" if pin["power"] else "",
                        "af": ";".join(
                            f"{peripheral}:{signal}:{af}" for peripheral, signal, af in pin["af"]
                        ),
                    }
                )
    else:
        for pin in doc["used_pins"]:
            rows.append(
                {
                    "position": "",
                    "pn": pin["pin"],
                    "silkscreen": pin["label"] or "",
                    "arduino": "",
                    "morpho": "",
                    "power": "yes" if pin["kind"] == "power" else "",
                    "af": ";".join(
                        f"{peripheral}:{signal}:{af}" for peripheral, signal, af in pin.get("af", [])
                    ),
                }
            )
    return rows


def main():
    out = GEN / "pinout"
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        slug = doc["identity"]["slug"]
        rows = rows_for(doc)

        with (out / f"{slug}.csv").open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=HEADER)
            writer.writeheader()
            writer.writerows(rows)

        lines = [
            f"# {doc['identity']['name']}",
            "",
            f"- Vendor: {doc['identity']['vendor']}",
            f"- Kind: {doc['identity']['kind']} (batch {doc['identity']['batch']})",
            f"- MCU: {doc['mcu']['part_number']} ({doc['mcu']['package']})",
            f"- Flash/RAM: {doc['mcu']['flash_bytes']} B / {doc['mcu']['ram_bytes']} B",
            f"- Physical: {doc['physical']['source'] or 'unknown'}",
            "",
        ]
        if rows:
            lines.append("| Position | Pin | Silkscreen | Arduino | Power | AF |")
            lines.append("|---|---|---|---|---|---|")
            for row in rows:
                lines.append(
                    f"| {row['position']} | {row['pn']} | {row['silkscreen']} | {row['arduino']} | {row['power']} | {row['af']} |"
                )
        else:
            lines.append("_No pins available from the current sources._")
        (out / f"{slug}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        count += 1

    print(f"generate_pinout: {count} CSV/MD pairs in {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

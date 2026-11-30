#!/usr/bin/env python3
"""Write per-batch Proteus packaging manifests.

The .LIB/.IDX format is undocumented and GUI-only, so automation stops here:
each batch gets an ordered CSV and a Markdown checklist pointing at the exact
pinout, symbol, footprint and DXF the operator needs for the repetitive GUI
step. Batch 5 lists MCU parts that have no board document.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, CANON_MCUS, ROOT, load_json, write_json  # noqa: E402

PROTEUS = ROOT / "proteus"

BOARD_HEADER = [
    "board",
    "slug",
    "vendor",
    "kind",
    "mcu",
    "package",
    "header_pins",
    "used_pins",
    "outline_mm",
    "physical_source",
    "pinout_csv",
    "kicad_symbol",
    "kicad_mod",
    "dxf",
    "models",
    "vsm",
    "primitive",
    "status",
]

MCU_HEADER = [
    "part_number",
    "slug",
    "family",
    "package",
    "core",
    "pins",
    "flash_bytes",
    "ram_bytes",
    "aliases",
    "canonical_json",
    "vsm",
    "primitive",
    "status",
]


def dims_text(physical):
    outline = physical["outline_mm"]
    if not outline:
        return ""
    return f"{outline['width']}x{outline['height']}"


def status_of(doc):
    if doc["headers"] and doc["physical"]["outline_mm"] and doc["physical"]["pads"]:
        return "ready_for_gui"
    if doc["headers"]:
        return "missing_physical"
    return "missing_header_geometry"


def board_row(doc):
    slug = doc["identity"]["slug"]
    return {
        "board": doc["identity"]["name"],
        "slug": slug,
        "vendor": doc["identity"]["vendor"],
        "kind": doc["identity"]["kind"],
        "mcu": doc["mcu"]["part_number"] or "",
        "package": doc["mcu"]["package"] or "",
        "header_pins": sum(len(header["pins"]) for header in doc["headers"]),
        "used_pins": len(doc["used_pins"]),
        "outline_mm": dims_text(doc["physical"]),
        "physical_source": doc["physical"]["source"] or "",
        "pinout_csv": f"gen/pinout/{slug}.csv",
        "kicad_symbol": f"gen/kicad/{slug}.kicad_sym",
        "kicad_mod": f"gen/kicad/{slug}.kicad_mod",
        "dxf": f"dxf/{slug}.dxf",
        "models": ";".join(doc["physical"].get("models") or []),
        "vsm": "N/A",
        "primitive": "NULL",
        "status": status_of(doc),
    }


def write_batch(batch: int, rows: list[dict]):
    directory = PROTEUS / f"batch-{batch}"
    directory.mkdir(parents=True, exist_ok=True)

    with (directory / "manifest.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=BOARD_HEADER)
        writer.writeheader()
        writer.writerows(rows)

    counts = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1

    lines = [
        f"# Proteus batch {batch} — packaging manifest",
        "",
        f"Boards: **{len(rows)}**",
        "",
        "| Status | Boards | Meaning |",
        "|---|---|---|",
        f"| ready_for_gui | {counts.get('ready_for_gui', 0)} | header pins + physical outline available |",
        f"| missing_header_geometry | {counts.get('missing_header_geometry', 0)} | MCU used pins only; headers must be added in the GUI |",
        f"| missing_physical | {counts.get('missing_physical', 0)} | header pins exist, outline or pad geometry is missing |",
        "",
        "All devices are schematic/PCB only: `PRIMITIVE=NULL`, `VSM=N/A` (no STM32 VSM in 8.17).",
        "",
        "## Order of work",
        "",
        "1. Open Proteus 8.17 (`wine /opt/proteus/BIN/PDS.EXE`) and the library for this batch.",
        "2. For each row in `manifest.csv`: create the device, assign the pins from `pinout_csv`,",
        "   attach `kicad_mod`/`dxf` as the PCB footprint, set `PRIMITIVE=NULL` and `VSM=N/A`.",
        "3. Save the batch library under `proteus/batch-N/` and tick the board in",
        "   `proteus/batch-N/packaged.csv` (copy of `manifest.csv` plus a `packaged` date column).",
        "",
        "See `docs/proteus-packaging.md` for the full repeatable recipe and attribution rules.",
        "",
        "## Boards",
        "",
        "| # | Board | MCU | Header pins | Used pins | Outline | Status |",
        "|---|---|---|---|---|---|---|",
    ]
    for index, row in enumerate(rows, start=1):
        lines.append(
            f"| {index} | {row['board']} | {row['mcu']} | {row['header_pins']} | "
            f"{row['used_pins']} | {row['outline_mm'] or '—'} | {row['status']} |"
        )

    (directory / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def main():
    boards_by_batch = {}
    referenced = set()
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        boards_by_batch.setdefault(doc["identity"]["batch"], []).append(doc)
        if doc["mcu"]["part_number"]:
            referenced.add(doc["mcu"]["part_number"])

    summary = {}
    for batch in range(1, 5):
        docs = sorted(boards_by_batch.get(batch, []), key=lambda doc: doc["identity"]["name"].lower())
        summary[f"batch-{batch}"] = write_batch(batch, [board_row(doc) for doc in docs])

    # Batch 0 has no devices by definition.
    batch0 = PROTEUS / "batch-0"
    batch0.mkdir(parents=True, exist_ok=True)
    (batch0 / "MANIFEST.md").write_text(
        "# Proteus batch 0 — tooling\n\nNo devices. Batch 0 is the pipeline, schema and manifest tooling.\n",
        encoding="utf-8",
    )

    # Batch 5: MCU parts with no board document.
    mcu_rows = []
    for path in sorted(CANON_MCUS.glob("*.json")):
        doc = load_json(path)
        part = doc["identity"]["part_number"]
        if part in referenced:
            continue
        mcu_rows.append(
            {
                "part_number": part,
                "slug": doc["identity"]["slug"],
                "family": doc["identity"]["family"] or "",
                "package": doc["identity"]["package"] or "",
                "core": doc["identity"]["core"] or "",
                "pins": len(doc["pins"]),
                "flash_bytes": doc["memory"]["flash_bytes"] or "",
                "ram_bytes": doc["memory"]["ram_bytes"] or "",
                "aliases": ";".join(doc["identity"]["part_aliases"]),
                "canonical_json": str(path.relative_to(ROOT)),
                "vsm": "N/A",
                "primitive": "NULL",
                "status": "schematic_part",
            }
        )

    batch5 = PROTEUS / "batch-5"
    batch5.mkdir(parents=True, exist_ok=True)
    with (batch5 / "mcus.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=MCU_HEADER)
        writer.writeheader()
        writer.writerows(mcu_rows)

    lines = [
        "# Proteus batch 5 — MCU schematic parts",
        "",
        f"MCU documents without a board assignment: **{len(mcu_rows)}**.",
        "",
        "Each part uses the canonical pin list in `canonical_json`. Create the schematic",
        "device with the pins in package order, `PRIMITIVE=NULL`, `VSM=N/A`, and save it",
        "in this batch library. See `docs/proteus-packaging.md`.",
        "",
        "| Part | Family | Package | Pins | Flash | RAM |",
        "|---|---|---|---|---|---|",
    ]
    for row in mcu_rows[:100]:
        lines.append(
            f"| {row['part_number']} | {row['family']} | {row['package']} | {row['pins']} | "
            f"{row['flash_bytes']} | {row['ram_bytes']} |"
        )
    if len(mcu_rows) > 100:
        lines.append(f"| ... | | | | | ({len(mcu_rows) - 100} more in mcus.csv) |")
    (batch5 / "MANIFEST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    summary["batch-5"] = {"mcu_parts": len(mcu_rows)}
    write_json(PROTEUS / "manifest_index.json", summary)

    ready = sum(counts.get("ready_for_gui", 0) for counts in summary.values() if isinstance(counts, dict))
    print(
        f"generate_proteus_manifest: batches 1-4 manifests, "
        f"{ready} ready_for_gui, batch 5 {len(mcu_rows)} MCU parts -> {PROTEUS}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

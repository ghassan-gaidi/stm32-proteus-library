#!/usr/bin/env python3
"""Write gen/summary.md and gen/missing_dims.csv."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, CANONICAL, GEN, NORMALIZED, load_json  # noqa: E402


def main():
    GEN.mkdir(parents=True, exist_ok=True)
    index = load_json(CANONICAL / "index.json")
    embassy = load_json(NORMALIZED / "mcu_union.json")

    rows = []
    total = 0
    with_dims = 0
    with_headers = 0
    batches = {}
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        total += 1
        batch = doc["identity"]["batch"]
        batches[batch] = batches.get(batch, 0) + 1
        physical = doc["physical"]
        has_dims = bool(physical["outline_mm"])
        with_dims += has_dims
        with_headers += bool(doc["headers"])
        rows.append(
            {
                "board": doc["identity"]["name"],
                "slug": doc["identity"]["slug"],
                "batch": batch,
                "kind": doc["identity"]["kind"],
                "vendor": doc["identity"]["vendor"],
                "mcu": doc["mcu"]["part_number"] or "",
                "outline_mm": (
                    f"{physical['outline_mm']['width']}x{physical['outline_mm']['height']}"
                    if has_dims
                    else ""
                ),
                "physical_source": physical["source"] or "",
                "headers": len(doc["headers"]),
                "status": "" if has_dims else "dims_unknown",
            }
        )

    with (GEN / "missing_dims.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["board", "slug", "batch", "kind", "vendor", "mcu", "outline_mm", "physical_source", "headers", "status"],
        )
        writer.writeheader()
        writer.writerows(rows)

    conflicts = []
    conflict_path = CANONICAL / "conflicts.csv"
    if conflict_path.exists():
        with conflict_path.open(newline="", encoding="utf-8") as fh:
            conflicts = list(csv.DictReader(fh))

    lines = [
        "# STM32 Proteus library — build summary",
        "",
        f"- Boards: **{total}**",
        f"- MCU documents: **{index['mcu_documents']}**",
        f"- MCU union (ST aliases + embassy chips): **{embassy['union']}**",
        f"- Logged conflicts: **{len(conflicts)}**",
        f"- Boards with physical outline: **{with_dims}/{total}**",
        f"- Boards with header pin maps: **{with_headers}/{total}**",
        "",
        "## Boards by batch",
        "",
        "| Batch | Boards |",
        "|---|---|",
    ]
    for batch in sorted(batches):
        lines.append(f"| {batch} | {batches[batch]} |")
    lines += [
        "",
        "## Boards by kind",
        "",
        "| Kind | Boards |",
        "|---|---|",
    ]
    for kind, count in sorted(index["boards_by_kind"].items()):
        lines.append(f"| {kind} | {count} |")
    lines += [
        "",
        "## Known gaps",
        "",
        "- ST `.ioc` files describe used pins and labels, not physical header geometry;",
        "  ST boards therefore have `headers: []` and `physical: null` rather than guessed data.",
        "- Physical outline/pads exist only where a KiCad footprint matched (Batch 1 cards).",
        "- F1 parts have no AF indices in the sources (AFIO remap instead), so their AF lists are empty.",
        "- The Proteus `.LIB`/`.IDX` packaging itself is GUI-only and is not automated (EULA §6).",
        "",
        "## Conflicts",
        "",
    ]
    if conflicts:
        lines.append("| Field | Source A | Value A | Source B | Value B | Winner |")
        lines.append("|---|---|---|---|---|---|")
        for row in conflicts[:20]:
            lines.append(
                f"| {row['field']} | {row['source_a']} | {row['value_a']} | {row['source_b']} | {row['value_b']} | {row['winner']} |"
            )
        if len(conflicts) > 20:
            lines.append(f"| ... | | | | | ({len(conflicts) - 20} more in conflicts.csv) |")
    else:
        lines.append("_No conflicts recorded._")

    (GEN / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"report: {total} boards, {with_dims} with dims, {len(conflicts)} conflicts -> {GEN / 'summary.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

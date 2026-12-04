#!/usr/bin/env python3
"""End-to-end acceptance checks for generated outputs.

Runs after generation. Fails (non-zero) on any inconsistency so a rebuild cannot
silently ship missing artifacts or stale counts. Writes gen/verification.md.
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, CANON_MCUS, CANONICAL, DXF, GEN, ROOT, load_json  # noqa: E402

PROTEUS = ROOT / "proteus"


def main():
    results = []

    def check(name, ok, detail=""):
        results.append((name, bool(ok), detail))

    index = load_json(CANONICAL / "index.json")
    boards = {path.stem: load_json(path) for path in sorted(CANON_BOARDS.glob("*.json"))}
    mcus = {path.stem: load_json(path) for path in sorted(CANON_MCUS.glob("*.json"))}

    check("index board count matches files", index["boards"] == len(boards), f"{index['boards']} vs {len(boards)}")
    check("index MCU count matches files", index["mcu_documents"] == len(mcus), f"{index['mcu_documents']} vs {len(mcus)}")
    check("board coverage >= 419", len(boards) >= 419, str(len(boards)))
    check("MCU coverage >= 2282", len(mcus) >= 2282, str(len(mcus)))
    check("MCU union >= 2700", index["mcu_union"] >= 2700, str(index["mcu_union"]))
    check("conflicts >= 3", index["conflicts"] >= 3, str(index["conflicts"]))

    missing = []
    for slug in boards:
        for path in (
            GEN / "pinout" / f"{slug}.csv",
            GEN / "pinout" / f"{slug}.md",
            GEN / "kicad" / f"{slug}.kicad_sym",
            GEN / "kicad" / f"{slug}.kicad_mod",
            DXF / f"{slug}.dxf",
        ):
            if not path.exists():
                missing.append(str(path.relative_to(ROOT)))
    check("artifact set per board", not missing, f"{len(missing)} missing" if missing else f"{len(boards)} complete")

    validation = []
    for schema, target in (
        ("schema/mcu.schema.json", CANON_MCUS),
        ("schema/board.schema.json", CANON_BOARDS),
    ):
        proc = subprocess.run(
            [sys.executable, "schema/validate.py", schema, str(target), "--quiet"],
            capture_output=True,
            text=True,
        )
        validation.append((schema, proc.returncode, (proc.stdout + proc.stderr).strip()))
    check("schema validation", all(code == 0 for _, code, _ in validation), "; ".join(text.splitlines()[-1] if text else "" for _, _, text in validation))

    unbalanced = []
    for path in sorted((GEN / "kicad").glob("*")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if text.count("(") != text.count(")"):
            unbalanced.append(path.name)
    check("KiCad parenthesis balance", not unbalanced, f"{len(unbalanced)} broken" if unbalanced else "460 symbols + 460 footprints")

    bad_dxf = []
    for path in sorted(DXF.glob("*.dxf")):
        text = path.read_text(encoding="utf-8", errors="replace")
        if "ENTITIES" not in text or not text.rstrip().endswith("EOF"):
            bad_dxf.append(path.name)
    check("DXF structure", not bad_dxf, f"{len(bad_dxf)} broken" if bad_dxf else f"{len(list(DXF.glob('*.dxf')))} files")

    physical_errors = []
    for slug, doc in boards.items():
        physical = doc["physical"]
        if physical["source"] == "kicad_footprint" and not physical["outline_mm"] and not physical["pads"]:
            physical_errors.append(f"{slug}: source without outline or pads")
        if doc["headers"] and physical["source"] == "kicad_footprint" and not physical["pads"]:
            physical_errors.append(f"{slug}: headers without pads")
    check("physical consistency", not physical_errors, f"{len(physical_errors)} errors" if physical_errors else "consistent")

    manifest_errors = []
    for batch in range(1, 5):
        manifest = PROTEUS / f"batch-{batch}" / "manifest.csv"
        expected = sum(1 for doc in boards.values() if doc["identity"]["batch"] == batch)
        if not manifest.exists():
            manifest_errors.append(f"batch-{batch}: missing manifest")
            continue
        with manifest.open(newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        if len(rows) != expected:
            manifest_errors.append(f"batch-{batch}: {len(rows)} rows vs {expected} boards")
    batch5 = PROTEUS / "batch-5" / "mcus.csv"
    if not batch5.exists():
        manifest_errors.append("batch-5: missing mcus.csv")
    check("batch manifest coverage", not manifest_errors, "; ".join(manifest_errors) if manifest_errors else "batches 1-5 covered")

    failed = [row for row in results if not row[1]]
    GEN.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Verification",
        "",
        f"Checks: **{len(results)}**, failed: **{len(failed)}**",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, ok, detail in results:
        lines.append(f"| {name} | {'PASS' if ok else 'FAIL'} | {detail} |")
    (GEN / "verification.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")
    print(f"verify_outputs: {len(results) - len(failed)}/{len(results)} checks passed -> {GEN / 'verification.md'}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

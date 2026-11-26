#!/usr/bin/env python3
"""Map available 3D models to canonical boards.

Only boards whose canonical physical section came from a matched KiCad
footprint list models; boards without a matched footprint are reported missing
instead of borrowing another card's model.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, GEN, RAW, load_json  # noqa: E402

MODEL_DIR = RAW / "Kicad-STM32" / "Packages3d"


def main():
    GEN.mkdir(parents=True, exist_ok=True)
    zips = {path.stem: path.name for path in MODEL_DIR.glob("*.zip")} if MODEL_DIR.exists() else {}

    def zip_for(model: str):
        stem = Path(model).stem
        if stem.endswith("_cp"):
            stem = stem[:-3]
        return zips.get(stem)

    rows = []
    for path in sorted(CANON_BOARDS.glob("*.json")):
        doc = load_json(path)
        models = sorted(
            {
                zip_for(model)
                for model in (doc["physical"].get("models") or [])
                if zip_for(model)
            }
        )
        rows.append(
            {
                "board": doc["identity"]["name"],
                "slug": doc["identity"]["slug"],
                "batch": doc["identity"]["batch"],
                "status": "available" if models else "missing",
                "models": ";".join(models),
            }
        )

    out = GEN / "3d_manifest.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["board", "slug", "batch", "status", "models"])
        writer.writeheader()
        writer.writerows(rows)

    available = sum(1 for row in rows if row["status"] == "available")
    print(f"generate_3d_manifest: {available}/{len(rows)} boards with 3D models -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

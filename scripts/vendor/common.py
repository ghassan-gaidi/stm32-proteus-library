"""Shared helpers for vendor extraction scripts (manual stage, not part of make rebuild).

These scripts read a pinned vendor checkout and write data/curated/<slug>.json.
The committed curated files are the rebuild input; scripts/merge.py never needs
the vendor checkouts or poppler.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CURATED = ROOT / "data" / "curated"


def head_commit(repo: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()


def write_curated(slug: str, doc: dict) -> None:
    CURATED.mkdir(parents=True, exist_ok=True)
    doc = {"slug": slug, **doc}
    (CURATED / f"{slug}.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote data/curated/{slug}.json")

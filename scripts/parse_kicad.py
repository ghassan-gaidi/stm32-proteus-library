#!/usr/bin/env python3
"""Parse KiCad geometry for third-party cards.

Two physical sources are used:

- piit79 Kicad-STM32: BluePill/BlackPill footprints, legacy symbols, 3D refs.
- KiCad official libraries: Module footprints + MCU_Module symbols, restricted
  to modules whose name tokens all appear in a canonical board name (Maple
  Mini). This avoids assigning generic module geometry to the wrong card.

Anything unmatched stays null and is reported as missing.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import CANON_BOARDS, NORMALIZED, RAW, load_json, provenance, write_json  # noqa: E402

PII = "Kicad-STM32"
KICAD_FP = "kicad-footprints"
KICAD_SYM = "kicad-symbols"

PIN_RE = re.compile(r"^X\s+(\S+)\s+(\S+)\s")
TOKEN_RE = re.compile(r'\(|\)|"((?:[^"\\]|\\.)*)"|([^\s()]+)')


def parse_sexpr(text: str):
    """Minimal S-expression reader; returns a list of top-level forms."""
    stack = [[]]
    for match in TOKEN_RE.finditer(text):
        raw = match.group(0)
        if raw == "(":
            stack.append([])
        elif raw == ")":
            if len(stack) > 1:
                node = stack.pop()
                stack[-1].append(node)
        else:
            token = match.group(1) if match.group(1) is not None else match.group(2)
            if token is not None:
                stack[-1].append(token)
    return stack[0]


def walk(node, name: str):
    if isinstance(node, list):
        if node and node[0] == name:
            yield node
        for child in node:
            yield from walk(child, name)


def child(node, name: str):
    for item in node:
        if isinstance(item, list) and item and item[0] == name:
            return item
    return None


def numeric(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def card_tokens(stem: str):
    cleaned = re.sub(r"^(YAAJ_|Module_)", "", stem)
    return [token for token in re.split(r"[_\s]+", cleaned) if token]


def card_key(stem: str) -> str:
    return " ".join(card_tokens(stem))


def parse_footprint(path: Path) -> dict:
    tree = parse_sexpr(path.read_text(encoding="utf-8", errors="replace"))
    pads = []
    for node in walk(tree, "pad"):
        if len(node) < 4:
            continue
        number = node[1]
        at = child(node, "at")
        if not at or len(at) < 3:
            continue
        x, y = numeric(at[1]), numeric(at[2])
        if x is None or y is None:
            continue
        drill_node = child(node, "drill")
        drill = numeric(drill_node[1]) if drill_node and len(drill_node) > 1 else None
        pads.append(
            {
                "number": int(number) if str(number).isdigit() else number,
                "kind": node[2],
                "x": x,
                "y": y,
                "drill_mm": drill,
            }
        )

    coords = []
    for node in walk(tree, "fp_line"):
        layer = child(node, "layer")
        start = child(node, "start")
        end = child(node, "end")
        if not layer or not start or not end or len(start) < 3 or len(end) < 3:
            continue
        if layer[1] not in {"F.CrtYd", "Edge.Cuts"}:
            continue
        x1, y1 = numeric(start[1]), numeric(start[2])
        x2, y2 = numeric(end[1]), numeric(end[2])
        if None not in (x1, y1, x2, y2):
            coords.extend([(x1, y1), (x2, y2)])

    outline = None
    if coords:
        xs = [point[0] for point in coords]
        ys = [point[1] for point in coords]
        outline = {"width": round(max(xs) - min(xs), 3), "height": round(max(ys) - min(ys), 3)}

    deltas = {}
    for axis in ("x", "y"):
        values = sorted({pad[axis] for pad in pads})
        for left, right in zip(values, values[1:]):
            delta = round(right - left, 3)
            if 1.0 <= delta <= 5.0:
                deltas[delta] = deltas.get(delta, 0) + 1

    pads.sort(key=lambda pad: (pad["x"], pad["y"]))
    pitch = max(deltas, key=deltas.get) if deltas else None
    return {
        "file": path.name,
        "outline_mm": outline,
        "pads": pads,
        "pitch_mm": pitch,
        "models": sorted({Path(model).name for model in re.findall(r"\(model\s+\"?([^\"\s)]+)", path.read_text(encoding="utf-8", errors="replace"))}),
    }


def parse_symbol(path: Path) -> dict:
    pins = {}
    if path.suffix == ".lib":
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            match = PIN_RE.match(raw)
            if match:
                pins[match.group(2)] = match.group(1)
        return {"file": path.name, "pins": pins}

    tree = parse_sexpr(path.read_text(encoding="utf-8", errors="replace"))
    for node in walk(tree, "pin"):
        name = child(node, "name")
        number = child(node, "number")
        if name and number and len(name) > 1 and len(number) > 1:
            pins[str(number[1])] = str(name[1])
    return {"file": path.name, "pins": pins}


def board_names():
    """Board names from ST docs and the PlatformIO index.

    parse_kicad runs before merge, so third-party names come from the
    normalized PlatformIO output rather than from canonical boards.
    """
    names = [path.stem.replace("-", " ") for path in CANON_BOARDS.glob("*.json")]
    platformio = NORMALIZED / "platformio.json"
    if platformio.exists():
        for board in load_json(platformio).get("boards", {}).values():
            if board.get("name"):
                names.append(board["name"].lower())
    return names


# Official modules verified to share the card's header layout and pin names.
# A generic form-factor footprint (e.g. Adafruit Feather) is not enough: its
# pin functions differ from the specific board.
MODULE_WHITELIST = {"Maple Mini"}


def module_matches(stem: str, names) -> bool:
    if card_key(stem) not in MODULE_WHITELIST:
        return False
    tokens = [token.lower() for token in card_tokens(stem)]
    return any(all(token in name for token in tokens) for name in names)


def add_footprint(store, key, doc, kind, source, commit, license):
    entry = store.setdefault(
        key,
        {
            "kind": kind,
            "source": source,
            "commit": commit,
            "license": license,
            "variants": [],
            "outline_mm": None,
            "pads": [],
            "pitch_mm": None,
            "models": [],
        },
    )
    entry["variants"].append(doc["file"])
    if doc["pads"] and not entry["pads"]:
        entry.update(
            {
                "outline_mm": doc["outline_mm"],
                "pads": doc["pads"],
                "pitch_mm": doc["pitch_mm"],
                "models": doc["models"],
            }
        )


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else RAW / PII
    target = Path(argv[2]) if len(argv) > 2 else NORMALIZED

    piit_commit = provenance(PII)["commit"]
    fp_commit = provenance(KICAD_FP)["commit"]
    sym_commit = provenance(KICAD_SYM)["commit"]

    footprints = {}
    for path in sorted((root / "Footprints").glob("*.kicad_mod")):
        add_footprint(
            footprints,
            card_key(re.sub(r"_\d+$", "", path.stem)),
            parse_footprint(path),
            "pill",
            PII,
            piit_commit,
            None,
        )

    symbols = {}
    for path in sorted((root / "Symbols").glob("*.lib")):
        doc = parse_symbol(path)
        if doc["pins"]:
            symbols.setdefault(card_key(re.sub(r"_\d+$", "", path.stem)), doc)

    # Official KiCad modules, limited to names matching a canonical board.
    names = board_names()
    module_dir = RAW / KICAD_FP / "Module.pretty"
    module_count = 0
    if module_dir.exists():
        for path in sorted(module_dir.glob("*.kicad_mod")):
            if not module_matches(path.stem, names):
                continue
            key = card_key(path.stem)
            add_footprint(
                footprints,
                key,
                parse_footprint(path),
                "module",
                KICAD_FP,
                fp_commit,
                "CC-BY-SA-4.0",
            )
            module_count += 1

    sym_dir = RAW / KICAD_SYM / "MCU_Module.kicad_symdir"
    if sym_dir.exists():
        for path in sorted(sym_dir.glob("*.kicad_sym")):
            key = card_key(path.stem)
            if key not in footprints or key in symbols:
                continue
            doc = parse_symbol(path)
            if doc["pins"]:
                doc["source"] = KICAD_SYM
                doc["commit"] = sym_commit
                doc["license"] = "CC-BY-SA-4.0"
                symbols[key] = doc

    write_json(
        target / "kicad.json",
        {
            "sources": {
                PII: {"commit": piit_commit, "license": None},
                KICAD_FP: {"commit": fp_commit, "license": "CC-BY-SA-4.0"},
                KICAD_SYM: {"commit": sym_commit, "license": "CC-BY-SA-4.0"},
            },
            "footprints": footprints,
            "symbols": symbols,
        },
    )
    print(
        f"parse_kicad: {len(footprints)} cards with footprints "
        f"({module_count} official module), {len(symbols)} symbols"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

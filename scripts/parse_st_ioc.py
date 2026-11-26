#!/usr/bin/env python3
"""Parse ST board .ioc (AllConfig) files into canonical board documents.

The .ioc files are CubeMX pin-configuration snapshots, not board manuals: they
provide the MCU package, the pins the board uses, and GPIO labels (LD2, B1,
USART_TX, ...). They do not contain physical header geometry, so `headers` is
deliberately empty and `physical` is null rather than guessed. Merge enriches
known cards from KiCad and marks the physical provenance accordingly.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pylib import (  # noqa: E402
    CANON_BOARDS,
    RAW,
    parse_int,
    provenance,
    slugify,
    write_json,
)

SRC = "STM32_open_pin_data"
PROV = provenance(SRC)

KIND_TOKENS = [
    ("Nucleo_", "nucleo"),
    ("Discovery_", "discovery"),
    ("Evaluation_Board_", "evaluation"),
    ("Connectivity_Expansion_Board_", "expansion"),
    ("Connectivity_Expansion_", "expansion"),
    ("Expansion_Board_", "expansion"),
]

NUCLEO_FAMILY = {
    32: "Nucleo-32",
    64: "Nucleo-64",
    144: "Nucleo-144",
}


def read_ioc(path: Path) -> dict:
    data = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        data[key.strip()] = value.strip()
    return data


def board_identity(stem: str):
    name = re.sub(r"^[A-Z]{1,2}[0-9]+_", "", stem)
    kind = "st_board"
    for token, token_kind in KIND_TOKENS:
        if name.startswith(token):
            name = name[len(token):]
            kind = token_kind
            break
    name = re.sub(r"_Board_AllConfig$", "", name)
    name = re.split(r"_STM32", name)[0]
    return name, kind


def classify(pin: str, label: str | None) -> str:
    lowered = (label or "").lower()
    if "led" in lowered:
        return "led"
    if "button" in lowered:
        return "button"
    if any(token in lowered for token in ("usart", "uart")):
        return "uart"
    if lowered in {"tms", "tck", "swo"} or "swd" in lowered:
        return "debug"
    if re.match(r"^P[A-Z]\d+$", pin.split("-")[0]):
        return "gpio"
    return "virtual"


def led_color(label: str | None):
    if not label:
        return None
    match = re.search(r"\[([^\]]+)\]", label)
    if not match:
        return None
    for color in ("green", "blue", "red", "orange", "yellow", "white"):
        if color in match.group(1).lower():
            return color
    return None


def parse_file(path: Path) -> dict:
    data = read_ioc(path)
    name, kind = board_identity(path.stem)
    package = data.get("Mcu.Package")
    family = data.get("Mcu.Family")

    pin_count = None
    if package:
        match = re.search(r"(\d+)$", package)
        pin_count = int(match.group(1)) if match else None

    board_family = None
    if kind == "nucleo":
        board_family = NUCLEO_FAMILY.get(pin_count, "Nucleo")
    elif kind == "discovery":
        board_family = "Discovery"
    elif kind == "evaluation":
        board_family = "Evaluation"
    elif kind == "expansion":
        board_family = "Expansion"

    labels = {}
    for key, value in data.items():
        if key.endswith(".GPIO_Label"):
            labels[key[: -len(".GPIO_Label")]] = value

    pin_items = []
    for key, value in data.items():
        if re.match(r"^Mcu\.Pin\d+$", key):
            pin_items.append((parse_int(key.rsplit(".", 1)[1], 0), value))
    pin_items.sort()

    used_pins = []
    leds = []
    buttons = []
    seen = set()
    for _, pin in pin_items:
        if pin in seen:
            continue
        seen.add(pin)
        label = labels.get(pin)
        pin_kind = classify(pin, label)
        used_pins.append({"pin": pin, "label": label, "kind": pin_kind})
        if pin_kind == "led":
            led_name = label.split("[")[0].strip() if label else pin
            leds.append({"name": led_name, "pin": pin, "color": led_color(label)})
        elif pin_kind == "button":
            button_name = label.split("[")[0].strip() if label else pin
            buttons.append({"name": button_name, "pin": pin, "function": None})

    debugger = "stlink" if kind in {"nucleo", "discovery"} else None
    batch = {"nucleo": 2, "discovery": 3, "evaluation": 3, "expansion": 4}.get(kind, 2)

    return {
        "schema_version": "1.0",
        "identity": {
            "name": name,
            "slug": slugify(name),
            "vendor": "STMicroelectronics",
            "family": board_family,
            "kind": kind,
            "batch": batch,
            "url": None,
            "source": "ioc",
            "variants": [path.stem],
        },
        "mcu": {
            "part_number": data.get("Mcu.Name"),
            "family": family,
            "package": package,
            "flash_bytes": None,
            "ram_bytes": None,
            "f_cpu_hz": None,
        },
        "headers": [],
        "used_pins": used_pins,
        "onboard": {
            "leds": leds,
            "buttons": buttons,
            "crystals": [],
            "debugger": debugger,
        },
        "physical": {
            "outline_mm": None,
            "thickness_mm": None,
            "mounting_holes": [],
            "source": None,
            "pads": None,
        },
        "provenance": {
            "identity": PROV,
            "mcu": PROV,
            "used_pins": PROV,
            "onboard": PROV,
            "physical": {"source": None, "commit": None, "license": None},
            "headers": {"source": None, "commit": None, "license": None},
        },
        "licenses": {"data": ["BSD-3-Clause"], "physical": None},
    }


def main(argv):
    source = Path(argv[1]) if len(argv) > 1 else RAW / SRC / "boards"
    target = Path(argv[2]) if len(argv) > 2 else CANON_BOARDS
    target.mkdir(parents=True, exist_ok=True)

    files = sorted(source.glob("*.ioc"))
    if not files:
        print(f"parse_st_ioc: no .ioc files under {source}", file=sys.stderr)
        return 1

    count = 0
    for path in files:
        doc = parse_file(path)
        write_json(target / f"{path.stem}.json", doc)
        count += 1

    print(f"parse_st_ioc: wrote {count} board documents to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

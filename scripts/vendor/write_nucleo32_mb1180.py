#!/usr/bin/env python3
"""STM32 Nucleo-32 boards on the MB1180 PCB: ARDUINO Nano header tables from UM1956 Rev 6.

Source: https://www.st.com/resource/en/user_manual/dm00231744-stm32-nucleo32-boards-mb1180-stmicroelectronics.pdf
(26 Mar 2025), Tables 9 to 16 (CN3 and CN4). The tables are identical across boards except D7/D8,
which sit on PF0/PF1 on the F boards and PC14/PC15 on the L boards. The mechanical drawing
(Figure 5) is an image, so there is no outline.

Pad positions come from the MIT-licensed community footprint barafael/nucleo32-kicad; pass the checkout:
  write_nucleo32_mb1180.py /path/to/nucleo32-kicad
Pads 3.n and 4.n map to CN3 pin n and CN4 pin n. Origin is CN3 pin 1, y down.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import head_commit, write_curated  # noqa: E402
from sexp import find, parse  # noqa: E402

REPO = Path(sys.argv[1])
PHYSICAL_SOURCE = {
    "name": "barafael/nucleo32-kicad (nucleo32.kicad_mod)",
    "url": "https://github.com/barafael/nucleo32-kicad",
    "commit": head_commit(REPO),
    "license": "MIT (repository LICENSE)",
    "files": ["nucleo32.kicad_mod"],
}


def footprint_physical():
    mod = parse((REPO / "nucleo32.kicad_mod").read_text(encoding="utf-8"))
    raw = []
    for pad in find(mod, "pad"):
        at = find(pad, "at")[0]
        drill = find(pad, "drill")
        raw.append((pad[1], float(at[1]), float(at[2]), float(drill[0][1])))
    x0 = min(p[1] for p in raw)
    y0 = min(p[2] for p in raw)
    pads = []
    for number, x, y, d in raw:
        conn, pin = number.split(".")
        pads.append({"number": f"CN{conn}-{pin}", "x": round(x - x0, 3), "y": round(y - y0, 3), "pitch_mm": 2.54, "drill_mm": d})
    pads.sort(key=lambda q: (int(q["number"][2]), int(q["number"].split("-")[1])))
    return {"outline_mm": None, "source": "kicad_footprint", "mounting_holes": [], "pads": pads}

SOURCE = {
    "name": "UM1956 STM32 Nucleo-32 boards (MB1180)",
    "url": "https://www.st.com/resource/en/user_manual/dm00231744-stm32-nucleo32-boards-mb1180-stmicroelectronics.pdf",
    "commit": "Rev 6 (26-Mar-2025)",
    "license": "(c) STMicroelectronics, no license stated; factual pin assignments only",
    "files": [],
}


def pin(pos, pn, mcu=None, alt=None):
    entry = {"position": pos, "pn": pn}
    if mcu:
        entry["mcu_pin"] = mcu
    if alt:
        entry["names"] = alt
    return entry


def headers(d7, d8):
    cn3 = [("D1", "PA9"), ("D0", "PA10"), ("RESET", None), ("GND", None), ("D2", "PA12"), ("D3", "PB0"), ("D4", "PB7"),
           ("D5", "PB6"), ("D6", "PB1"), ("D7", d7), ("D8", d8), ("D9", "PA8"), ("D10", "PA11"), ("D11", "PB5"), ("D12", "PB4")]
    cn4 = [("VIN", None), ("GND", None), ("RESET", None), ("+5V", None), ("A7", "PA2"), ("A6", "PA7"), ("A5", "PA6"), ("A4", "PA5"),
           ("A3", "PA4"), ("A2", "PA3"), ("A1", "PA1"), ("A0", "PA0"), ("AREF", None), ("+3V3", None), ("D13", "PB3")]
    out = []
    for name, rows in (("CN3", cn3), ("CN4", cn4)):
        pins = []
        for i, (pn, mcu) in enumerate(rows, start=1):
            alt = ["NRST"] if pn == "RESET" else ["AVDD"] if pn == "AREF" else None
            pins.append(pin(i, pn, mcu, alt))
        out.append({"name": name, "pins": pins})
    return out


BOARDS = {
    "nucleo-f031k6": ("PF0", "PF1", "Table 9"),
    "nucleo-f042k6": ("PF0", "PF1", "Table 10"),
    "nucleo-f303k8": ("PF0", "PF1", "Table 12"),
    "nucleo-l011k4": ("PC14", "PC15", "Table 13"),
    "nucleo-l031k6": ("PC14", "PC15", "Table 14"),
    "nucleo-l412kb": ("PC14", "PC15", "Table 15"),
    "nucleo-l432kc": ("PC14", "PC15", "Table 16"),
}
for slug, (d7, d8, table) in BOARDS.items():
    write_curated(slug, {
        "source": SOURCE,
        "method": "manual transcription of the UM1956 CN3 and CN4 tables",
        "headers": headers(d7, d8),
        "physical_source": PHYSICAL_SOURCE,
        "physical": footprint_physical(),
        "notes": [
            f"UM1956 Rev 6: ARDUINO Nano connectors {table}. CN3 and CN4 are 1x15 headers; position is the connector pin number.",
            "D7 and D8 are shared with the oscillator pins. A4/A5 and D4/D5 depend on solder bridges SB16 and SB18 (I2C on A4/A5 disables D4/D5).",
            "An ST community thread reports that the UM1956 D7/D8 to port-pin mapping differs from the electrical schematic. The manual's mapping is recorded here and was not checked against the schematic.",
            "Pad coordinates come from a community KiCad footprint (CN3 left, CN4 right, 15.24 mm apart, origin CN3 pin 1); left and right orientation of the two headers was not checked against the board. There is no outline: the manual's mechanical drawing (Figure 5) is an image, so the board stays missing_physical.",
        ],
    })

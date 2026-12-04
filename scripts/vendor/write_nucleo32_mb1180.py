#!/usr/bin/env python3
"""STM32 Nucleo-32 boards on the MB1180 PCB: ARDUINO Nano header tables from UM1956 Rev 6.

Source: https://www.st.com/resource/en/user_manual/dm00231744-stm32-nucleo32-boards-mb1180-stmicroelectronics.pdf
(26 Mar 2025), Tables 9 to 16 (CN3 and CN4). The tables are identical across boards except D7/D8,
which sit on PF0/PF1 on the F boards and PC14/PC15 on the L boards. The mechanical drawing
(Figure 5) is an image, so physical stays null.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import write_curated  # noqa: E402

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
        "physical": None,
        "notes": [
            f"UM1956 Rev 6: ARDUINO Nano connectors {table}. CN3 and CN4 are 1x15 headers; position is the connector pin number.",
            "D7 and D8 are shared with the oscillator pins. A4/A5 and D4/D5 depend on solder bridges SB16 and SB18 (I2C on A4/A5 disables D4/D5).",
            "An ST community thread reports that the UM1956 D7/D8 to port-pin mapping differs from the electrical schematic. The manual's mapping is recorded here and was not checked against the schematic.",
            "No pad coordinates or outline: the mechanical drawing (Figure 5) is an image in the manual.",
        ],
    })

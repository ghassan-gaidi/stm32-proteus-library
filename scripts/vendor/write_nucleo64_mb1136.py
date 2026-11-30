#!/usr/bin/env python3
"""STM32 Nucleo-64 boards on the MB1136 PCB: Arduino and morpho header tables from UM1724 Rev 17.

Source: https://www.st.com/resource/en/user_manual/DM00105823-.pdf (September 2025),
Tables 11 to 23 (ARDUINO connectors CN5, CN6, CN8, CN9) and Tables 24 to 33 (ST morpho
connectors CN7, CN10). Transcribed from the manual text: a shared base table plus the
per-board differences the manual's tables show. Geometry is not available as text
(mechanical dimensions are an image, Figure 5), so physical stays null.

Usage: write_nucleo64_mb1136.py   (no checkout needed)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import write_curated  # noqa: E402

SOURCE = {
    "name": "UM1724 STM32 Nucleo-64 boards (MB1136)",
    "url": "https://www.st.com/resource/en/user_manual/DM00105823-.pdf",
    "commit": "Rev 17 (30-Sep-2025)",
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


def arduino(d13_d11):
    d13, d12, d11 = d13_d11
    return [
        {"name": "CN6", "pins": [pin(1, None), pin(2, "IOREF"), pin(3, "RESET", alt=["NRST"]), pin(4, "+3.3V"), pin(5, "+5V"), pin(6, "GND"), pin(7, "GND"), pin(8, "VIN")]},
        {"name": "CN8", "pins": [pin(1, "A0", "PA0"), pin(2, "A1", "PA1"), pin(3, "A2", "PA4"), pin(4, "A3", "PB0"), pin(5, "A4", alt=["PC1", "PB9"]), pin(6, "A5", alt=["PC0", "PB8"])]},
        {"name": "CN5", "pins": [pin(1, "D8", "PA9"), pin(2, "D9", "PC7"), pin(3, "D10", "PB6"), pin(4, "D11", d11), pin(5, "D12", d12), pin(6, "D13", d13), pin(7, "GND"), pin(8, "AREF", alt=["AVDD"]), pin(9, "D14", "PB9"), pin(10, "D15", "PB8")]},
        {"name": "CN9", "pins": [pin(1, "D0", "PA3"), pin(2, "D1", "PA2"), pin(3, "D2", "PA10"), pin(4, "D3", "PB3"), pin(5, "D4", "PB5"), pin(6, "D5", "PB4"), pin(7, "D6", "PB10"), pin(8, "D7", "PA8")]},
    ]


# Morpho base = Table 26 (F072RB, F091RC, F303RE, F334R8). Index = position 1..38.
CN7_BASE = ["PC10", "PC11", "PC12", "PD2", "VDD", "E5V", "BOOT0", "GND", None, None, None, "IOREF", "PA13", "RESET", "PA14", "+3.3V",
            "PA15", "+5V", "GND", "GND", "PB7", "GND", "PC13", "VIN", "PC14", None, "PC15", "PA0", "PF0", "PA1", "PF1", "PA4",
            "VBAT", "PB0", "PC2", "PC1 or PB9", "PC3", "PC0 or PB8"]
CN10_BASE = ["PC9", "PC8", "PB8", "PC6", "PB9", "PC5", "AVDD", "U5V", None, None, "PA5", "PA12", "PA6", "PA11", "PA7", "PB12",
             "PB6", "PB11", "PC7", "GND", "PA9", "PB2", "PA8", "PB1", "PB10", "PB15", "PB4", "PB14", "PB5", "PB13", "PB3", "AGND",
             "PA10", "PC4", "PA2", None, "PA3", None]


def morpho(cn7=None, cn10=None):
    """cn7 and cn10 are {position: name} overrides on the base table; None means not connected."""
    out = []
    for name, base, over in (("CN7", CN7_BASE, cn7 or {}), ("CN10", CN10_BASE, cn10 or {})):
        pins = []
        for pos, pn in enumerate(base, start=1):
            pn = over.get(pos, pn)
            mcu, alt = None, None
            if pn and " or " in pn:
                alt = [p.strip() for p in pn.split(" or ")]
            elif pn and pn.startswith("P") and pn[1].isalpha() and pn[2:].isdigit():
                mcu = pn
            pins.append(pin(pos, pn, mcu, alt))
        out.append({"name": name, "pins": pins})
    return out


# Per-table morpho differences relative to the base (positions are connector pin numbers).
T24 = {"cn7": {9: "PF6", 11: "PF7"}, "cn10": {36: "PF5", 38: "PF4"}}  # F030R8
T25 = {"cn7": {29: "PF0", 31: "PF1", 33: "VDD"}}  # F070RB
T26 = {}  # F072RB, F091RC, F303RE, F334R8
T27 = {"cn7": {29: "PD0", 31: "PD1"}}  # F103RB
T28 = {"cn10": {11: "PB13", 13: "PB14", 15: "PB15", 25: "PB10", 26: "PA7", 27: "PB4", 28: "PA6", 29: "PB5", 30: "PA5"}}  # F302R8
T29 = {"cn7": {29: "PH0", 31: "PH1"}, "cn10": {18: None}}  # F401RE, F411RE, F446RE
T30 = {"cn7": {29: "PH0", 31: "PH1", 33: "VLCD"}}  # L010RB, L053R8, L073RZ, L152RE
T31 = {"cn7": {7: "PH3 or BOOT0", 29: "PH0", 31: "PH1"}}  # L452RE
T32 = {"cn7": {29: "PH0", 31: "PH1"}}  # L476RG
T33 = {"cn7": {4: "PB11", 29: "PH0", 31: "PH1"}, "cn10": {18: None}}  # F410RB
# T25 also differs from base at CN10 36/38 (not connected) and CN7 9/11 (not connected): both already None in the base.

STD = ("PA5", "PA6", "PA7")
BOARDS = {
    # slug: (arduino SPI pins D13/D12/D11, morpho deltas, arduino table, morpho table)
    "nucleo-f030r8": (STD, T24, "Table 11", "Table 24"),
    "nucleo-f070rb": (STD, T25, "Table 11", "Table 25"),
    "nucleo-f072rb": (STD, T26, "Table 11", "Table 26"),
    "nucleo-f091rc": (STD, T26, "Table 11", "Table 26"),
    "nucleo-f103rb": (STD, T27, "Table 12", "Table 27"),
    "nucleo-f302r8": (("PB13", "PB14", "PB15"), T28, "Table 13", "Table 28"),
    "nucleo-f303re": (STD, T26, "Table 14", "Table 26"),
    "nucleo-f334r8": (STD, T26, "Table 15", "Table 26"),
    "nucleo-f401re": (STD, T29, "Table 16", "Table 29"),
    "nucleo-f411re": (STD, T29, "Table 16", "Table 29"),
    "nucleo-f446re": (STD, T29, "Table 19", "Table 29"),
    "nucleo-f410rb": (STD, T33, "Table 20", "Table 33"),
    "nucleo-l010rb": (STD, T30, "Table 18", "Table 30"),
    "nucleo-l073rz": (STD, T30, "Table 18", "Table 30"),
    "nucleo-l053r8": (STD, T30, "Table 17", "Table 30"),
    "nucleo-l152re": (STD, T30, "Table 21", "Table 30"),
    "nucleo-l452re": (STD, T31, "Table 22", "Table 31"),
    "nucleo-l476rg": (STD, T32, "Table 23", "Table 32"),
}

for slug, (spi, delta, ard_table, mor_table) in BOARDS.items():
    notes = [
        f"UM1724 Rev 17: ARDUINO connectors {ard_table}, ST morpho connector {mor_table}.",
        "CN7 and CN10 are 2x19 headers; position is the connector pin number (odd pins one row, even pins the other). A4/A5 and CN7 pins 36/38 are solder-bridge alternatives, recorded as names.",
        "Pin names 'None' are pins the manual lists as not connected ('-' or NC).",
        "No pad coordinates or outline: the mechanical drawing (Figure 5) is an image in the manual.",
    ]
    if slug == "nucleo-f091rc":
        notes.append("CN7 pin 7 (BOOT0) can be configured by engineering byte as PF11 on NUCLEO-F091RC.")
    if slug == "nucleo-f303re":
        notes.append("Table 14 loses CN9 pin 1 (D0, PA3) at a page break in the extracted text; recorded from the identical row in every other table of the same manual.")
    write_curated(slug, {
        "source": SOURCE,
        "method": "manual transcription of UM1724 connector tables (shared base plus per-board differences)",
        "headers": arduino(spi) + morpho(delta.get("cn7"), delta.get("cn10")),
        "physical": None,
        "notes": notes,
    })

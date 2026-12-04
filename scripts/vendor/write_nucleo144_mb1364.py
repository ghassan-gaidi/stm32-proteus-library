#!/usr/bin/env python3
"""STM32H7 Nucleo-144 boards on the MB1364 PCB: ST Zio and morpho header tables from UM2407 Rev 6.

Source: https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1363-stmicroelectronics.pdf
(15-Apr-2026), Tables 18 to 21 (CN7 to CN10) and Table 22 (CN11, CN12). The manual covers
NUCLEO-H723ZG, NUCLEO-H743ZI2 and NUCLEO-H753ZI, which share one pin table. The mechanical drawing is an
image, and the MB1137 geometry is not reused because the outline was not confirmed for this PCB, so physical
stays null.

Usage: write_nucleo144_mb1364.py   (no checkout needed)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import write_curated  # noqa: E402

SOURCE = {
    "name": "UM2407 STM32H7 Nucleo-144 boards (MB1364)",
    "url": "https://www.st.com/resource/en/user_manual/um2407-stm32h7-nucleo144-boards-mb1363-stmicroelectronics.pdf",
    "commit": "Rev 6 (15-Apr-2026)",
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


def mk(pos, label):
    """'D16:PC6' signal:mcu, 'D11:PA7|PB5' alternatives, 'D72:NC' unconnected, plain name otherwise."""
    if ":" not in label:
        if label == "RESET":
            return pin(pos, "RESET", alt=["NRST"])
        return pin(pos, None if label == "NC" else label)
    sig, mcu = label.split(":")
    if mcu == "NC":
        return pin(pos, sig, alt=["NC"])
    if "|" in mcu:
        return pin(pos, sig, alt=mcu.split("|"))
    return pin(pos, sig, mcu)


def interleave(odd, even):
    out = [mk(2 * i + 1, label) for i, label in enumerate(odd)] + [mk(2 * i + 2, label) for i, label in enumerate(even)]
    return sorted(out, key=lambda p: p["position"])


ZIO = {
    "CN7": (
        ["D16:PC6", "D17:PB15", "D18:PB13", "D19:PB12", "D20:PA15", "D21:PC7", "D22:PB5", "D23:PB3", "D24:PA4", "D25:PB4"],
        ["D15:PB8", "D14:PB9", "VREFP", "GND", "D13:PA5", "D12:PA6", "D11:PA7|PB5", "D10:PD14", "D9:PD15", "D8:PF3"],
    ),
    "CN8": (
        ["NC", "IOREF", "RESET", "+3.3V", "+5V", "GND", "GND", "VIN"],
        ["D43:PC8", "D44:PC9", "D45:PC10", "D46:PC11", "D47:PC12", "D48:PD2", "D49:PG2", "D50:PG3"],
    ),
    "CN9": (
        ["A0:PA3", "A1:PC0", "A2:PC3", "A3:PB1", "A4:PC2|PB9", "A5:PF10|PB8", "D72:PB2", "D71:PE9", "D70:PF2", "D69:PF1", "D68:PF0", "GND", "D67:PD0", "D66:PD1", "D65:PG0"],
        ["D51:PD7", "D52:PD6", "D53:PD5", "D54:PD4", "D55:PD3", "GND", "D56:PE2", "D57:PE4", "D58:PE5", "D59:PE6", "D60:PE3", "D61:PF8", "D62:PF7", "D63:PF9", "D64:PG1"],
    ),
    "CN10": (
        ["AVDD", "AGND", "GND", "A6:PF4", "A7:PF5", "A8:PF6", "D26:PG6", "D27:PB2", "GND", "D28:PD13", "D29:PD12", "D30:PD11", "D31:PE2", "GND", "D32:PA0", "D33:PB0", "D34:PE0"],
        ["D7:PG12", "D6:PE9", "D5:PE11", "D4:PE14", "D3:PE13", "D2:PG14", "D1:PB6", "D0:PB7", "D42:PE8", "D41:PE7", "GND", "D40:PE10", "D39:PE12", "D38:PE6", "D37:PE15", "D36:PB10", "D35:PB11"],
    ),
}
# Table 22: (odd pin name, even pin name) per row; None means NC.
CN11 = [("PC10", "PC11"), ("PC12", "PD2"), ("3V3_VDD", "5V_EXT"), ("BOOT0", "GND"), ("PF6", None), ("PF7", "IOREF"), ("PA13", "RESET"),
        ("PA14", "+3.3V"), ("PA15", "+5V"), ("GND", "GND"), ("PB7", "GND"), ("PC13", "VIN"), ("PC14", None), ("PC15", "PA0"),
        ("PH0", "PA1"), ("PH1", "PA4"), ("VBAT", "PB0"), ("PC2", "PC1"), ("PC3", "PC0"), ("PD4", "PD3"), ("PD5", "PG2"),
        ("PD6", "PG3"), ("PD7", "PE2"), ("PE3", "PE4"), ("GND", "PE5"), ("PF1", "PF2"), ("PF0", "PF8"), ("PD1", "PF9"),
        ("PD0", "PG1"), ("PG0", "GND"), ("PE1", "PE6"), ("PG9", "PG15"), ("PG12", "PG10"), (None, "PG13"), ("PD9", "PG11")]
CN12 = [("PC9", "PC8"), ("PB8", "PC6"), ("PB9", "PC5"), ("VREFP", "5V_USB_STLK"), ("GND", "PD8"), ("PA5", "PA12"), ("PA6", "PA11"),
        ("PA7", "PB12"), ("PB6", "PB11"), ("PC7", "GND"), ("PA9", "PB2"), ("PA8", "PB1"), ("PB10", "PB15"), ("PB4", "PB14"),
        ("PB5", "PB13"), ("PB3", "AGND"), ("PA10", "PC4"), ("PA2", "PF5"), ("PA3", "PF4"), ("GND", "PE8"), ("PD13", "PF10"),
        ("PD12", "PE7"), ("PD11", "PD14"), ("PE10", "PD15"), ("PE12", "PF14"), ("PE14", "PE9"), ("PE15", "GND"), ("PE13", "PE11"),
        ("PF13", "PF3"), ("PF12", "PF15"), ("PG14", "PF11"), ("GND", "PE0"), ("PD10", "PG8"), ("PG7", "PG5"), ("PG4", "PG6")]
assert len(CN11) == 35 and len(CN12) == 35


def morpho_pin(pos, pn):
    if pn and pn.startswith("P") and pn[1].isalpha() and pn[2:].isdigit():
        return pin(pos, pn, pn)
    return pin(pos, pn)


def headers():
    out = [{"name": name, "pins": interleave(*ZIO[name])} for name in ("CN7", "CN8", "CN9", "CN10")]
    for name, rows in (("CN11", CN11), ("CN12", CN12)):
        pins = []
        for i, (odd, even) in enumerate(rows):
            pins += [morpho_pin(2 * i + 1, odd), morpho_pin(2 * i + 2, even)]
        out.append({"name": name, "pins": pins})
    return out


for slug in ("nucleo-h723zg", "nucleo-h753zi"):
    write_curated(slug, {
        "source": SOURCE,
        "method": "manual transcription of the UM2407 connector tables",
        "headers": headers(),
        "physical": None,
        "notes": [
            "UM2407 Rev 6: ST Zio connectors Tables 18 to 21, ST morpho connectors Table 22 (shared by NUCLEO-H723ZG, H743ZI2 and H753ZI).",
            "D11 (CN7 pin 14) is recorded as PA7 or PB5 because the manual's Table 18 lists PB5 while its footnote and solder bridges SB33/SB35 describe PA7 as the default; this contradiction in the manual was not resolved.",
            "A4 and A5 (CN9 pins 9 and 11) are PC2 or PB9 and PF10 or PB8 depending on solder bridges.",
            "CN11 and CN12 are 2x35 headers; position is the connector pin number. Unconnected pins have a null pin name.",
            "No pad coordinates or outline: the manual's mechanical drawing is an image, and the geometry used for the MB1137 boards was not confirmed for the MB1364 PCB so it is not reused.",
        ],
    })

#!/usr/bin/env python3
"""STM32 Nucleo-144 boards on the MB1137 PCB: ST Zio and morpho header tables from UM1974 Rev 11.

Geometry comes from a community KiCad footprint (KiCad footprints merge request 2045, author fork
TehDmitry/kicad-footprints), pass its path as the first argument:
  write_nucleo144_mb1137.py /path/to/ST_Morpho_and_Zio_Connectors_144_STLink.kicad_mod
Pad names CN7_1 to CN12_72 match the UM1974 connector pin numbers; CN11 and CN12 carry 72 pads in the
footprint while UM1974 documents 70, so pads 71 and 72 are left out. The Fab layer bounding box is used as the
board outline.

Pin tables: https://www.st.com/resource/en/user_manual/um1974-stm32-nucleo144-boards-mb1137-stmicroelectronics.pdf
(7 Aug 2025), Tables 13 to 20 (ST Zio connectors CN7, CN8, CN9, CN10) and Tables 21 and 22
(ST morpho connectors CN11, CN12). Transcribed from the manual text as one shared base plus
the per-board differences the tables show. The mechanical drawing is an image, so physical
stays null.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import write_curated  # noqa: E402
from sexp import find, parse  # noqa: E402

SOURCE = {
    "name": "UM1974 STM32 Nucleo-144 boards (MB1137)",
    "url": "https://www.st.com/resource/en/user_manual/um1974-stm32-nucleo144-boards-mb1137-stmicroelectronics.pdf",
    "commit": "Rev 11 (07-Aug-2025)",
    "license": "(c) STMicroelectronics, no license stated; factual pin assignments only",
    "files": [],
}


FOOTPRINT = Path(sys.argv[1])
PHYSICAL_SOURCE = {
    "name": "KiCad footprint ST_Morpho_and_Zio_Connectors_144_STLink (TehDmitry/kicad-footprints, KiCad MR 2045)",
    "url": "https://github.com/TehDmitry/kicad-footprints/blob/master/Module.pretty/ST_Morpho_and_Zio_Connectors_144_STLink.kicad_mod",
    "commit": subprocess.run(["git", "ls-remote", "https://github.com/TehDmitry/kicad-footprints", "master"], capture_output=True, text=True).stdout.split()[0:1] or ["unknown"],
    "license": "CC-BY-SA-4.0 with the KiCad libraries exception (fork LICENSE.md)",
    "files": ["Module.pretty/ST_Morpho_and_Zio_Connectors_144_STLink.kicad_mod"],
}
PHYSICAL_SOURCE["commit"] = PHYSICAL_SOURCE["commit"][0]


def footprint_physical():
    mod = parse(FOOTPRINT.read_text(encoding="utf-8"))
    fab = []
    for kind in ("fp_line", "fp_arc"):
        for item in find(mod, kind):
            layer = [x for x in item if isinstance(x, list) and x[0] == "layer"][0][1]
            if layer == "F.Fab":
                for key in ("start", "end", "mid"):
                    fab += [(float(e[1]), float(e[2])) for e in find(item, key)]
    minx, miny = min(p[0] for p in fab), min(p[1] for p in fab)
    width, height = max(p[0] for p in fab) - minx, max(p[1] for p in fab) - miny
    pads, holes = [], []
    for pad in find(mod, "pad"):
        at = find(pad, "at")[0]
        x, y = float(at[1]) - minx, float(at[2]) - miny
        drill = find(pad, "drill")
        d = float(drill[0][1]) if drill else None
        if pad[2] == "np_thru_hole":
            holes.append({"x": round(x, 3), "y": round(y, 3), "diameter_mm": d})
            continue
        match = re.fullmatch(r"(CN\d+)_(\d+)", pad[1])
        if not match or match.group(1) not in ("CN7", "CN8", "CN9", "CN10", "CN11", "CN12"):
            continue  # CN2/CN3 are not headers in the pin tables
        conn, num = match.group(1), int(match.group(2))
        if conn in ("CN11", "CN12") and num > 70:
            continue  # UM1974 documents 70 pins; the footprint carries 72
        pads.append({"number": f"{conn}-{num}", "x": round(x, 3), "y": round(y, 3), "pitch_mm": 2.54, "drill_mm": d})
    pads.sort(key=lambda q: (int(q["number"].split("-")[0][2:]), int(q["number"].split("-")[1])))
    return {"outline_mm": {"width": round(width, 2), "height": round(height, 2)}, "source": "kicad_footprint", "mounting_holes": holes, "pads": pads}


def pin(pos, pn, mcu=None, alt=None):
    entry = {"position": pos, "pn": pn}
    if mcu:
        entry["mcu_pin"] = mcu
    if alt:
        entry["names"] = alt
    return entry


def mk(pos, label):
    """label: 'D16:PC6' (signal:mcu), 'GND', 'NC', 'A4:PF5|PB9' (alternatives) or a plain power name."""
    if ":" not in label:
        return pin(pos, label if label != "NC" else None)
    sig, mcu = label.split(":")
    if mcu == "NC":
        return pin(pos, sig, alt=["NC"])
    if "|" in mcu:
        return pin(pos, sig, alt=mcu.split("|"))
    return pin(pos, sig, mcu)


# ---- ST Zio connectors (identical on all boards except where deltas apply) ----
CN8_ODD = ["NC", "IOREF", "RESET", "+3.3V", "+5V", "GND", "GND", "VIN"]
CN8_EVEN = ["D43:PC8", "D44:PC9", "D45:PC10", "D46:PC11", "D47:PC12", "D48:PD2", "D49:PG2", "D50:PG3"]
CN9_ODD = ["A0:PA3", "A1:PC0", "A2:PC3", "A3:PF3", "A4:PF5|PB9", "A5:PF10|PB8", "D72:NC", "D71:PA7", "D70:PF2", "D69:PF1", "D68:PF0", "GND", "D67:PD0", "D66:PD1", "D65:PG0"]
CN9_EVEN = ["D51:PD7", "D52:PD6", "D53:PD5", "D54:PD4", "D55:PD3", "GND", "D56:PE2", "D57:PE4", "D58:PE5", "D59:PE6", "D60:PE3", "D61:PF8", "D62:PF7", "D63:PF9", "D64:PG1"]
CN7_ODD = ["D16:PC6", "D17:PB15", "D18:PB13", "D19:PB12", "D20:PA15", "D21:PC7", "D22:PB5", "D23:PB3", "D24:PA4", "D25:PB4"]
CN7_EVEN = ["D15:PB8", "D14:PB9", "AREF", "GND", "D13:PA5", "D12:PA6", "D11:PA7|PB5", "D10:PD14", "D9:PD15", "D8:PF12"]
CN10_ODD = ["AVDD", "AGND", "GND", "A6:PB1", "A7:PC2", "A8:PF4", "D26:PB6", "D27:PB2", "GND", "D28:PD13", "D29:PD12", "D30:PD11", "D31:PE2", "GND", "D32:PA0", "D33:PB0", "D34:PE0"]
CN10_EVEN = ["D7:PF13", "D6:PE9", "D5:PE11", "D4:PF14", "D3:PE13", "D2:PF15", "D1:PG14", "D0:PG9", "D42:PE8", "D41:PE7", "GND", "D40:PE10", "D39:PE12", "D38:PE14", "D37:PE15", "D36:PB10", "D35:PB11"]


def interleave(odd, even):
    out = []
    for i, label in enumerate(odd):
        out.append(mk(2 * i + 1, label))
    for i, label in enumerate(even):
        out.append(mk(2 * i + 2, label))
    return sorted(out, key=lambda p: p["position"])


def zio(overrides):
    """overrides: {(connector, position): label}"""
    tables = {"CN8": (list(CN8_ODD), list(CN8_EVEN)), "CN9": (list(CN9_ODD), list(CN9_EVEN)),
              "CN7": (list(CN7_ODD), list(CN7_EVEN)), "CN10": (list(CN10_ODD), list(CN10_EVEN))}
    for (conn, position), label in overrides.items():
        odd, even = tables[conn]
        (odd if position % 2 else even)[(position - 1) // 2] = label
    return [{"name": conn, "pins": interleave(*tables[conn])} for conn in ("CN7", "CN8", "CN9", "CN10")]


# ---- ST morpho connectors CN11 / CN12 (Table 21; Table 22 for F303ZE) ----
CN11 = [("PC10", "PC11"), ("PC12", "PD2"), ("VDD", "E5V"), ("BOOT0", "GND"), ("PF6", None), ("PF7", "IOREF"), ("PA13", "RESET"),
        ("PA14", "+3.3V"), ("PA15", "+5V"), ("GND", "GND"), ("PB7", "GND"), ("PC13", "VIN"), ("PC14", None), ("PC15", "PA0"),
        ("PH0", "PA1"), ("PH1", "PA4"), ("VBAT", "PB0"), ("PC2", "PC1"), ("PC3", "PC0"), ("PD4", "PD3"), ("PD5", "PG2"),
        ("PD6", "PG3"), ("PD7", "PE2"), ("PE3", "PE4"), ("GND", "PE5"), ("PF1", "PF2"), ("PF0", "PF8"), ("PD1", "PF9"),
        ("PD0", "PG1"), ("PG0", "GND"), ("PE1", "PE6"), ("PG9", "PG15"), ("PG12", "PG10"), (None, "PG13"), ("PD9", "PG11")]
CN12 = [("PC9", "PC8"), ("PB8", "PC6"), ("PB9", "PC5"), ("AVDD", "U5V"), ("GND", "PD8"), ("PA5", "PA12"), ("PA6", "PA11"),
        ("PA7", "PB12"), ("PB6", "PB11"), ("PC7", "GND"), ("PA9", "PB2"), ("PA8", "PB1"), ("PB10", "PB15"), ("PB4", "PB14"),
        ("PB5", "PB13"), ("PB3", "AGND"), ("PA10", "PC4"), ("PA2", "PF5"), ("PA3", "PF4"), ("GND", "PE8"), ("PD13", "PF10"),
        ("PD12", "PE7"), ("PD11", "PD14"), ("PE10", "PD15"), ("PE12", "PF14"), ("PE14", "PE9"), ("PE15", "GND"), ("PE13", "PE11"),
        ("PF13", "PF3"), ("PF12", "PF15"), ("PG14", "PF11"), ("GND", "PE0"), ("PD10", "PG8"), ("PG7", "PG5"), ("PG4", "PG6")]
assert len(CN11) == 35 and len(CN12) == 35


def morpho_pin(pos, pn):
    if pn and pn.startswith("P") and pn[1].isalpha() and pn[2:].isdigit():
        return pin(pos, pn, pn)
    return pin(pos, pn)


def morpho(f303):
    out = []
    for name, rows in (("CN11", [list(r) for r in CN11]), ("CN12", [list(r) for r in CN12])):
        if f303 and name == "CN11":  # Table 22: PF0/PF1 at 29/31, PH1/PH0 at 51/53, PH2 at 67
            rows[14][0], rows[15][0] = "PF0", "PF1"
            rows[25][0], rows[26][0] = "PH1", "PH0"
            rows[33][0] = "PH2"
        pins = []
        for i, (odd, even) in enumerate(rows):
            pins.append(morpho_pin(2 * i + 1, odd))
            pins.append(morpho_pin(2 * i + 2, even))
        out.append({"name": name, "pins": pins})
    return out


F207 = {}
F303 = {("CN9", 7): "A3:PD11", ("CN9", 9): "A4:PD12|PB9", ("CN9", 11): "A5:PD13|PB8", ("CN9", 13): "D72:PA1", ("CN9", 17): "D70:PA8",
        ("CN9", 19): "D69:PA9", ("CN9", 21): "D68:PA10", ("CN10", 19): "D28:PF10", ("CN10", 21): "D29:PF5", ("CN10", 23): "D30:PF3",
        ("CN10", 14): "D1:PC4", ("CN10", 16): "D0:PC5"}
F412 = {("CN9", 7): "A3:PC1", ("CN9", 9): "A4:PC4|PB9", ("CN9", 11): "A5:PC5|PB8", ("CN9", 15): "D71:NC", ("CN10", 11): "A8:PA2"}
F429 = {}
F446 = {("CN9", 15): "D71:NC"}

BOARDS = {
    "nucleo-f207zg": (F207, "Table 13"),
    "nucleo-f303ze": (F303, "Table 14"),
    "nucleo-f412zg": (F412, "Table 15"),
    "nucleo-f413zh": (F412, "Table 16"),
    "nucleo-f429zi": (F429, "Table 17"),
    "nucleo-f439zi": (F429, "Table 17"),
    "nucleo-f446ze": (F446, "Table 18"),
    "nucleo-f722ze": (F446, "Table 18"),
    "nucleo-f746zg": (F429, "Table 19"),
    "nucleo-f756zg": (F429, "Table 19"),
    "nucleo-f767zi": (F429, "Table 19"),
    "nucleo-h743zi": (F429, "Table 20"),
}

for slug, (delta, table) in BOARDS.items():
    notes = [
        f"UM1974 Rev 11: ST Zio connectors {table}, ST morpho connectors {'Table 22' if slug == 'nucleo-f303ze' else 'Table 21'}.",
        "Zio pins carry the Dxx/Ax signal as pn with the STM32 pin as mcu_pin; unconnected pins are listed as NC. CN11 and CN12 are 2x35 footprints, off by default (position is the connector pin number).",
        "Pad coordinates, mounting holes and outline come from a community KiCad footprint, not from ST: the manual's mechanical drawing is an image. Origin is the top-left of the footprint's Fab outline (y down); the Fab bounding box is a drawing outline, so treat the outline dimensions as approximate.",
        "CN11 and CN12 are 72-pad footprints in KiCad while UM1974 lists 70 pins; pads 71 and 72 are omitted. CN2 and CN3 (ST-LINK pads) are not included.",
    ]
    if slug == "nucleo-h743zi":
        notes.append("The canonical nucleo-h743zi entry merges two CubeMX variants, NUCLEO-H743ZI (MB1137, UM1974) and NUCLEO-H743ZI2 (MB1364, UM2407). The pin tables and geometry here are MB1137 only; MB1364 differs in CN7 D8, CN9 A3, D71 and D72, and CN10 D7, D4, D2, D1, D0, D26, D38 and A6 to A8.")
    write_curated(slug, {
        "source": SOURCE,
        "method": "manual transcription of UM1974 connector tables (shared base plus per-board differences)",
        "headers": zio(delta) + morpho(slug == "nucleo-f303ze"),
        "physical_source": PHYSICAL_SOURCE,
        "physical": footprint_physical(),
        "notes": notes,
    })

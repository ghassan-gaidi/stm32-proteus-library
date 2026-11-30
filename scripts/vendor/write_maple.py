#!/usr/bin/env python3
"""LeafLabs Maple rev 5: header pin tables transcribed from maple-r5-schematic.pdf.

The repository ships binary Eagle .brd/.sch files that this project does not parse,
so geometry is not extracted. The tables below were read from 300 dpi renders of the
J1-A/J1-B, J3-A/J3-B, J2, J4 and SV1 symbols in the vendor schematic PDF.
Usage: write_maple.py <leaflabs/maple checkout>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import head_commit, write_curated  # noqa: E402

repo = Path(sys.argv[1])
rel = "maple-r5/maple-r5-schematic.pdf"

TABLE = {
    "J1": ["D0", "D1", "D2", "D3", "D4", "D5", "D6", "D7"],
    "J3": ["D8", "D9", "D10", "D11", "D12", "D13", "GND", "D14"],
    "J2": ["D15", "D16", "D17", "D18", "D19", "D20"],
    "J4": ["JTAG-TRST", "VCC", "VDDA", "GND", "GND", "VIN"],
    "SV1": ["D23", "D24", "D25", "D26", "D27", "D28", "D29", "D30", "D31", "D32", "D33", "D34", "D35", "D36", "D37", "GND"],
}
headers = [{"name": n, "pins": [{"position": i, "pn": pn} for i, pn in enumerate(pins, start=1)]} for n, pins in TABLE.items()]
source = {
    "name": "leaflabs/maple",
    "url": "https://github.com/leaflabs/maple",
    "commit": head_commit(repo),
    "license": "CC-BY-SA-2.0 (repository LICENSE)",
    "files": [rel],
}
for slug in ("maple", "maple-ret6"):
    write_curated(slug, {
        "source": source,
        "method": "manual transcription of header symbols from the rev 5 schematic PDF",
        "headers": headers,
        "physical": None,
        "notes": [
            "J1-A/J1-B and J3-A/J3-B are two pad rows (Arduino spacing and 0.1 inch grid) carrying the same signals; one pin table is recorded per pair.",
            "Pin names are schematic nets (D0..D37); MCU pin mapping is not recorded because no source in this project maps them.",
            "Rev 5 data applied to both Maple entries: it was not verified that the PlatformIO 'Maple' entry is the rev 5 PCB. The RET6 variant is assumed to share the rev 5 PCB.",
            "Geometry not extracted: the vendor Eagle .brd files are binary.",
        ],
    })

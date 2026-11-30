#!/usr/bin/env python3
"""OLIMEXINO-STM32F3 rev D: header pads, nets, mounting holes and outline from the vendor KiCad PCB.

Usage: extract_olimexino_f3.py /path/to/OLIMEX/OLIMEXINO-STM32F3 checkout
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import head_commit, write_curated  # noqa: E402
from sexp import find, parse  # noqa: E402

repo = Path(sys.argv[1])
rel = "HARDWARE/OLIMEXINO-STM32F3-revision-D/OLIMEXINO-STM32F3_Rev_D.kicad_pcb"
pcb = parse((repo / rel).read_text(encoding="utf-8"))

HEADERS = {"PLATFORM1": "J1", "GPIO1": "J2", "CON2": "J3", "CON3": "J4"}


def rot(x, y, a):
    r = math.radians(a)
    return x * math.cos(r) + y * math.sin(r), -x * math.sin(r) + y * math.cos(r)


def ref(fp):
    for p in find(fp, "property"):
        if p[1] == "Reference":
            return p[2]
    for p in find(fp, "fp_text"):
        if p[1] == "reference":
            return p[2]


def layer(x):
    l = [y for y in x if isinstance(y, list) and y[0] == "layer"]
    return l[0][1] if l else None


def absolute(fp, pad):
    at = find(fp, "at")[0][1:]
    angle = float(at[2]) if len(at) > 2 else 0.0
    pa = find(pad, "at")[0][1:]
    dx, dy = rot(float(pa[0]), float(pa[1]), angle)
    return float(at[0]) + dx, float(at[1]) + dy


edge = []
for kind in ("gr_line", "gr_arc"):
    for item in find(pcb, kind):
        if layer(item) == "Edge.Cuts":
            for key in ("start", "end", "mid"):
                edge += [(float(s[1]), float(s[2])) for s in find(item, key)]
raw_headers, holes = [], []
for fp in find(pcb, "footprint"):
    r = ref(fp)
    if r == "PLATFORM1":  # the board outline lives in this footprint's Edge.Cuts items
        at = find(fp, "at")[0][1:]
        for kind in ("fp_line", "fp_arc"):
            for item in find(fp, kind):
                if layer(item) == "Edge.Cuts":
                    for key in ("start", "end", "mid"):
                        edge += [(float(at[0]) + float(s[1]), float(at[1]) + float(s[2])) for s in find(item, key)]
    if r not in HEADERS and not any(p[2] == "np_thru_hole" for p in find(fp, "pad")):
        continue
    for pad in find(fp, "pad"):
        x, y = absolute(fp, pad)
        drill = find(pad, "drill")
        nums = [float(v) for v in drill[0][1:] if v.replace('.', '', 1).isdigit()] if drill else []
        d = nums[0] if nums else None  # oval drills: first value
        if pad[2] == "np_thru_hole":
            if d and d >= 2.0:  # mounting holes only; 0.7 mm pegs belong to the SMD debug header
                holes.append((x, y, d))
            continue
        if r in HEADERS:
            net = find(pad, "net")
            name = net[0][2] if net and len(net[0]) > 2 else None
            raw_headers.append((r, pad[1], name, x, y, d))

minx, miny = min(p[0] for p in edge), min(p[1] for p in edge)
width, height = max(p[0] for p in edge) - minx, max(p[1] for p in edge) - miny


def clean(net):
    if not net or net.startswith(("Net-(", "unconnected-")):
        return None
    return net.lstrip("/")


headers, pads = [], []
for r, name in HEADERS.items():
    rows = [h for h in raw_headers if h[0] == r]
    nets = {}
    for _, num, net, x, y, d in rows:
        nets.setdefault(num, clean(net))
        if d is None:  # SMD pads (debug header J4): the footprint generators only emit through-hole pads
            continue
        pads.append({"number": f"{name}-{num}", "x": round(x - minx, 3), "y": round(y - miny, 3), "pitch_mm": 2.54, "drill_mm": d})
    headers.append({"name": name, "refdes": r, "pins": [{"position": int(n), "pn": nets[n]} for n in sorted(nets, key=int)]})

write_curated("olimex-olimexino-stm32f3", {
    "source": {
        "name": "OLIMEX/OLIMEXINO-STM32F3",
        "url": "https://github.com/OLIMEX/OLIMEXINO-STM32F3",
        "commit": head_commit(repo),
        "license": "GPL-3.0 (repository LICENSE; hardware license not separately stated)",
        "files": [rel],
    },
    "method": "KiCad PCB parse: pad nets give pin names, pad positions and Edge.Cuts give geometry (origin = board top-left, y down)",
    "headers": headers,
    "physical": {
        "outline_mm": {"width": round(width, 2), "height": round(height, 2)},
        "source": "kicad_footprint",
        "mounting_holes": [{"x": round(x - minx, 3), "y": round(y - miny, 3), "diameter_mm": d} for x, y, d in holes],
        "pads": pads,
    },
    "notes": [
        "J1 is the Arduino-style platform footprint: each pin number has two pads (Arduino spacing and 0.1 inch grid), both recorded in physical.pads.",
        "J4 (SMD 2x5 debug header) has pin names but no pad geometry in physical.pads, which only carries through-hole pads.",
        "Pad numbers are prefixed with the header name because pad numbers repeat across headers.",
        "Pin names are PCB net names with the leading slash removed; unnamed nets are null.",
    ],
})

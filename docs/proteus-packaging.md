# Proteus 8.17 packaging recipe (manual, per batch)

Proteus device libraries (`.LIB`/`.IDX`) are binary, undocumented, and created
only by the GUI. Reverse-engineering them is prohibited by the Proteus EULA
§6.1/§6.2, so this step is deliberately manual. Everything up to the GUI is
automated; everything in the GUI is enumerated so it stays repeatable.

## Inputs per board

`bash scripts/rebuild.sh` writes one folder per batch under `proteus/`:

- `proteus/batch-N/manifest.csv` — ordered work list
- `proteus/batch-N/MANIFEST.md` — checklist and status counts
- `gen/pinout/<slug>.csv` — pin order, pin numbers, names, Arduino aliases, AF
- `gen/kicad/<slug>.kicad_sym` — schematic symbol
- `gen/kicad/<slug>.kicad_mod` — footprint (or `DIMS UNKNOWN` placeholder)
- `dxf/<slug>.dxf` — R12 outline for the PCB/board shape

Physical geometry comes from piit79 for BluePill/BlackPill/WeAct pills and
from the official KiCad `Module.pretty`/`MCU_Module` libraries for the Maple
Mini. Other cards keep `physical: null` until a footprint or measurement is
added to `scripts/parse_kicad.py`.
- batch 5: `proteus/batch-5/mcus.csv` plus canonical pin data in
  `data/canonical/mcus/<part>.json`

Statuses in the manifest:

| Status | Meaning | Action |
|---|---|---|
| `ready_for_gui` | header pins and a measured outline exist | package directly |
| `missing_header_geometry` | only MCU used pins are known (ST `.ioc` limitation) | add header positions from the board manual before packaging, or ship as an MCU-centric part |
| `missing_physical` | headers exist but the outline is a placeholder | package the symbol; replace the placeholder DXF when dimensions are measured |

## Per-batch procedure

1. Start Proteus: `wine /opt/proteus/BIN/PDS.EXE` (install at `/opt/proteus`).
2. Open the batch library (`proteus/batch-N/`) or create it once.
3. Work `manifest.csv` top to bottom. For each row:
   1. Create a new device named exactly `board`.
   2. Add pins in `position` order from `pinout_csv`; use `pn` as the pin name
      and keep `silkscreen`/`arduino` as aliases where Proteus allows them.
   3. Mark power pins as power inputs; leave AF data in the datasheet/property
      fields (Proteus has no native AF-number field).
   4. Attach `kicad_mod`/`dxf` as the PCB footprint/outline.
   5. Set **PRIMITIVE = NULL** (schematic + PCB/header only). Set **VSM = N/A**:
      Proteus 8.17 has no STM32 VSM model, so simulation is out of scope.
   6. Save, then tick the row in `packaged.csv` (copy `manifest.csv`, add a
      `packaged` column with the date).
4. Save the library and close Proteus. Do not commit `.LIB`/`.IDX` generated
   from restricted vendor models; the canonical data and KiCad/DXF artifacts
   are the redistributable output.
5. Re-run `bash scripts/rebuild.sh`. Only boards whose manifest rows changed
   need repackaging; the manifest order is stable.

## Batch 5 (MCU parts)

Create one schematic device per row in `mcus.csv`, using the pin list from
`canonical_json`. These are MCU-centric parts for designs that do not use a
board card; `PRIMITIVE=NULL`, `VSM=N/A`.

## Attribution

- ST pin/signal data: BSD-3-Clause (STMicroelectronics).
- Embassy AF numbers: source repository has no license file; treat as
  reference-only and do not redistribute derived binaries without checking.
- PlatformIO metadata: Apache-2.0.
- STM32duino pin names: BSD-3-Clause (per-file).
- piit79 `Kicad-STM32` geometry: no license file found; keep derived physical
  data segregated and attributed, and do not redistribute the 3D binaries.
- KiCad libraries: CC-BY-SA-4.0 (with KiCad exception) where used.

Per-board source, commit and license are recorded in each canonical document's
`provenance` map.

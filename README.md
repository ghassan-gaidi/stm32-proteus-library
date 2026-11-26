# STM32 → Proteus Library

**A reproducible, provenance-tracked data pipeline that turns upstream STM32 sources into canonical part data, pinout tables, KiCad symbols/footprints and DXF board outlines — input for building STM32 board and MCU devices in Proteus.**

[![Boards](https://img.shields.io/badge/boards-460-1f6feb?style=flat-square)](#coverage)
[![MCU documents](https://img.shields.io/badge/MCU%20documents-2282-1f6feb?style=flat-square)](#coverage)
[![Pinout tables](https://img.shields.io/badge/pinout%20tables-460-2ea043?style=flat-square)](#what-you-get)
[![DXF outlines](https://img.shields.io/badge/DXF%20outlines-460-2ea043?style=flat-square)](#what-you-get)
[![Rebuild](https://img.shields.io/badge/rebuild-deterministic-8250df?style=flat-square)](#quick-start)
[![Proteus](https://img.shields.io/badge/Proteus-8.17%20(target)-e36209?style=flat-square)](#proteus-packaging)

---

## Why

Proteus ships no STM32 board cards and only partial MCU models. Hand-drawing a
Nucleo-144 symbol pin by pin is slow and easy to get wrong. The upstream data
already exists — ST's pin database, Embassy's generated register metadata,
PlatformIO's board manifests, STM32duino variants and KiCad's footprint
libraries — but it is scattered, in different formats, and sometimes
contradicts itself.

This project normalizes all of it into **one canonical document per board and
per MCU**, records where every field came from, logs every disagreement instead
of hiding it, and derives the artifacts you actually need from that canon:

| Artifact | Count | Path |
|---|---|---|
| Canonical board documents | 460 | `data/canonical/boards/` |
| Canonical MCU documents | 2282 | `data/canonical/mcus/` |
| Pinout tables (order, pin no., name, Arduino alias, AF) | 460 | `gen/pinout/<slug>.csv` |
| KiCad schematic symbols | 460 | `gen/kicad/<slug>.kicad_sym` |
| KiCad footprints | 460 | `gen/kicad/<slug>.kicad_mod` |
| DXF R12 board outlines | 460 | `dxf/<slug>.dxf` |
| Proteus packaging manifests | 6 batches | `proteus/batch-N/` |

Nothing in `data/canonical/`, `gen/`, `dxf/` or `proteus/` is hand-edited: it is
all rewritten by `make rebuild` from committed sources.

## Quick start

```bash
git clone <this-repo> && cd STM32-Proteus-Library-project

make rebuild        # fetch → normalize → validate → generate → report
make verify         # 12 acceptance checks over the generated output
```

`make rebuild` is idempotent. Run any single stage when iterating:

```bash
make fetch        # clone/pin upstream repos into ~/stm32-proteus-research
make normalize    # parse every source, merge into data/canonical/
make validate     # JSON-schema validate every canonical document
make generate     # pinout CSV, KiCad sym/mod, DXF, 3D manifest, Proteus manifests
make report       # gen/summary.md, conflicts.csv, verify_outputs.py
```

Requirements: `python3` (stdlib only), `git`, and `bash`. No network access is
needed after `make fetch` — every source is pinned by commit in
[`sources.json`](sources.json).

## Pipeline

```mermaid
flowchart LR
    subgraph SRC["Pinned sources"]
      A1["STM32_open_pin_data<br/>ST pin DB"]
      A2["STM32 .ioc files<br/>boards"]
      A3["stm32-data-generated<br/>Embassy AF"]
      A4["platform-ststm32<br/>board metadata"]
      A5["Arduino_Core_STM32<br/>variant names"]
      A6["Kicad-STM32<br/>+ kicad-footprints/symbols"]
    end

    A1 & A2 & A3 & A4 & A5 & A6 --> N["parse_*.py<br/>normalize"]
    N --> M["merge.py<br/>field-wise precedence"]
    M --> C[("data/canonical<br/>boards + mcus")]
    C --> V{"JSON Schema<br/>validate"}
    V --> G["generate_*.py"]
    G --> O1["gen/pinout/*.csv"]
    G --> O2["gen/kicad/*.kicad_sym / .kicad_mod"]
    G --> O3["dxf/*.dxf"]
    G --> O4["proteus/batch-*<br/>manifests"]
    G --> R["gen/summary.md<br/>conflicts.csv"]
```

Every canonical document carries a `provenance` map naming the source repo,
commit and license for each field group, so a value can always be traced back.

## Repository layout

```
data/normalized/       intermediate per-source extracts (regenerated)
data/canonical/        canonical boards + MCUs (regenerated, committed)
  conflicts.csv        every field where sources disagreed, with the winner
gen/                   pinout CSVs, KiCad symbols/footprints, summary report
dxf/                   R12 outlines for schematic body / PCB edge
proteus/batch-N/       per-batch Proteus packaging work lists
schema/                JSON Schemas + validate.py
scripts/               fetch, parse, merge, generate, report, verify
docs/                  plan, specs, tooling notes, Proteus recipe
validation/            last rebuild + verification logs
```

## Coverage

Boards are split into five packaging batches, smallest and best-documented
first:

| Batch | Content | Boards | Status |
|---|---|---|---|
| 1 | Third-party pills & small cards (BluePill, BlackPill, Maple, WeAct, Olimex, STM32-E407…) | 22 | 11 `ready_for_gui`, 11 need header geometry |
| 2 | Nucleo boards | 104 | MCU data complete, headers pending |
| 3 | Discovery kits | 165 | MCU data complete, headers pending |
| 4 | Evaluation / expansion boards | 169 | MCU data complete, headers pending |
| 5 | MCU-centric parts | 2039 parts | pin data from canonical MCU docs |

Aggregate numbers and the conflict table live in
[`gen/summary.md`](gen/summary.md); per-batch status in
`proteus/batch-N/MANIFEST.md`.

### Known gaps (deliberate, not guessed)

- **Header geometry.** ST `.ioc` files list *used* pins and labels, never
  physical header positions, so ST boards carry `headers: []` and
  `physical: null`. A board is only marked `ready_for_gui` when a measured
  outline and header map exist.
- **Physical outlines** exist for the 11 Batch-1 cards that matched a KiCad
  footprint; the rest are placeholders.
- **F1 AF numbers.** The upstream sources encode F1 alternate functions as
  AFIO remaps, not AF indices, so those lists are empty rather than invented.
- **VSM simulation.** Proteus has no STM32 VSM model; all parts are
  `PRIMITIVE = NULL`, `VSM = N/A`.

Missing data is tagged in the canonical document, never defaulted to a
plausible-looking value.

## Proteus packaging

Proteus device libraries (`.LIB` + `.IDX`) are undocumented binaries that only
the GUI writes, and reverse-engineering them is prohibited by the Proteus EULA
§6. This repository therefore stops at the **inputs**: ordered work lists per
batch, validated pin order, symbol, footprint and outline. The final
`Library → Make Device` pass is a documented manual procedure —
see [`docs/proteus-packaging.md`](docs/proteus-packaging.md), including the
attempted `Xvfb` + `xdotool` automation and why it was rejected.

## Sources & attribution

Rebuild inputs are pinned by commit in [`sources.json`](sources.json) and listed
with commits and licenses in [`SOURCES.md`](SOURCES.md). Research clones are
kept outside the repo (`~/stm32-proteus-research/resources`) and symlinked into
`data/raw/`, which is never committed.

- ST pin/signal data — BSD-3-Clause (STMicroelectronics)
- Embassy AF numbers — reference-only; source repo states no license
- PlatformIO metadata — Apache-2.0
- STM32duino pin names — BSD-3-Clause (per-file)
- piit79 `Kicad-STM32` geometry — no license file found; derived physical data kept segregated and attributed, 3D binaries not redistributed
- KiCad libraries — CC-BY-SA-4.0 (with KiCad exception) where used

Because derived KiCad artifacts inherit upstream licenses, **this repository
carries no blanket license of its own**; check the per-field `provenance` entry
and the table above before redistributing a given file.

## Documentation

| Document | Contents |
|---|---|
| [`docs/plans/stm32-proteus-library.md`](docs/plans/stm32-proteus-library.md) | phase plan and current task state |
| [`docs/specs/canonical-board-schema.md`](docs/specs/canonical-board-schema.md) | canonical board document contract |
| [`docs/tooling.md`](docs/tooling.md) | toolchain, scripts and determinism notes |
| [`docs/proteus-packaging.md`](docs/proteus-packaging.md) | manual `.LIB`/`.IDX` recipe and Make Device steps |
| [`SOURCES.md`](SOURCES.md) | pinned sources, commits, licenses |

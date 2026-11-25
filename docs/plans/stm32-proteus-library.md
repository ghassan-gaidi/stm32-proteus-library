# Plan: STM32 boards/cards library for Proteus 8.17 (maximum coverage)

Research complete. Full findings in ~/stm32-proteus-research/report/ (01-06). This plan is the execution roadmap.

## Goal
Maximum STM32 card coverage on Proteus 8.17: all ST official boards (232) + third-party (BluePill, BlackPill, Maple Mini, Olimex, WeAct, etc.) + MCUs, automated on data/pinout/DXF side, GUI packaging modular and repeatable, full rebuilds trivial.

## Current state (verified)
- Proteus 8.17 at /opt/proteus (Linux/wine). No native STM32 VSM model (VERIFIED).
- .LIB/.IDX binary, undocumented, GUI-only; EULA §6 prohibits reverse engineering.
- Resources cloned in ~/stm32-proteus-research/resources/ (11 repos, ~2.5GB, SOURCES.md).
- MCU union: 2710 distinct. Boards: ST 232, platformio 297 (110 ST + 187 third-party).

## Answers to open questions (user-confirmed)
Target 8.17; broadest board scope; KiCad dims + DXF generation + tagged missing dims; schematic+PCB/header first with VSM only where supported; clean permissive attribution; per-field license provenance; third-party Batch 1 = WeAct BlackPill F401/F411, BluePill F103, Maple Mini, Olimex.

## Batches
0 tooling/schema/pipeline; 1 third-party priority; 2 ST Nucleo (232); 3 ST Discovery/Eval/IoT; 4 remaining third-party + breakout; 5 MCUs without boards.

## Phases
0 Tooling & scaffold (make rebuild). 1 Normalization pipeline (parsers + merge, conflicts.csv). 2 Schema & validation (JSON Schema, per-field license/provenance). 3 Pinout & DXF/layout generation (KiCad-derived, tagged missing dims). 4 Proteus GUI packaging (manual, modular, per-batch .LIB/.IDX, PRIMITIVE=NULL). 5 Validation & testing per batch. 6 Distribution with attribution.

## Rebuild strategy
Single entry `scripts/rebuild.sh`: fetch (pinned commits) -> normalize -> validate -> generate -> report. Idempotent, no hidden state. A source update = bump commit in SOURCES.md, re-run, review conflicts.csv diff.

## Manual GUI fit
Only Phase 4 requires GUI. Isolated, documented, batched. Output treated as build artifact in proteus/<batch>/.

## Worst case
If .LIB/.IDX cannot be generated (confirmed), deliver canonical data + KiCad artifacts + manual GUI recipe; boards schematic/PCB-only (PRIMITIVE=NULL). Data pipeline investment reusable.

## First action in build mode
Implement Phase 1 parsers (parse_st_xml.py, parse_st_ioc.py) on ST open_pin_data, emitting canonical JSON for 232 ST boards; validate against schema; then Batch 1 third-party cards.
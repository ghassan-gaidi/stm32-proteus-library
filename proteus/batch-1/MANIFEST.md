# Proteus batch 1 — packaging manifest

Boards: **22**

| Status | Boards | Meaning |
|---|---|---|
| ready_for_gui | 12 | header pins + physical outline available |
| missing_header_geometry | 5 | MCU used pins only; headers must be added in the GUI |
| missing_physical | 5 | header pins exist, outline or pad geometry is missing |

All devices are schematic/PCB only: `PRIMITIVE=NULL`, `VSM=N/A` (no STM32 VSM in 8.17).

## Order of work

1. Open Proteus 8.17 (`wine /opt/proteus/BIN/PDS.EXE`) and the library for this batch.
2. For each row in `manifest.csv`: create the device, assign the pins from `pinout_csv`,
   attach `kicad_mod`/`dxf` as the PCB footprint, set `PRIMITIVE=NULL` and `VSM=N/A`.
3. Save the batch library under `proteus/batch-N/` and tick the board in
   `proteus/batch-N/packaged.csv` (copy of `manifest.csv` plus a `packaged` date column).

See `docs/proteus-packaging.md` for the full repeatable recipe and attribution rules.

## Boards

| # | Board | MCU | Header pins | Used pins | Outline | Status |
|---|---|---|---|---|---|---|
| 1 | BlackPill F103C8 | STM32F103C(8-B)Tx | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 2 | BlackPill F103C8 (128k) | STM32F103C(8-B)Tx | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 3 | BlackPill F303CC | STM32F303C(B-C)Tx | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 4 | BluePill F103C6 | STM32F103C(4-6)Tx | 40 | 0 | 23.1x53.5 | ready_for_gui |
| 5 | BluePill F103C8 | STM32F103C(8-B)Tx | 40 | 0 | 23.1x53.5 | ready_for_gui |
| 6 | BluePill F103C8 (128k) | STM32F103C(8-B)Tx | 40 | 0 | 23.1x53.5 | ready_for_gui |
| 7 | Maple | STM32F103R(8-B)Tx | 44 | 0 | — | missing_physical |
| 8 | Maple (RET6) | STM32F103R(C-D-E)Tx | 44 | 0 | — | missing_physical |
| 9 | Maple Mini Bootloader 2.0 | STM32F103C(8-B)Tx | 40 | 0 | 18.28x52.57 | ready_for_gui |
| 10 | Maple Mini Original | STM32F103C(8-B)Tx | 40 | 0 | 18.28x52.57 | ready_for_gui |
| 11 | Olimex OLIMEXINO-STM32F3 | STM32F303R(B-C)Tx | 64 | 0 | 68.54x53.34 | ready_for_gui |
| 12 | Olimex STM32-H103 | STM32F103R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 13 | Olimex STM32-P405 | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 14 | OLIMEXINO-STM32 | STM32F103R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 15 | STM32-E407 | STM32F407Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 16 | STM32-H407 | STM32F407Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 17 | WeAct Studio BlackPill V2.0 (STM32F401CC) | STM32F401C(B-C)Ux | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 18 | WeAct Studio BlackPill V2.0 (STM32F411CE) | STM32F411C(C-E)Ux | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 19 | WeAct Studio BlackPill V3.0 (STM32F401CE) | STM32F401C(D-E)Ux | 34 | 0 | 24.7x58.5 | ready_for_gui |
| 20 | WeAct Studio MiniSTM32H743VITX | STM32H743VITx | 88 | 0 | 40.64x66.88 | missing_physical |
| 21 | WeAct Studio MiniSTM32H750VBTX | STM32H750VBTx | 88 | 0 | 40.64x66.88 | missing_physical |
| 22 | WeAct Studio STM32G474 CoreBoard | STM32G474C(B-C-E)Ux | 48 | 0 | 36.28x28.14 | missing_physical |

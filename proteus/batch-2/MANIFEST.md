# Proteus batch 2 — packaging manifest

Boards: **104**

| Status | Boards | Meaning |
|---|---|---|
| ready_for_gui | 0 | header pins + physical outline available |
| missing_header_geometry | 104 | MCU used pins only; headers must be added in the GUI |
| missing_physical | 0 | header pins exist, outline or pad geometry is missing |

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
| 1 | NUCLEO-C031C6 | STM32C031C(4-6)Tx | 0 | 15 | — | missing_header_geometry |
| 2 | NUCLEO-C051C8 | STM32C051C8Tx | 0 | 13 | — | missing_header_geometry |
| 3 | NUCLEO-C071RB | STM32C071RBTx | 0 | 17 | — | missing_header_geometry |
| 4 | NUCLEO-C092RC | STM32C092RCTx | 0 | 17 | — | missing_header_geometry |
| 5 | NUCLEO-F030R8 | STM32F030R8Tx | 0 | 10 | — | missing_header_geometry |
| 6 | NUCLEO-F031K6 | STM32F031K6Tx | 0 | 5 | — | missing_header_geometry |
| 7 | NUCLEO-F042K6 | STM32F042K(4-6)Tx | 0 | 6 | — | missing_header_geometry |
| 8 | NUCLEO-F070RB | STM32F070RBTx | 0 | 10 | — | missing_header_geometry |
| 9 | NUCLEO-F072RB | STM32F072R(8-B)Tx | 0 | 10 | — | missing_header_geometry |
| 10 | NUCLEO-F091RC | STM32F091R(B-C)Tx | 0 | 10 | — | missing_header_geometry |
| 11 | NUCLEO-F103RB | STM32F103R(8-B)Tx | 0 | 12 | — | missing_header_geometry |
| 12 | NUCLEO-F207ZG | STM32F207Z(C-E-F-G)Tx | 0 | 30 | — | missing_header_geometry |
| 13 | NUCLEO-F302R8 | STM32F302R(6-8)Tx | 0 | 12 | — | missing_header_geometry |
| 14 | NUCLEO-F303K8 | STM32F303K(6-8)Tx | 0 | 6 | — | missing_header_geometry |
| 15 | NUCLEO-F303RE | STM32F303R(D-E)Tx | 0 | 12 | — | missing_header_geometry |
| 16 | NUCLEO-F303ZE | STM32F303Z(D-E)Tx | 0 | 18 | — | missing_header_geometry |
| 17 | NUCLEO-F334R8 | STM32F334R(6-8)Tx | 0 | 12 | — | missing_header_geometry |
| 18 | NUCLEO-F401RE | STM32F401R(D-E)Tx | 0 | 12 | — | missing_header_geometry |
| 19 | NUCLEO-F410RB | STM32F410R(8-B)Tx | 0 | 12 | — | missing_header_geometry |
| 20 | NUCLEO-F411RE | STM32F411R(C-E)Tx | 0 | 12 | — | missing_header_geometry |
| 21 | NUCLEO-F412ZG | STM32F412Z(E-G)Tx | 0 | 21 | — | missing_header_geometry |
| 22 | NUCLEO-F413ZH | STM32F413Z(G-H)Tx | 0 | 21 | — | missing_header_geometry |
| 23 | NUCLEO-F429ZI | STM32F429ZITx | 0 | 29 | — | missing_header_geometry |
| 24 | NUCLEO-F439ZI | STM32F439Z(G-I)Tx | 0 | 29 | — | missing_header_geometry |
| 25 | NUCLEO-F446RE | STM32F446R(C-E)Tx | 0 | 12 | — | missing_header_geometry |
| 26 | NUCLEO-F446ZE | STM32F446Z(C-E)Tx | 0 | 20 | — | missing_header_geometry |
| 27 | NUCLEO-F722ZE | STM32F722Z(C-E)Tx | 0 | 21 | — | missing_header_geometry |
| 28 | NUCLEO-F746ZG | STM32F746ZGTx | 0 | 32 | — | missing_header_geometry |
| 29 | NUCLEO-F756ZG | STM32F756ZGTx | 0 | 32 | — | missing_header_geometry |
| 30 | NUCLEO-F767ZI | STM32F767ZITx | 0 | 30 | — | missing_header_geometry |
| 31 | NUCLEO-G031K8 | STM32G031K(4-6-8)Tx | 0 | 9 | — | missing_header_geometry |
| 32 | NUCLEO-G070RB | STM32G070RBTx | 0 | 10 | — | missing_header_geometry |
| 33 | NUCLEO-G071RB | STM32G071R(6-8-B)Tx | 0 | 10 | — | missing_header_geometry |
| 34 | NUCLEO-G0B1RE | STM32G0B1R(B-C-E)Tx | 0 | 10 | — | missing_header_geometry |
| 35 | NUCLEO-G431KB | STM32G431K(6-8-B)Tx | 0 | 7 | — | missing_header_geometry |
| 36 | NUCLEO-G431RB | STM32G431R(6-8-B)Tx | 0 | 13 | — | missing_header_geometry |
| 37 | NUCLEO-G474RE | STM32G474R(B-C-E)Tx | 0 | 13 | — | missing_header_geometry |
| 38 | NUCLEO-G491RE | STM32G491R(C-E)Tx | 0 | 13 | — | missing_header_geometry |
| 39 | NUCLEO-H503RB | STM32H503RBTx | 0 | 22 | — | missing_header_geometry |
| 40 | NUCLEO-H533RE | STM32H533RETx | 0 | 22 | — | missing_header_geometry |
| 41 | NUCLEO-H553ZG | STM32H553ZGTx | 0 | 58 | — | missing_header_geometry |
| 42 | NUCLEO-H563ZI | STM32H563ZITx | 0 | 46 | — | missing_header_geometry |
| 43 | NUCLEO-H5E5ZJ | STM32H5E5ZJTx | 0 | 58 | — | missing_header_geometry |
| 44 | NUCLEO-H723ZG | STM32H723ZGTx | 0 | 29 | — | missing_header_geometry |
| 45 | NUCLEO-H743ZI | STM32H743ZITx | 0 | 50 | — | missing_header_geometry |
| 46 | NUCLEO-H745ZI-Q | STM32H745ZITx | 0 | 27 | — | missing_header_geometry |
| 47 | NUCLEO-H753ZI | STM32H753ZITx | 0 | 26 | — | missing_header_geometry |
| 48 | NUCLEO-H755ZI-Q | STM32H755ZITx | 0 | 27 | — | missing_header_geometry |
| 49 | NUCLEO-H7A3ZI-Q | STM32H7A3Z(G-I)TxQ | 0 | 17 | — | missing_header_geometry |
| 50 | NUCLEO-H7S3L8 | STM32H7S3L8Hx | 0 | 52 | — | missing_header_geometry |
| 51 | NUCLEO-L010RB | STM32L010RBTx | 0 | 9 | — | missing_header_geometry |
| 52 | NUCLEO-L011K4 | STM32L011K(3-4)Tx | 0 | 7 | — | missing_header_geometry |
| 53 | NUCLEO-L031K6 | STM32L031K(4-6)Tx | 0 | 7 | — | missing_header_geometry |
| 54 | NUCLEO-L053R8 | STM32L053R(6-8)Tx | 0 | 10 | — | missing_header_geometry |
| 55 | NUCLEO-L073RZ | STM32L073R(B-Z)Tx | 0 | 9 | — | missing_header_geometry |
| 56 | NUCLEO-L152RE | STM32L152RETx | 0 | 12 | — | missing_header_geometry |
| 57 | NUCLEO-L412KB | STM32L412KBUx | 0 | 9 | — | missing_header_geometry |
| 58 | NUCLEO-L412RB-P | STM32L412RBTxP | 0 | 16 | — | missing_header_geometry |
| 59 | NUCLEO-L432KC | STM32L432K(B-C)Ux | 0 | 9 | — | missing_header_geometry |
| 60 | NUCLEO-L433RC-P | STM32L433RCTxP | 0 | 16 | — | missing_header_geometry |
| 61 | NUCLEO-L452RE | STM32L452R(C-E)Tx | 0 | 12 | — | missing_header_geometry |
| 62 | NUCLEO-L452RE-P | STM32L452RETxP | 0 | 16 | — | missing_header_geometry |
| 63 | NUCLEO-L476RG | STM32L476R(C-E-G)Tx | 0 | 12 | — | missing_header_geometry |
| 64 | NUCLEO-L496ZG | STM32L496Z(E-G)Tx | 0 | 19 | — | missing_header_geometry |
| 65 | NUCLEO-L496ZG-P | STM32L496ZGTxP | 0 | 25 | — | missing_header_geometry |
| 66 | NUCLEO-L4A6ZG | STM32L4A6ZGTx | 0 | 19 | — | missing_header_geometry |
| 67 | NUCLEO-L4P5ZG | STM32L4P5Z(G-E)Tx | 0 | 20 | — | missing_header_geometry |
| 68 | NUCLEO-L4R5ZI | STM32L4R5Z(G-I)Tx | 0 | 22 | — | missing_header_geometry |
| 69 | NUCLEO-L4R5ZI-P | STM32L4R5ZITxP | 0 | 84 | — | missing_header_geometry |
| 70 | NUCLEO-L552ZE-Q | STM32L552Z(C-E)TxQ | 0 | 25 | — | missing_header_geometry |
| 71 | NUCLEO-N657X0-Q | STM32N657X0HxQ | 0 | 54 | — | missing_header_geometry |
| 72 | NUCLEO-U031R8 | STM32U031R8Tx | 0 | 14 | — | missing_header_geometry |
| 73 | NUCLEO-U083RC | STM32U083RCTx | 0 | 14 | — | missing_header_geometry |
| 74 | NUCLEO-U345RC-Q | STM32U345RCTxQ | 0 | 15 | — | missing_header_geometry |
| 75 | NUCLEO-U366RE-Q | STM32U366RETxQ | 0 | 16 | — | missing_header_geometry |
| 76 | NUCLEO-U385RG-Q | STM32U385RGTxQ | 0 | 19 | — | missing_header_geometry |
| 77 | NUCLEO-U3A6ZH-Q | STM32U3A6ZHTxQ | 0 | 32 | — | missing_header_geometry |
| 78 | NUCLEO-U3C5ZI-Q | STM32U3C5ZITxQ | 0 | 26 | — | missing_header_geometry |
| 79 | NUCLEO-U545RE-Q | STM32U545RETxQ | 0 | 18 | — | missing_header_geometry |
| 80 | NUCLEO-U575ZI-Q | STM32U575ZITxQ | 0 | 27 | — | missing_header_geometry |
| 81 | NUCLEO-U5A5ZJ-Q | STM32U5A5ZJTxQ | 0 | 29 | — | missing_header_geometry |
| 82 | NUCLEO-WB05KZ | STM32WB05KZVx | 0 | 21 | — | missing_header_geometry |
| 83 | NUCLEO-WB07CC | STM32WB07CCVx | 0 | 29 | — | missing_header_geometry |
| 84 | NUCLEO-WB09KE | STM32WB09KEVx | 0 | 21 | — | missing_header_geometry |
| 85 | NUCLEO-WB15CC | STM32WB15CCUx | 0 | 16 | — | missing_header_geometry |
| 86 | NUCLEO-WB52VGY | STM32WB52VGYx | 0 | 15 | — | missing_header_geometry |
| 87 | NUCLEO-WB55RG | STM32WB55RGVx | 0 | 19 | — | missing_header_geometry |
| 88 | NUCLEO-WBA25CE1 | STM32WBA25CEUx | 0 | 36 | — | missing_header_geometry |
| 89 | NUCLEO-WBA52CG | STM32WBA52CGUx | 0 | 22 | — | missing_header_geometry |
| 90 | NUCLEO-WBA55CG | STM32WBA55CGUx | 0 | 21 | — | missing_header_geometry |
| 91 | NUCLEO-WBA65RI | STM32WBA65RIVx | 0 | 31 | — | missing_header_geometry |
| 92 | NUCLEO-WL33CC1 | STM32WL33CCVx | 0 | 14 | — | missing_header_geometry |
| 93 | NUCLEO-WL33CC2 | STM32WL33CCVx | 0 | 14 | — | missing_header_geometry |
| 94 | NUCLEO-WL3RKB1 | STM32WL3RKBVx | 0 | 14 | — | missing_header_geometry |
| 95 | NUCLEO-WL3RKB2 | STM32WL3RKBVx | 0 | 14 | — | missing_header_geometry |
| 96 | NUCLEO-WL43RE1 | STM32WL43REVx | 0 | 26 | — | missing_header_geometry |
| 97 | NUCLEO-WL43RE2 | STM32WL43REVx | 0 | 26 | — | missing_header_geometry |
| 98 | NUCLEO-WL55JC1 | STM32WL55JCIx | 0 | 18 | — | missing_header_geometry |
| 99 | NUCLEO-WL55JC2 | STM32WL55JCIx | 0 | 18 | — | missing_header_geometry |
| 100 | P-Nucleo WB55RG | STM32WB55RG | 0 | 0 | — | missing_header_geometry |
| 101 | P-NUCLEO-WB55-Nucleo | STM32WB55RGVx | 0 | 19 | — | missing_header_geometry |
| 102 | P-NUCLEO-WB55-USBDongle | STM32WB55CGUx | 0 | 14 | — | missing_header_geometry |
| 103 | ST Nucleo L486RG | STM32L486RGTx | 0 | 0 | — | missing_header_geometry |
| 104 | ST Nucleo WL55JC | STM32WL55JC | 0 | 0 | — | missing_header_geometry |

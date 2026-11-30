# Proteus batch 3 — packaging manifest

Boards: **165**

| Status | Boards | Meaning |
|---|---|---|
| ready_for_gui | 0 | header pins + physical outline available |
| missing_header_geometry | 165 | MCU used pins only; headers must be added in the GUI |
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
| 1 | 32F412GDISCOVERY | STM32F412Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 2 | 32F723EDISCOVERY | STM32F723I(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 3 | 3DP001V1 Evaluation board for 3D printer | STM32F401V(D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 4 | B-G473E-ZEST1S | STM32G473Q(B-C-E)Tx | 0 | 117 | — | missing_header_geometry |
| 5 | B-G474E-DPOW1 | STM32G474R(B-C-E)Tx | 0 | 50 | — | missing_header_geometry |
| 6 | B-L072Z-LRWAN1 | STM32L072C(B-Z)Yx | 0 | 21 | — | missing_header_geometry |
| 7 | B-L462E-CELL1 | STM32L462REYx | 0 | 54 | — | missing_header_geometry |
| 8 | B-L475E-IOT01A1 | STM32L475V(C-E-G)Tx | 0 | 81 | — | missing_header_geometry |
| 9 | B-L475E-IOT01A2 | STM32L475V(C-E-G)Tx | 0 | 81 | — | missing_header_geometry |
| 10 | B-L4S5I-IOT01A | STM32L4S5VITx | 0 | 84 | — | missing_header_geometry |
| 11 | B-U585I-IOT02A | STM32U585AIIxQ | 0 | 76 | — | missing_header_geometry |
| 12 | Black STM32F407VE | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 13 | Black STM32F407VG | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 14 | Black STM32F407ZE | STM32F407Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 15 | Black STM32F407ZG | STM32F407Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 16 | Blue STM32F407VE Mini | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 17 | Core board F401RCT6 | STM32F401R(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 18 | P-L496G-CELL01 | STM32L496A(E-G)Ix | 0 | 131 | — | missing_header_geometry |
| 19 | P-L496G-CELL02 | STM32L496A(E-G)Ix | 0 | 131 | — | missing_header_geometry |
| 20 | RHF76 052 | STM32L051C(6-8)Tx | 0 | 0 | — | missing_header_geometry |
| 21 | SensorTile.box | STM32L4R9Z(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 22 | ST 32F3348DISCOVERY | STM32F334C(4-6-8)Tx | 0 | 0 | — | missing_header_geometry |
| 23 | ST 32F401CDISCOVERY | STM32F401V(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 24 | ST 32F411EDISCOVERY | STM32F411V(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 25 | ST 32F413HDISCOVERY | STM32F413Z(G-H)Tx | 0 | 0 | — | missing_header_geometry |
| 26 | ST 32F429IDISCOVERY | STM32F429ZITx | 0 | 0 | — | missing_header_geometry |
| 27 | ST 32F469IDISCOVERY | STM32F469NIH6 | 0 | 0 | — | missing_header_geometry |
| 28 | ST 32F746GDISCOVERY | STM32F746NGH6 | 0 | 0 | — | missing_header_geometry |
| 29 | ST 32F769IDISCOVERY | STM32F769NIH6 | 0 | 0 | — | missing_header_geometry |
| 30 | ST 32L0538DISCOVERY | STM32L053C(6-8)Tx | 0 | 0 | — | missing_header_geometry |
| 31 | ST 32L100DISCOVERY | STM32L100RCTx | 0 | 0 | — | missing_header_geometry |
| 32 | ST 32L476GDISCOVERY | STM32L476V(C-E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 33 | ST 32L496GDISCOVERY | STM32L496AGI6 | 0 | 0 | — | missing_header_geometry |
| 34 | ST B-G431B-ESC1 Discovery | STM32G431C(6-8-B)Ux | 0 | 0 | — | missing_header_geometry |
| 35 | ST B-L475E-IOT01A Discovery kit | STM32L475V(C-E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 36 | ST B-U585I-IOT02A Discovery | STM32U585AII6Q | 0 | 0 | — | missing_header_geometry |
| 37 | ST DISCO-L072CZ-LRWAN1 | STM32L072C(B-Z)Tx | 0 | 0 | — | missing_header_geometry |
| 38 | ST Discovery F072RB | STM32F072R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 39 | ST STM32C0116-DK Discovery Kit | STM32C011F(4-6)Ux | 0 | 0 | — | missing_header_geometry |
| 40 | ST STM32C0316-DK Discovery Kit | STM32C031C(4-6)Tx | 0 | 0 | — | missing_header_geometry |
| 41 | ST STM32F0308DISCOVERY | STM32F030R8Tx | 0 | 0 | — | missing_header_geometry |
| 42 | ST STM32F0DISCOVERY | STM32F051R8Tx | 0 | 0 | — | missing_header_geometry |
| 43 | ST STM32F3DISCOVERY | STM32F303V(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 44 | ST STM32F4DISCOVERY | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 45 | ST STM32G0316-DISCO | STM32G031J6 | 0 | 0 | — | missing_header_geometry |
| 46 | ST STM32G071B Discovery | STM32G071R(6-8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 47 | ST STM32L073Z-EVAL | STM32L073V(B-Z)Tx | 0 | 0 | — | missing_header_geometry |
| 48 | ST STM32L4+ Discovery kit IoT node | STM32L4S5VITx | 0 | 0 | — | missing_header_geometry |
| 49 | ST STM32LDISCOVERY | STM32L152R(6-8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 50 | ST STM32VLDISCOVERY | STM32F100R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 51 | STEVAL-ASTRA1B | STM32WB5MMGHx | 0 | 73 | — | missing_header_geometry |
| 52 | STEVAL-FCU001V1 Flight controller unit evaluation board | STM32F401C(B-C)Ux | 0 | 0 | — | missing_header_geometry |
| 53 | STEVAL-IDP005V1 | STM32F469A(E-G-I)Yx | 0 | 40 | — | missing_header_geometry |
| 54 | STEVAL-IDP005V2 | STM32F469A(E-G-I)Yx | 0 | 42 | — | missing_header_geometry |
| 55 | STEVAL-MKBOXPRO | STM32U585AIIxQ | 0 | 113 | — | missing_header_geometry |
| 56 | STEVAL-MKSBOX1V1 | STM32L4R9Z(G-I)Jx | 0 | 64 | — | missing_header_geometry |
| 57 | STEVAL-PROTEUS1 | STM32WB5MMGHx | 0 | 87 | — | missing_header_geometry |
| 58 | STEVAL-SMARTAG2 | STM32L4P5C(G-E)Ux | 0 | 39 | — | missing_header_geometry |
| 59 | STEVAL-STWINBX1 | STM32U585AIIxQ | 0 | 114 | — | missing_header_geometry |
| 60 | STEVAL-STWINKT1 | STM32L4R9Z(G-I)Jx | 0 | 108 | — | missing_header_geometry |
| 61 | STEVAL-STWINKT1B | STM32L4R9Z(G-I)Jx | 0 | 109 | — | missing_header_geometry |
| 62 | STM320518-EVAL | STM32F051R8Tx | 0 | 56 | — | missing_header_geometry |
| 63 | STM32072B-EVAL | STM32F072V(8-B)Tx | 0 | 61 | — | missing_header_geometry |
| 64 | STM32091C-EVAL | STM32F091V(B-C)Tx | 0 | 72 | — | missing_header_geometry |
| 65 | STM32100E-EVAL | STM32F100Z(C-D-E)Tx | 0 | 101 | — | missing_header_geometry |
| 66 | STM3210C-EVAL | STM32F107V(B-C)Tx | 0 | 63 | — | missing_header_geometry |
| 67 | STM3210E-EVAL | STM32F103Z(F-G)Tx | 0 | 101 | — | missing_header_geometry |
| 68 | STM3220G-EVAL | STM32F207I(C-E-F-G)Hx | 0 | 142 | — | missing_header_geometry |
| 69 | STM3221G-EVAL | STM32F217I(E-G)Hx | 0 | 142 | — | missing_header_geometry |
| 70 | STM32303C-EVAL | STM32F303V(B-C)Tx | 0 | 72 | — | missing_header_geometry |
| 71 | STM32303E-EVAL | STM32F303V(D-E)Tx | 0 | 71 | — | missing_header_geometry |
| 72 | STM32373C-EVAL | STM32F373V(8-B-C)Tx | 0 | 73 | — | missing_header_geometry |
| 73 | STM3240G-EVAL | STM32F407I(E-G)Hx | 0 | 138 | — | missing_header_geometry |
| 74 | STM3241G-EVAL | STM32F417I(E-G)Hx | 0 | 138 | — | missing_header_geometry |
| 75 | STM32429I-EVAL1 | STM32F429NIHx | 0 | 161 | — | missing_header_geometry |
| 76 | STM32439I-EVAL2 | STM32F439N(G-I)Hx | 0 | 167 | — | missing_header_geometry |
| 77 | STM32446E-EVAL | STM32F446Z(C-E)Tx | 0 | 113 | — | missing_header_geometry |
| 78 | STM32469I-EVAL | STM32F469NIHx | 0 | 147 | — | missing_header_geometry |
| 79 | STM32479I-EVAL | STM32F479N(G-I)Hx | 0 | 147 | — | missing_header_geometry |
| 80 | STM32746G-EVAL2 | STM32F746NGHx | 0 | 166 | — | missing_header_geometry |
| 81 | STM32756G-EVAL2 | STM32F756NGHx | 0 | 166 | — | missing_header_geometry |
| 82 | STM32C0116-DK | STM32C011F(4-6)Ux | 0 | 16 | — | missing_header_geometry |
| 83 | STM32C0316-DK | STM32C031C(4-6)Tx | 0 | 18 | — | missing_header_geometry |
| 84 | STM32F0308-DISCO | STM32F030R8Tx | 0 | 5 | — | missing_header_geometry |
| 85 | STM32F072-EVAL | STM32F072V(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 86 | STM32F072B-DISCO | STM32F072R(8-B)Tx | 0 | 25 | — | missing_header_geometry |
| 87 | STM32F0DISCOVERY | STM32F051R8Tx | 0 | 5 | — | missing_header_geometry |
| 88 | STM32F303C-DISC1 | STM32F303V(B-C)Tx | 0 | 32 | — | missing_header_geometry |
| 89 | STM32F3348-DISCO | STM32F334C(4-6-8)Tx | 0 | 18 | — | missing_header_geometry |
| 90 | STM32F3DISCOVERY | STM32F303V(B-C)Tx | 0 | 30 | — | missing_header_geometry |
| 91 | STM32F4-DISCO-AudioPack | STM32F407V(E-G)Tx | 0 | 43 | — | missing_header_geometry |
| 92 | STM32F401C-DISCO | STM32F401V(B-C)Tx | 0 | 38 | — | missing_header_geometry |
| 93 | STM32F407G-DISC1 | STM32F407V(E-G)Tx | 0 | 35 | — | missing_header_geometry |
| 94 | STM32F411E-DISCO | STM32F411V(C-E)Tx | 0 | 39 | — | missing_header_geometry |
| 95 | STM32F412G-DISCO | STM32F412Z(E-G)Tx | 0 | 81 | — | missing_header_geometry |
| 96 | STM32F413H-DISCO | STM32F413Z(G-H)Tx | 0 | 115 | — | missing_header_geometry |
| 97 | STM32F429I-DISC1 | STM32F429ZITx | 0 | 98 | — | missing_header_geometry |
| 98 | STM32F429I-DISCO | STM32F429ZITx | 0 | 96 | — | missing_header_geometry |
| 99 | STM32F469I-DISCO | STM32F469NIHx | 0 | 121 | — | missing_header_geometry |
| 100 | STM32F723E-DISCO | STM32F723I(C-E)Kx | 0 | 139 | — | missing_header_geometry |
| 101 | STM32F7308-DK | STM32F730I8Kx | 0 | 138 | — | missing_header_geometry |
| 102 | STM32F746G-DISCO | STM32F746NGHx | 0 | 182 | — | missing_header_geometry |
| 103 | STM32F7508-DK | STM32F750N8Hx | 0 | 173 | — | missing_header_geometry |
| 104 | STM32F769I-DISC1 | STM32F769NIHx | 0 | 161 | — | missing_header_geometry |
| 105 | STM32F769I-DISCO | STM32F769NIHx | 0 | 178 | — | missing_header_geometry |
| 106 | STM32F769I-EVAL | STM32F769NIHx | 0 | 166 | — | missing_header_geometry |
| 107 | STM32F779I-EVAL | STM32F779NIHx | 0 | 166 | — | missing_header_geometry |
| 108 | STM32G0316-DISCO | STM32G031J(4-6)Mx | 0 | 2 | — | missing_header_geometry |
| 109 | STM32G071B-DISCO | STM32G071R(6-8-B)Tx | 0 | 38 | — | missing_header_geometry |
| 110 | STM32G081B-EVAL | STM32G081RBTx | 0 | 54 | — | missing_header_geometry |
| 111 | STM32G0C1E-EV | STM32G0C1V(C-E)Tx | 0 | 61 | — | missing_header_geometry |
| 112 | STM32G431CB (32k RAM. 128k Flash) | STM32G431C(6-8-B)Ux | 0 | 0 | — | missing_header_geometry |
| 113 | STM32G474E-EVAL | STM32G474Q(B-C-E)Tx | 0 | 169 | — | missing_header_geometry |
| 114 | STM32G484E-EVAL | STM32G484QETx | 0 | 109 | — | missing_header_geometry |
| 115 | STM32H573I-DK | STM32H573IIKxQ | 0 | 138 | — | missing_header_geometry |
| 116 | STM32H5F5J-DK | STM32H5F5LJHxQ | 0 | 130 | — | missing_header_geometry |
| 117 | STM32H735G-DK | STM32H735IGKx | 0 | 136 | — | missing_header_geometry |
| 118 | STM32H735G-DK Discovery kit | STM32H735IGTx | 0 | 0 | — | missing_header_geometry |
| 119 | STM32H743I-DISCO | STM32H743XIHx | 0 | 169 | — | missing_header_geometry |
| 120 | STM32H743I-EVAL | STM32H743XIHx | 0 | 166 | — | missing_header_geometry |
| 121 | STM32H745I-DISCO | STM32H745XIHx | 0 | 130 | — | missing_header_geometry |
| 122 | STM32H747I-DISC1 | STM32H747XIHx | 0 | 172 | — | missing_header_geometry |
| 123 | STM32H747I-DISCO | STM32H747XIHx | 0 | 161 | — | missing_header_geometry |
| 124 | STM32H747I-EVAL | STM32H747XIHx | 0 | 144 | — | missing_header_geometry |
| 125 | STM32H750B-DK | STM32H750XBHx | 0 | 150 | — | missing_header_geometry |
| 126 | STM32H753I-EVAL | STM32H753XIHx | 0 | 166 | — | missing_header_geometry |
| 127 | STM32H757I-EVAL | STM32H757XIHx | 0 | 144 | — | missing_header_geometry |
| 128 | STM32H7B3I-DK | STM32H7B3LIHxQ | 0 | 118 | — | missing_header_geometry |
| 129 | STM32H7B3I-EVAL | STM32H7B3LIHxQ | 0 | 135 | — | missing_header_geometry |
| 130 | STM32H7S78-DK | STM32H7S7L8HxH | 0 | 134 | — | missing_header_geometry |
| 131 | STM32L-DISCOVERY | STM32L152R(6-8-B)Tx | 0 | 44 | — | missing_header_geometry |
| 132 | STM32L0538-DISCO | STM32L053C(6-8)Tx | 0 | 33 | — | missing_header_geometry |
| 133 | STM32L073Z-EVAL | STM32L073V(B-Z)Tx | 0 | 44 | — | missing_header_geometry |
| 134 | STM32L100C-DISCO | STM32L100RCTx | 0 | 11 | — | missing_header_geometry |
| 135 | STM32L152C-DISCO | STM32L152RCTx | 0 | 44 | — | missing_header_geometry |
| 136 | STM32L152D-EVAL | STM32L152ZDTx | 0 | 108 | — | missing_header_geometry |
| 137 | STM32L476G-DISCO | STM32L476V(C-E-G)Tx | 0 | 83 | — | missing_header_geometry |
| 138 | STM32L476G-EVAL | STM32L476Z(E-G)Tx | 0 | 108 | — | missing_header_geometry |
| 139 | STM32L496G-DISCO | STM32L496A(E-G)Ix | 0 | 131 | — | missing_header_geometry |
| 140 | STM32L4P5G-DK | STM32L4P5AGIxP | 0 | 119 | — | missing_header_geometry |
| 141 | STM32L4R9I-DISCO | STM32L4R9A(G-I)Ix | 0 | 128 | — | missing_header_geometry |
| 142 | STM32L4R9I-EVAL | STM32L4R9A(G-I)Ix | 0 | 136 | — | missing_header_geometry |
| 143 | STM32L552E-EV | STM32L552Z(C-E)TxQ | 0 | 118 | — | missing_header_geometry |
| 144 | STM32L562E-DK | STM32L562QEIxQ | 0 | 93 | — | missing_header_geometry |
| 145 | STM32MP135F-DK | STM32MP135FAFx | 0 | 182 | — | missing_header_geometry |
| 146 | STM32MP157D-DK1 | STM32MP157DACx | 0 | 171 | — | missing_header_geometry |
| 147 | STM32MP157D-EV1 | STM32MP157DAAx | 0 | 228 | — | missing_header_geometry |
| 148 | STM32MP157F-DK2 | STM32MP157FACx | 0 | 162 | — | missing_header_geometry |
| 149 | STM32MP157F-EV1 | STM32MP157FAAx | 0 | 229 | — | missing_header_geometry |
| 150 | STM32MP215F-DK | STM32MP215FANx | 0 | 159 | — | missing_header_geometry |
| 151 | STM32MP257F-DK | STM32MP257FAKx | 0 | 207 | — | missing_header_geometry |
| 152 | STM32MP257F-EV1 | STM32MP257FAIx | 0 | 241 | — | missing_header_geometry |
| 153 | STM32N6570-DK | STM32N657X0HxQ | 0 | 143 | — | missing_header_geometry |
| 154 | STM32U083C-DK | STM32U083MCTx | 0 | 50 | — | missing_header_geometry |
| 155 | STM32U366E-DK | STM32U366VETxQ | 0 | 51 | — | missing_header_geometry |
| 156 | STM32U3A6H-DK | STM32U3A6QHIxQ | 0 | 61 | — | missing_header_geometry |
| 157 | STM32U575I-EV | STM32U575AIIxQ | 0 | 130 | — | missing_header_geometry |
| 158 | STM32U5A9J-DK | STM32U5A9NJHxQ | 0 | 80 | — | missing_header_geometry |
| 159 | STM32U5G9J-DK1 | STM32U5G9NJHxQ | 0 | 79 | — | missing_header_geometry |
| 160 | STM32U5G9J-DK2 | STM32U5G9ZJTxQ | 0 | 69 | — | missing_header_geometry |
| 161 | STM32VLDISCOVERY | STM32F100R(8-B)Tx | 0 | 9 | — | missing_header_geometry |
| 162 | STM32WB5MM-DK | STM32WB5MMGHx | 0 | 87 | — | missing_header_geometry |
| 163 | STM32WBA55G-DK1 | STM32WBA55CGUx | 0 | 33 | — | missing_header_geometry |
| 164 | STM32WBA65I-DK1 | STM32WBA65RIVx | 0 | 40 | — | missing_header_geometry |
| 165 | STM32WL43E-DK | STM32WL43REVx | 0 | 30 | — | missing_header_geometry |

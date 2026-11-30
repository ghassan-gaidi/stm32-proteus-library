# Proteus batch 4 — packaging manifest

Boards: **169**

| Status | Boards | Meaning |
|---|---|---|
| ready_for_gui | 0 | header pins + physical outline available |
| missing_header_geometry | 169 | MCU used pins only; headers must be added in the GUI |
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
| 1 | 1Bitsy | STM32F415RGTx | 0 | 0 | — | missing_header_geometry |
| 2 | 3D Printer control board | STM32F446R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 3 | 3D printer controller | STM32F765V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 4 | 3D Printer Controller | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 5 | 96Boards Argonkey (STEVAL-MKI187V1) | STM32F412C(E-G)Ux | 0 | 0 | — | missing_header_geometry |
| 6 | 96Boards B96B-F446VE | STM32F446V(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 7 | 96Boards Neonkey | STM32F411C(C-E)Ux | 0 | 0 | — | missing_header_geometry |
| 8 | 96Boards Neonkey | STM32F427V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 9 | ACSIP S76S | STM32L073R(B-Z)Tx | 0 | 0 | — | missing_header_geometry |
| 10 | Adafruit Feather STM32F405 | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 11 | AfroFlight Rev5 (8MHz) | STM32F103C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 12 | Arduino Giga R1 (M4 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 13 | Arduino Giga R1 (M7 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 14 | Arduino Nicla Vision | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 15 | Arduino Nicla Vision (M4 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 16 | Arduino Opta | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 17 | Arduino Opta (M4 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 18 | Arduino Portenta H7 (M4 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 19 | Arduino Portenta H7 (M7 core) | STM32H747XIH6 | 0 | 0 | — | missing_header_geometry |
| 20 | Armstrap Eagle 1024 | STM32F417V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 21 | Armstrap Eagle 2048 | STM32F427V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 22 | Armstrap Eagle 512 | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 23 | B-WB1M-WPAN1 | STM32WB1MMCHx | 0 | 24 | — | missing_header_geometry |
| 24 | B-WBA5M-WPAN | STM32WBA5MMGHx | 0 | 21 | — | missing_header_geometry |
| 25 | B-WBA6M-WPAN | STM32WBA6MOIHx | 0 | 32 | — | missing_header_geometry |
| 26 | B-WL5M-SUBG1 | STM32WL5MOCHx | 0 | 21 | — | missing_header_geometry |
| 27 | Big Tree Tech EBB42 V1.1 | STM32G0B1R(B-C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 28 | Blues Cygnet | STM32L433C(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 29 | Blues Swan R5 | STM32L4R5Z(G-I)Yx | 0 | 0 | — | missing_header_geometry |
| 30 | BluesWireless Swan R5 | STM32L4R5Z(G-I)Yx | 0 | 0 | — | missing_header_geometry |
| 31 | Cicada-L082CZ | STM32L082CZYx | 0 | 0 | — | missing_header_geometry |
| 32 | Cricket-L082CZ | STM32L082CZYx | 0 | 0 | — | missing_header_geometry |
| 33 | Demo F030F4 | STM32F030F4Px | 0 | 0 | — | missing_header_geometry |
| 34 | DevEBox H743VITX | STM32H743VITx | 0 | 0 | — | missing_header_geometry |
| 35 | DevEBox H750VBTX | STM32H750VBTx | 0 | 0 | — | missing_header_geometry |
| 36 | Ebyte E77 Dev Board | STM32WLE5CCUx | 0 | 0 | — | missing_header_geometry |
| 37 | Econode-L082CZ | STM32L082CZYx | 0 | 0 | — | missing_header_geometry |
| 38 | Electrosmith Daisy | STM32H750IBTx | 0 | 0 | — | missing_header_geometry |
| 39 | Electrosmith Daisy Patch SM | STM32H750IBTx | 0 | 0 | — | missing_header_geometry |
| 40 | Electrosmith Daisy Petal SM | STM32H750IBTx | 0 | 0 | — | missing_header_geometry |
| 41 | Elektor LoRa Node Core F072C8 (128 kB) | STM32F072C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 42 | Elektor LoRa Node Core F072C8 (64 kB) | STM32F072C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 43 | Espotel LoRa Module | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 44 | F407VG | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 45 | FK407M1 | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 46 | FYSETC S6 | STM32F446V(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 47 | Gnat-L082CZ | STM32L082CZYx | 0 | 0 | — | missing_header_geometry |
| 48 | Grasshopper-L082CZ | STM32L082CZYx | 0 | 0 | — | missing_header_geometry |
| 49 | L476DMW1K | STM32L476V(C-E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 50 | Leafony Systems AP03 | STM32L452R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 51 | LilyGo T3-STM32 | STM32WLE5CCUx | 0 | 0 | — | missing_header_geometry |
| 52 | M200 V2 | STM32F070CBTx | 0 | 0 | — | missing_header_geometry |
| 53 | M300 | STM32F070CBTx | 0 | 0 | — | missing_header_geometry |
| 54 | Malyan M200 V1 | STM32F103C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 55 | Mbed Connect Cloud | STM32F439Z(G-I)Yx | 0 | 0 | — | missing_header_geometry |
| 56 | Microduino Core STM32 to Flash | STM32F103C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 57 | Microsoft Azure IoT Development Kit (MXChip AZ3166) | STM32F412Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 58 | MKR Sharky | STM32WB55CGUx | 0 | 0 | — | missing_header_geometry |
| 59 | MTS Dragonfly | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 60 | MultiTech mDot | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 61 | MultiTech mDot F411 | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 62 | MultiTech xDot | STM32L151CCUx | 0 | 0 | — | missing_header_geometry |
| 63 | N2+ | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 64 | NAMote72 | STM32L152RCTx | 0 | 0 | — | missing_header_geometry |
| 65 | Piconomix PX-HER0 | STM32L072R(B-Z)Tx | 0 | 0 | — | missing_header_geometry |
| 66 | PrntrBoard V2 | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 67 | PYBStick 26 Pro | STM32F412R(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 68 | PYBStick Lite 26 | STM32F401C(D-E)Ux | 0 | 0 | — | missing_header_geometry |
| 69 | PYBStick Standard 26 | STM32F411C(C-E)Ux | 0 | 0 | — | missing_header_geometry |
| 70 | PYBSTICK26 Duino | STM32F072R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 71 | RAK811 LoRa Tracker | STM32L151R(6-8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 72 | RAK811 LoRa Tracker | STM32L151R(6-8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 73 | RushUp Cloud-JAM | STM32F401R(D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 74 | RushUp Cloud-JAM L4 | STM32L476R(C-E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 75 | RYMCU Nebula Pi F103VE (64k RAM. 512k Flash) | STM32F103V(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 76 | RYMCU STM32F407VE (192k RAM. 512k Flash) | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 77 | sakura.io Evaluation Board | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 78 | Seeed Arch Max | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 79 | Seeed Wio 3G | STM32F439V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 80 | SeeedStudio LoRa E5 Dev Board | STM32WLE5JC | 0 | 0 | — | missing_header_geometry |
| 81 | SeeedStudio LoRa-E5 mini | STM32WLE5JC | 0 | 0 | — | missing_header_geometry |
| 82 | Sigma IC AGAFIA SG0 | STM32G071R(6-8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 83 | SparkFun MicroMod STM32F405 | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 84 | Sparky V1 F303 | STM32F303C(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 85 | ST Sensor Node | STM32L476J(E-G)Yx | 0 | 0 | — | missing_header_geometry |
| 86 | STM32F103C4 (6k RAM. 16k Flash) | STM32F103C(4-6)Tx | 0 | 0 | — | missing_header_geometry |
| 87 | STM32F103C6 (10k RAM. 32k Flash) | STM32F103C(4-6)Tx | 0 | 0 | — | missing_header_geometry |
| 88 | STM32F103C8 (20k RAM. 64k Flash) | STM32F103C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 89 | STM32F103CB (20k RAM. 128k Flash) | STM32F103C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 90 | STM32F103R4 (6k RAM. 16k Flash) | STM32F103R(4-6)Tx | 0 | 0 | — | missing_header_geometry |
| 91 | STM32F103R6 (10k RAM. 32k Flash) | STM32F103R(4-6)Tx | 0 | 0 | — | missing_header_geometry |
| 92 | STM32F103R8 (20k RAM. 64 Flash) | STM32F103R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 93 | STM32F103RB (20k RAM. 128k Flash) | STM32F103R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 94 | STM32F103RC (48k RAM. 256k Flash) | STM32F103R(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 95 | STM32F103RD (64k RAM. 384k Flash) | STM32F103R(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 96 | STM32F103RE (64k RAM. 512k Flash) | STM32F103R(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 97 | STM32F103RF (96k RAM. 768k Flash) | STM32F103R(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 98 | STM32F103RG (96k RAM. 1024k Flash) | STM32F103R(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 99 | STM32F103T4 (6k RAM. 16k Flash) | STM32F103T(4-6)Ux | 0 | 0 | — | missing_header_geometry |
| 100 | STM32F103T6 (10k RAM. 32k Flash) | STM32F103T(4-6)Ux | 0 | 0 | — | missing_header_geometry |
| 101 | STM32F103T8 (20k RAM. 64k Flash) | STM32F103T(8-B)Ux | 0 | 0 | — | missing_header_geometry |
| 102 | STM32F103TB (20k RAM. 128k Flash) | STM32F103T(8-B)Ux | 0 | 0 | — | missing_header_geometry |
| 103 | STM32F103V8 (20k RAM. 64k Flash) | STM32F103V(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 104 | STM32F103VB (20k RAM. 128k Flash) | STM32F103V(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 105 | STM32F103VC (48k RAM. 256k Flash) | STM32F103V(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 106 | STM32F103VD (64k RAM. 384k Flash) | STM32F103V(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 107 | STM32F103VE (64k RAM. 512k Flash) | STM32F103V(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 108 | STM32F103VF (96k RAM. 768k Flash) | STM32F103V(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 109 | STM32F103VG (96k RAM. 1024k Flash) | STM32F103V(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 110 | STM32F103ZC (48k RAM. 256k Flash) | STM32F103Z(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 111 | STM32F103ZD (64k RAM. 384k Flash) | STM32F103Z(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 112 | STM32F103ZE (64k RAM. 512k Flash) | STM32F103Z(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 113 | STM32F103ZF (96k RAM. 768k Flash) | STM32F103Z(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 114 | STM32F103ZG (96k RAM. 1024k Flash) | STM32F103Z(F-G)Tx | 0 | 0 | — | missing_header_geometry |
| 115 | STM32F303CB (32k RAM. 128k Flash) | STM32F303C(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 116 | STM32F373RC (32k RAM. 256k Flash) | STM32F373R(8-B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 117 | STM32F401CB (64k RAM. 128k Flash) | STM32F401C(B-C)Ux | 0 | 0 | — | missing_header_geometry |
| 118 | STM32F401CC (64k RAM. 256k Flash) | STM32F401C(B-C)Ux | 0 | 0 | — | missing_header_geometry |
| 119 | STM32F401CD (96k RAM. 384k Flash) | STM32F401C(D-E)Ux | 0 | 0 | — | missing_header_geometry |
| 120 | STM32F401CE (96k RAM. 512k Flash) | STM32F401C(D-E)Ux | 0 | 0 | — | missing_header_geometry |
| 121 | STM32F401RB (64k RAM. 128k Flash) | STM32F401R(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 122 | STM32F401RC (64k RAM. 256k Flash) | STM32F401R(B-C)Tx | 0 | 0 | — | missing_header_geometry |
| 123 | STM32F401RD (96k RAM. 384k Flash) | STM32F401R(D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 124 | STM32F401RE (96k RAM. 512k Flash) | STM32F401R(D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 125 | STM32F405RG (128k RAM. 1024k Flash) | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 126 | STM32F407IG (192k RAM. 1024k Flash) | STM32F407I(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 127 | STM32F407VE (192k RAM. 512k Flash) | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 128 | STM32F407VG (128k RAM. 1024k Flash) | STM32F407V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 129 | STM32F410C8 (32k RAM. 64k Flash) | STM32F410C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 130 | STM32F410CB (32k RAM. 128k Flash) | STM32F410C(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 131 | STM32F410R8 (32k RAM. 64k Flash) | STM32F410R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 132 | STM32F410RB (32k RAM. 128k Flash) | STM32F410R(8-B)Tx | 0 | 0 | — | missing_header_geometry |
| 133 | STM32F411CC (128k RAM. 256k Flash) | STM32F411C(C-E)Ux | 0 | 0 | — | missing_header_geometry |
| 134 | STM32F411CE (128k RAM. 512k Flash) | STM32F411C(C-E)Ux | 0 | 0 | — | missing_header_geometry |
| 135 | STM32F411RC (128k RAM. 256k Flash) | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 136 | STM32F411RE (128k RAM. 512k Flash) | STM32F411R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 137 | STM32F412CE (256k RAM. 512k Flash) | STM32F412C(E-G)Ux | 0 | 0 | — | missing_header_geometry |
| 138 | STM32F412CG (256k RAM. 1024k Flash) | STM32F412C(E-G)Ux | 0 | 0 | — | missing_header_geometry |
| 139 | STM32F412RE (256k RAM. 512k Flash) | STM32F412R(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 140 | STM32F412RG (256k RAM. 1024k Flash) | STM32F412R(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 141 | STM32F413CG (320k RAM. 1024k Flash) | STM32F413C(G-H)Ux | 0 | 0 | — | missing_header_geometry |
| 142 | STM32F413CH (320k RAM. 1536k Flash) | STM32F413C(G-H)Ux | 0 | 0 | — | missing_header_geometry |
| 143 | STM32F413RG (320k RAM. 1024k Flash) | STM32F413R(G-H)Tx | 0 | 0 | — | missing_header_geometry |
| 144 | STM32F413RH (320k RAM. 1536k Flash) | STM32F413R(G-H)Tx | 0 | 0 | — | missing_header_geometry |
| 145 | STM32F415RG (128k RAM. 1024k Flash) | STM32F415RGTx | 0 | 0 | — | missing_header_geometry |
| 146 | STM32F417VE (128k RAM. 512k Flash) | STM32F417V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 147 | STM32F417VG (128k RAM. 1024k Flash) | STM32F417V(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 148 | STM32F423CH (320k RAM. 1536k Flash) | STM32F423CHUx | 0 | 0 | — | missing_header_geometry |
| 149 | STM32F423RH (320k RAM. 1536k Flash) | STM32F423RHTx | 0 | 0 | — | missing_header_geometry |
| 150 | STM32F446RC (128k RAM. 256k Flash) | STM32F446R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 151 | STM32F446RE (128k RAM. 512k Flash) | STM32F446R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 152 | STM32F4Stamp F405 | STM32F405RGTx | 0 | 0 | — | missing_header_geometry |
| 153 | STM32H750VBT6 (1024k RAM. 128k Flash) | STM32H750VBTx | 0 | 0 | — | missing_header_geometry |
| 154 | STorM32 BGC v1.31 RC | STM32F103R(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 155 | ThunderPack v1.0 | STM32L072K(B-Z)Tx | 0 | 0 | — | missing_header_geometry |
| 156 | ThunderPack v1.1+ | STM32F411C(C-E)Ux | 0 | 0 | — | missing_header_geometry |
| 157 | Tiny STM103T | STM32F103T(8-B)Ux | 0 | 0 | — | missing_header_geometry |
| 158 | u-blox C030-N211 IoT Starter Kit | STM32F437V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 159 | u-blox C030-R410M IoT | STM32F437V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 160 | u-blox C030-U201 IoT Starter Kit | STM32F437V(G-I)Tx | 0 | 0 | — | missing_header_geometry |
| 161 | u-blox EVK-ODIN-W2 | STM32F439Z(G-I)Yx | 0 | 0 | — | missing_header_geometry |
| 162 | u-blox ODIN-W2 | STM32F439Z(G-I)Yx | 0 | 0 | — | missing_header_geometry |
| 163 | VAkE v1.0 | STM32F446R(C-E)Tx | 0 | 0 | — | missing_header_geometry |
| 164 | VCCGND F103ZET6 Mini | STM32F103Z(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 165 | VCCGND F407ZGT6 Mini | STM32F407Z(E-G)Tx | 0 | 0 | — | missing_header_geometry |
| 166 | Waveshare Open103Z | STM32F103Z(C-D-E)Tx | 0 | 0 | — | missing_header_geometry |
| 167 | WE Oceanus-I EV | STM32WLE5CCUx | 0 | 0 | — | missing_header_geometry |
| 168 | WE Oceanus-I Module | STM32WLE5CCUx | 0 | 0 | — | missing_header_geometry |
| 169 | Wraith V1 ESC | STM32F051K6Tx | 0 | 0 | — | missing_header_geometry |

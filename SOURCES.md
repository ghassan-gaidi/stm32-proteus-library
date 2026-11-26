# Sources

All rebuild inputs are pinned by commit. `sources.json` is the machine-readable
copy used by `scripts/fetch.sh` and by provenance recorded in canonical output.
Research clones live outside the repository (default
`~/stm32-proteus-research/resources`); they are symlinked into `data/raw/`.
`resources/` and `data/raw/` are never committed.

| Repo | URL | Commit | License |
|---|---|---|---|
| STM32_open_pin_data | https://github.com/STMicroelectronics/STM32_open_pin_data | 45c04599e2e0a788c5ed9b6218dc5a28a36041f7 | BSD-3-Clause |
| stm32-data-generated | https://github.com/embassy-rs/stm32-data-generated | 02d8160e81533c4f627497fcd02e616aa637b59d | none stated (inherits stm32-data) |
| platform-ststm32 | https://github.com/platformio/platform-ststm32 | c419cfe0d69d7a7bbd43ccdfbc94beaf92d0270f | Apache-2.0 |
| Arduino_Core_STM32 | https://github.com/stm32duino/Arduino_Core_STM32 | 0bac153da08281138042177087090a120abcc971 | BSD-3-Clause (per-file) |
| Kicad-STM32 (piit79) | https://github.com/piit79/Kicad-STM32 | a6735f09fd0b003810c872f5f54c5c9e6135c137 | none stated |
| kicad-footprints | https://gitlab.com/kicad/libraries/kicad-footprints | 99c3ec924043f946957f50630b653cc6698d877a | CC-BY-SA-4.0 |
| kicad-symbols | https://gitlab.com/kicad/libraries/kicad-symbols | eaf473e70f034e0b6dd369d213b8aab9687d7d8b | CC-BY-SA-4.0 |

Updating a source: bump the commit in `sources.json` (and this table), run
`bash scripts/rebuild.sh`, and review `data/canonical/conflicts.csv` plus
`gen/summary.md` before committing generated output.

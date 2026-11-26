# Tooling (verified 2026-11-26)

| Tool | Version / path | Required |
|---|---|---|
| Python | 3.12.3 | yes |
| jsonschema | 4.10.3 (falls back to internal validator if absent) | optional |
| wine | wine-11.0 (Ubuntu repack) | Phase 4 only |
| Proteus | 8.17, `/opt/proteus/BIN/PDS.EXE` | Phase 4 only |
| kicad-cli | not installed | optional (symbol/footprint smoke checks use text inspection) |
| make | present | optional wrapper for `scripts/rebuild.sh` |
| git | present | required by `scripts/fetch.sh` |

The pipeline itself is pure Python standard library. It never launches Proteus,
wine, or KiCad, never reads `.LIB`/`.IDX`, and never writes outside the repo
except the pinned source clones/symlinks under `data/raw/`.

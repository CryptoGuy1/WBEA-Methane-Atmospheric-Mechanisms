# APR consolidation: integration branch report

**Branch:** `integration/apr-consolidation`, created from `main` (`423ff7f`). **Not merged into `main`.**

## Integrated (dependency order)

| Step | Source branch and head | Brings in | Conflicts |
|---|---|---|---|
| 1 | `research/e15-h2-matched-pair-comparability` @ `1788301` | E14 (contained, @ `7c4b53a`) and E15 | none |
| 2 | `publication/supplementary-assets` @ `c9553d1` | Supplementary figures, tables and manifests (revision 2); evidence audit (`publication/supplement-evidence-audit` @ `9cc8672`, contained); graphical abstract; Figure 3 | none (`main`'s README and MIT licence kept) |
| 3 | `manuscript/section2-figures-tables` @ `b61ffbf` | main-text figures, tables and scripts; targeted `.gitignore` exceptions | none; archived `audit/manuscript_tables/` kept in place (the class files are added as copies in `manuscript/latex_check/`) |
| 4 | `research/e16-ventilation` @ `592d011` | E16 | `tests/test_seal.py` (E15 vs E16 exemption) |
| 5 | `research/e17-stability-directional` @ `2355b7f` | E17, final E16-E17 audit | `tests/test_seal.py` (E15/E16 vs E17 exemption) |

**Already in `main` (nothing to integrate):** E12 (`0ebdff7`), E13 (`a0f4e9f`) and `audit/final-experimental-audit` (`7c83767`).

## Conflict resolution
Both conflicts were on the same line of `tests/test_seal.py`. They were resolved by keeping **each** authorised path-specific exemption (E13, E15, E16, E17) as its own `rel.startswith(...)` clause. The file's complete diff against `main` is those exemption lines only. The E08 loader guards (`src/wbea/io.py`) are unchanged against `protocol-freeze`, and `SEALED_DATA_POLICY.md` is unchanged.

## Superseded material
Kept and identified in `CANONICAL_ASSETS.md`: the Figure 3 schematic and earlier framework figures, graphical abstract v1, the earlier supplement-audit stage, the E14 v1 report, and the outdated statements about WBEA codes.

## Verification
- **Frozen records:** tags unchanged (`protocol-freeze` -> `2b7c79e`; `e08-confirmation` -> `4c011a8`; 30 tags). Frozen code, configuration and protocol: 0 changed lines. E08 registered outputs: 0 changed lines.
- **Results:** E14, E15, E16 and E17 results are identical to their result commits (`7c4b53a`, `1788301`, `9fa6d77`, `d2ff887`). No other experiment changed.
- **Figures:** regenerating all E16/E17 figures reproduces the committed PDF, SVG and PNG files byte for byte.
- **Hygiene:** no data-like files, token strings or methane-concentration columns are committed.
- **Combined regression suite** (restored, checksum-verified data): **86 passed** (core 39; E12 7; E13 6; E14 8; E15 10; E16 8; E17 8).

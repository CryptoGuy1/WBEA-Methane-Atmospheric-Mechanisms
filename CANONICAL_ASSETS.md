# Canonical and superseded assets

Superseded items are **kept** for provenance, not deleted. Cite and reuse only the canonical versions.

| Asset | Canonical | Superseded (archived) |
|---|---|---|
| Methods workflow figure (Figure 3) | `publication/fig03_methods/fig03_flowchart.*` (`make_fig03_flowchart.py`; verification in `FIG03_VERIFICATION.md`) | `publication/fig03_methods/fig03_methods_schematic.*`; `manuscript/figures/section3/fig03_framework.*` and its `archive_v1/`, `archive_v2/` |
| Graphical abstract | `publication/graphical_abstract/graphical_abstract_v2.*` | `publication/graphical_abstract/graphical_abstract.*` (v1) |
| Supplementary figures, tables and manifests | `publication/supplementary/` (revision 2: `figures/`, `tables/`, `*_manifest.csv`, `PUBLICATION_ASSET_QA.md`) | `publication/supplement_audit/` (earlier evidence-audit stage; its manifests were regenerated in `publication/supplementary/`) |
| Main-text figures, Sections 2 and 4 | `manuscript/figures/section2/`, `manuscript/figures/section4/` | none |
| E14 report | `experiments/E14_h2_empirical_yearswap_null/REPORT.md` | `REPORT_v1_superseded.md` |
| E16 results report | `experiments/E16_ventilation/REPORT.md` (corrected wording; numbers unchanged) | none in the repository |
| E17 results report | `experiments/E17_stability_directional/REPORT.md` (corrected wording; numbers unchanged) | the earlier wording in the git history at `fe25dbc` |
| E16 and E17 figures | `experiments/E16_ventilation/figures/`, `experiments/E17_stability_directional/figures/` (PDF, SVG, 600 dpi PNG; byte-reproducible from `plot_e16.py` and `plot_e17.py`) | earlier layouts in the git history |
| Final E16-E17 audit | `reviews/FINAL_AUDIT_E16_E17.md` | none |

## Superseded statements about WBEA data codes
These records describe the meanings of the WBEA codes as unconfirmed:
- `experiments/E02_data_quality/REPORT.md` (line 27) and the figure footnote in `run_e02.py` (line 118);
- `publication/supplement_audit/FIGURE_QA_REPORT.md` (line 23) and `REPRODUCIBILITY_GAPS.md` (line 35).

They are superseded by `metadata/WBEA_official_code_verification.md` and `metadata/flag_dictionary.csv` (decisions D-66/D-67; RB-11 resolved for Z and C). The archived records are not edited.

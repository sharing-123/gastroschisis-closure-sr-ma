<p align="center">
  <img src="assets/banner.webp" width="100%" alt="Rotating three dimensional abdominal wall mesh with a silo and 42 orbiting study markers">
</p>

<h1 align="center">Gastroschisis closure strategies</h1>

<p align="center">
  Silo-based delayed closure and sutureless closure compared with fascial closure in neonates with gastroschisis:<br>
  <b>a systematic review and meta-analysis</b><br>
  Vita Indriasari, Karina Zulkarnain Balia, Rizki Diposarosa, Dikki Drajat Kusmayadi, Emiliana Lia<br>
  Department of Pediatric Surgery, Faculty of Medicine, Universitas Padjadjaran
</p>

<p align="center">
  <img src="https://img.shields.io/badge/PROSPERO-CRD420261519114-1f3a5f?style=flat-square" alt="PROSPERO registration">
  <img src="https://img.shields.io/badge/reporting-PRISMA%202020%20%2B%20PRISMA--S-1f3a5f?style=flat-square" alt="Reporting">
  <img src="https://img.shields.io/badge/certainty-GRADE-1f3a5f?style=flat-square" alt="GRADE">
  <img src="https://img.shields.io/badge/R-4.6-1f3a5f?style=flat-square" alt="R 4.6">
  <img src="https://img.shields.io/badge/code-MIT-1f3a5f?style=flat-square" alt="MIT">
  <img src="https://img.shields.io/badge/data-CC%20BY%204.0-1f3a5f?style=flat-square" alt="CC BY 4.0">
</p>

**OSF registration:** https://doi.org/10.17605/OSF.IO/WB3F4

**Website:** https://sharing-123.github.io/gastroschisis-closure-sr-ma/

**Version 2.0.1.** Data, analysis code, figures and supplementary files for the systematic review. Seven reports were added in version 2.0.0 after eligibility was reassessed, so results for sepsis, mortality and hernia after delayed closure differ from version 1.0.0. Version 2.0.1 corrects the decision labels and notes of several reports, the PRISMA-S checklist and the registration status. No pooled result changed.

## Main findings (comparison with fascial closure)

| Strategy | Outcome | Studies | Effect (95% CI) | Certainty |
|---|---|---|---|---|
| Delayed silo closure | Length of hospital stay (days) | 19 (2 RCT, 17 NRS) | 6.6 (1.7 to 11.5) | Very low |
| Delayed silo closure | Ventilator days | 16 (2 RCT, 14 NRS) | 2.9 (0.1 to 5.6) | Very low |
| Delayed silo closure | Time to full enteral feeds (days) | 10 (1 RCT, 9 NRS) | 2.6 (-4.6 to 9.9) | Very low |
| Delayed silo closure | Parenteral nutrition (days) | 11 (1 RCT, 10 NRS) | 7.0 (2.7 to 11.3) | Very low |
| Delayed silo closure | Sepsis / bloodstream infection (RR) | 11 (1 RCT, 10 NRS) | 1.02 (0.82 to 1.26) | Low |
| Delayed silo closure | Mortality (RR) | 10 (0 RCT, 10 NRS) | 1.27 (0.78 to 2.09) | Low |
| Delayed silo closure | Ventral / umbilical hernia (RR) | 4 (1 RCT, 3 NRS) | 0.65 (0.28 to 1.49) | Very low |
| Delayed silo closure | Necrotizing enterocolitis (RR) | 7 (1 RCT, 6 NRS) | 0.90 (0.57 to 1.41) | Low |
| Sutureless closure | Length of hospital stay (days) | 8 (1 RCT, 7 NRS) | 1.4 (-6.2 to 8.9) | Very low |
| Sutureless closure | Ventilator days | 5 (1 RCT, 4 NRS) | -1.5 (-2.4 to -0.5) | Low |
| Sutureless closure | Time to full enteral feeds (days) | 6 (1 RCT, 5 NRS) | 0.4 (-6.8 to 7.5) | Very low |
| Sutureless closure | Parenteral nutrition (days) | 4 (0 RCT, 4 NRS) | 0.9 (-5.2 to 7.0) | Very low |
| Sutureless closure | Sepsis / bloodstream infection (RR) | 5 (1 RCT, 4 NRS) | 1.25 (0.43 to 3.61) | Very low |
| Sutureless closure | Ventral / umbilical hernia (RR) | 2 (0 RCT, 2 NRS) | 3.11 (0.34 to 28.18) | Very low |

Delayed closure after a silo was associated with longer stay, ventilation and parenteral nutrition. Risk of bias was serious in 34 of 35 non-randomized studies, mainly from confounding by indication, so these results alone should not decide whether a silo is used. Sutureless closure may shorten ventilation, with no clear difference in stay.

## Evidence at a glance

<p align="center">
  <img src="analysis/figures/Figure_1.png" width="80%" alt="PRISMA 2020 flow diagram">
</p>

<p align="center">
  <img src="analysis/figures/Figure_3.png" width="48%" alt="Forest plot of length of stay, delayed closure versus fascial closure">
  <img src="analysis/figures/Figure_4.png" width="48%" alt="Harvest plot, delayed closure versus fascial closure">
</p>

## Method in brief

| Step | What was done |
|---|---|
| Search | PubMed, Scopus, Cochrane Library, EBSCOhost (MEDLINE with Full Text), Europe PMC, ClinicalTrials.gov and ten hand-searched journals |
| Records | 9108 database and 50 register records, 38 hand-searched records, 49 studies included, 38 with arm-level data, 11 in a narrative synthesis |
| Model | Pairwise random-effects meta-analysis (REML, Hartung-Knapp intervals, prediction intervals), with network and multilevel models as checks |
| Medians | Box-Cox conversion (seed 20261123), Wan formulas as sensitivity |
| Bias | ROBINS-I and RoB 2 |
| Certainty | GRADE |

## Repository map

| Folder | Contents |
|---|---|
| `data/` | Arm-level extraction, per-report decisions, reference records |
| `analysis/` | Pooled results, GRADE and ROBINS-I tables, fitted models, figures as vector PDF and PNG |
| `scripts/` | R and Python code for the analysis and figures |
| `search/` | Boolean strings and journal scans |
| `supplementary/` | Additional files 1 to 5 |
| `site/`, `docs/` | Website source and build |

Full-text PDFs are not included because of publisher copyright.

## Reproduce

Run from the repository root.

```powershell
Rscript scripts/run_analysis.R
Rscript scripts/run_grade.R
Rscript scripts/sensitivity_mortality.R
Rscript scripts/sensitivity_skin.R
Rscript scripts/fig.R
```

R packages: meta, metafor, netmeta, estmeansd, gt. `data/arms.csv` already contains every study, and `data/arms_skin.csv` holds the sensitivity-only comparison, so the `add_studies` scripts are kept only as a record of extraction.

## Cite

See `CITATION.cff`. All versions on Zenodo: https://doi.org/10.5281/zenodo.24486542

## Credits

Banner anatomy: Ecorche (BodyParts3D, Z-Anatomy), CC BY-SA 4.0. See `assets/NOTICE.md`.

## License

Code under MIT. Data and text under CC BY 4.0. See `LICENSE`.

# Data dictionary

Both distributed datasets are UTF-8 CSVs with a unique `(iso3, year)` key. Blank numeric cells denote missing values. No row represents an individual firm.

| Variable | Definition |
|---|---|
| `iso3` | Three-letter country identifier |
| `country` | Country name |
| `year` | Calendar year, 2010-2025 |
| `sbii` | Equal-weight mean of the six scores; missing if a required score is unresolved |
| `cit_score` | Corporate profit-rate differential score |
| `micro_score` | Simplified-regime turnover-targeting score |
| `simplified_score` | Simplified-regime availability, 0/1 |
| `vat_score` | VAT exemption targeting score |
| `payroll_score` | Size-dependent employer-charge provision availability, 0/1 |
| `admin_score` | Weighted audit/accounting/filing/cash-recognition score |
| `complete` | Broader file only: whether all six scores are resolved |
| `lower_bound`, `upper_bound` | Broader file only: admissible score bounds, not estimated values or confidence intervals |

All six scores and the SBII lie in [0,1]. Dataset filename identifies the legal-form scope; do not combine the two files as independent observations.

## Reconstruction files

- `inputs_policy.csv`: one row per country-year-parameter. `value`, `unit`, `value_status`, `source_urls`, `source_ids`, `legal_scope`, `notes` document coding. `collector` is an internal country-group label, not an author or confidence measure. `usable` is a processing indicator, not independent validation.
- `inputs_audit_rules.csv`: country-year joint audit test, additional override thresholds/currency, sources and conditions.
- `inputs_micro_rules.csv`: exceptional uncapped continuation rules; absence from this file is not evidence of policy absence.
- `inputs_grid.csv`: common country-year universe, fixed national SBS denominator for sensitivity, reference year and sector coverage. The preferred denominator remains EUR1 million.
- `inputs_exchange_rates.csv`: currency, reference year, local-currency units per euro and basis.
- `inputs_broader.csv`: reviewed extended component values (prefix `extended_`), lower/upper bounds, additional regimes and legal-source annotations. `micro_`/`vat_` status and notes qualify eligible forms, dates and incomplete cases.

The remaining Python files reconstruct and validate the index. `manifest.json` records the supplied data hashes. `build/` contains generated diagnostics and is not part of the distributed source snapshot.

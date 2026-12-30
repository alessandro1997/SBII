# Data dictionary

All result files are UTF-8 CSVs. The annual key is `(iso3, year)`; country means use `iso3` alone. Blank numeric cells denote missing values. No row represents an observed firm.

## Joint panel and country rankings

[data_sbii.csv](data_sbii.csv) contains annual observations. [country_rankings.csv](country_rankings.csv) contains unweighted time averages for 2010–2025, including the two SBII-G subtotals. Both include country codes and names.

| Variable | Definition |
|---|---|
| `sbii_t` | Corporate-compatible targeting score (`sbii` in data_corporate.csv), 0 to 1 |
| `sbii_g` | Statutory savings as a percentage of turnover; 1 denotes 1%, not 100% |
| `sbii_t_rank`, `sbii_g_rank` | Rank within a year, or rank of the full-period mean in the country file |
| `rank_gain_g` | T rank minus G rank. Positive means closer to first place on generosity, not an improvement over time. |

Rank 1 is the highest value. Scores are rounded to ten decimal places for tie detection only; ties receive the mean rank. Period ranks use the mean score, never the mean of annual ranks. Each year counts equally.

## SBII-G

[data_generosity.csv](data_generosity.csv) contains annual contributions in percentage points of portfolio turnover. See the [calculation guide](generosity/README.md) for formulas and inputs.

| Variable | Definition |
|---|---|
| `CIT` | Size-specific corporate profit tax preference |
| `special` | Incremental positive saving from a qualifying alternative regime |
| `payroll` | Recurring employer-charge savings |
| `VAT` | Modelled net benefit of exemption |
| `fiscal` | Sum of the four preceding components |
| `audit` | Audit fees avoided, net of any modelled review cost |
| `reporting` | Estimated annual saving on abridged reporting |
| `incremental_filing` | Value of fewer returns above the exemption benefit, floored at zero per profile |
| `administrative` | Sum of audit, reporting and incremental filing |
| `sbii_g` | Fiscal plus administrative savings |

## SBII-T and its broader legal-form companion

The definitions below apply to [data_corporate.csv](data_corporate.csv) and [data_broader.csv](data_broader.csv), unchanged from v0.1.0.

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

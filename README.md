# Small Business Incentive Index (SBII)

**Author:** Alessandro Chiari, Czech National Bank  
**Version:** 0.1.0, 23 November 2026  
**Status:** private release candidate. No licence has been selected.

The SBII records statutory small-business tax preferences in **31 European countries, 2010-2025**. It connects source-linked policy parameters with six component scores and fixed aggregation rules. The views expressed are those of the author and do not necessarily reflect those of the Czech National Bank.

## Download the data

| Dataset | Coverage | File |
|---|---|---|
| Corporate-compatible baseline | 496 complete country-years; 31 countries over all 16 years | [data_corporate.csv](data_corporate.csv) |
| Broader legal-form companion | Same 496-row grid; 471 complete scores and 25 unresolved scores; 26 complete country histories | [data_broader.csv](data_broader.csv) |

The broader companion adds selected ordinary business-income and VAT regimes for natural persons and qualifying unincorporated businesses. It is **not** a self-employed-only index and does not imply that a firm can claim every recorded benefit. The corporate-rate, employer-charge and administrative scores are identical across the two versions.

The country set comprises the EU27, Iceland, Norway, Switzerland and the United Kingdom. The incomplete 2007-2009 research extension is deliberately **not included** in this initial package; it must not be mistaken for a balanced historical release.

## What does a higher score mean?

The SBII is the arithmetic mean of six scores, each between zero and one:

1. Corporate profit-tax rate preference.
2. Simplified business-regime targeting.
3. Simplified business-regime availability.
4. Small-business VAT targeting.
5. Size-dependent employer-charge relief availability.
6. Administrative and audit relief.

Higher scores combine greater availability, larger rate preferences and narrower size targeting. **A lower eligibility ceiling increases targeting; this is not necessarily greater generosity.** The SBII is not a tax-expenditure measure, an effective tax rate, an estimate of firms' eligibility or a causal effect.

See [METHODOLOGY.md](METHODOLOGY.md) for formulas and legal boundaries, and [CODEBOOK.md](CODEBOOK.md) for variables and missingness.

## Country-year charts

Both charts use the same zero-to-one scale. Each orders countries by its own 2025 score, highest first. Grey means unresolved, not zero.

![Corporate-compatible SBII](corporate_heatmap.png)

![Broader legal-form SBII](broader_heatmap.png)

## Reproduce and verify

Python 3 with NumPy and pandas is sufficient; no CompNet access is required.

```sh
python -m pip install -r requirements.txt
python rebuild.py
```

This command rebuilds the corporate components from the annual policy parameters and legal-rule mappings, recomputes the broader aggregate from its reviewed component inputs, and checks both against the distributed datasets. It also tests scoring primitives and missing-value handling. Generated files are written to `build/`, leaving the distributed inputs unchanged.

**Reproducibility boundary:** legal interpretation is documented, not automated. Broader component scores and their source annotations are distributed as reviewed inputs; this script reproduces their aggregation, not a fresh legal reconstruction of every additional regime. Corporate reconstruction includes alternative reference scales and selected weighting variants in `build/expanded_index_panel.csv`. This initial package does not reproduce every PCA/robustness exhibit in the working paper.

## Sources and revisions

`inputs_policy.csv` records annual values, units, source URLs, legal scope, evidence labels and notes. `inputs_audit_rules.csv` records joint audit tests; `inputs_micro_rules.csv` records uncapped continuation exceptions. `inputs_broader.csv` records the reviewed broader components and additional-regime evidence. Source documents remain at their cited publishers; their PDFs are not redistributed here. Some notes refer to supplementary research memos not included in this initial package; the public legal-source URLs are retained.

The current release incorporates employer-charge corrections for Denmark (2010-2025) and the Netherlands (2011-2013). These are coding corrections, not reforms in those years. See [CHANGELOG.md](CHANGELOG.md) and [manifest.json](manifest.json).

Source-backed continuity and scoped absence are not independent annual legal verification. A complete numerical panel does not imply equal evidentiary certainty in every record. Missing evidence is never silently replaced by zero.

## Citation and corrections

Please cite Alessandro Chiari (2026), *Small Business Incentive Index (SBII)*, version 0.1.0. Machine-readable citation information is in [CITATION.cff](CITATION.cff). No DOI has been assigned.

For corrections, provide the country, year, policy component, legal source and effective date. Changes should update the source record and be rebuilt rather than editing the final index alone.

This policy-only repository contains **no CompNet or Orbis data, firm-level records, regression outputs, credentials, private correspondence or manuscript**. No reuse licence has been granted through this repository; source publishers' terms remain separate. It is private pending the author's decision to release it publicly.

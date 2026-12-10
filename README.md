# Small Business Incentive Index

Alessandro Chiari | Czech National Bank  
Version 0.1.0 | 23 November 2026

The Small Business Incentive Index (SBII) measures statutory tax preferences for small businesses in 31 European countries between 2010 and 2025. It brings together corporate tax rates, simplified tax regimes, VAT exemptions, employer-charge relief and accounting requirements. This repository contains the data, country-level sources and construction code.

## Data

| Version | Coverage | Download |
|---|---|---|
| Corporate-compatible SBII | 31 countries, 2010-2025; 496 complete country-years | [CSV](data_corporate.csv) |
| Broader SBII | Same grid; 471 complete scores, 25 unresolved; 26 complete country histories | [CSV](data_broader.csv) |

The baseline covers regimes compatible with incorporated businesses. The broader version adds selected business-income and VAT regimes for natural persons and qualifying unincorporated businesses. It is not a self-employed-only index. Corporate-rate, employer-charge and administrative scores are unchanged between versions. The broader measure describes a menu of policies, not benefits that one firm can necessarily combine.

Coverage comprises the EU27, Iceland, Norway, Switzerland and the United Kingdom. The unfinished 2007-2009 extension is not included. See the [data dictionary](CODEBOOK.md) for variable definitions.

## Construction

The SBII is the equally weighted mean of six scores between zero and one:

1. Corporate profit-tax rate preference.
2. Simplified business-regime targeting.
3. Simplified business-regime availability.
4. Small-business VAT targeting.
5. Size-dependent employer-charge relief availability.
6. Administrative and audit relief.

A higher score reflects larger rate preferences, greater availability of qualifying provisions or narrower size targeting. A lower eligibility ceiling raises the targeting score, although it need not make the policy more generous. The index measures policy design, not effective tax burdens, fiscal expenditure, firms' actual eligibility or causal effects.

The [methodology](METHODOLOGY.md) sets out the formulas and common reference scales. [Examples from France and Italy](WORKED_EXAMPLES.md) show how individual rules enter the calculation.

## Country comparisons

Both charts use a fixed zero-to-one scale. Countries are ranked separately by each version's 2025 score. Grey cells indicate unresolved scores, not zeros.

### Corporate-compatible SBII

![Corporate-compatible SBII](corporate_heatmap.png)

### Broader SBII

![Broader SBII](broader_heatmap.png)

## Sources

The [31 country dossiers](documentation/countries) document legal scope, policy histories and coding decisions. The [handbook](documentation/SBII_Source_and_Construction_Handbook.pdf) collects the documentation in one PDF. The [searchable HTML version](documentation/index.html) can be opened locally after downloading the documentation folder.

| File | Contents |
|---|---|
| [Parameter records](documentation/parameter_audit.csv) | 8,928 annual records with units, scope, notes and sources |
| [Score calculations](documentation/annual_score_trace.csv) | 5,952 component records across both versions, including their contribution to the index |
| [Source catalogue](documentation/source_catalogue.csv) | 941 cited URLs and available bibliographic details |
| [Source links](documentation/source_uses.csv) | Links between sources and the records that use them |
| [Evidence status](EVIDENCE_STATUS.md) | Dated observations, inferred continuity, absence within the defined scope and unresolved records |
| [Missing source metadata](documentation/metadata_gaps.csv) | Bibliographic details still to be completed |

Evidence quality varies across records. Documented continuity is distinguished from direct annual verification; missing evidence is not coded as zero. The documentation compiles saved evidence rather than providing an independent legal audit. Original source documents remain with their publishers. Some notes also refer to research memos not distributed here.

## Replication

No CompNet access is needed. From the repository directory, run:

```sh
python -m pip install -r requirements.txt
python rebuild.py
python -m unittest -v test_validation.py
python validate_release.py
python build_user_guides.py --check
```

The scripts reconstruct the corporate-compatible scores from annual policy inputs and recompute the broader index from its reviewed component scores. Results are checked against the distributed CSVs and written to `build/`; inputs are left unchanged. Tests cover scoring, missing values, source links and documentation consistency.

The broader rebuild reproduces aggregation, not the legal coding of additional regimes. Alternative corporate reference scales and selected weighting schemes are written to `build/expanded_index_panel.csv`; the package does not reproduce every PCA and robustness exhibit in the paper. Computational reproducibility does not independently validate legal interpretation.

The [GitHub workflow](.github/workflows/verify.yml) runs checks on pushes and pull requests. Exact tested dependencies are in `requirements-ci.txt`. To rebuild the source tables, run `python build_documentation.py`. For the PDF, install `requirements-documentation.txt` and run `python render_documentation_pdf.py`. See the [documentation guide](documentation/README.md) for details and the [data dictionary](CODEBOOK.md) for the input files.

## Citation and corrections

Chiari, Alessandro (2026). *Small Business Incentive Index (SBII)*. Version 0.1.0. Machine-readable citation information is in [CITATION.cff](CITATION.cff). No DOI has been assigned.

Report corrections in an issue, identifying the country, year, component, legal source and effective date. Corrections should be made to the underlying records before rebuilding the index. The [change log](CHANGELOG.md) records revisions, including employer-charge corrections for Denmark (2010-2025) and the Netherlands (2011-2013). These are coding corrections, not reform dates. File hashes are in [manifest.json](manifest.json).

The data, construction code and source documentation are publicly available for inspection and download. No reuse licence has been granted. This repository contains policy data only: no CompNet or Orbis microdata, regression outputs or manuscript. Source publishers' terms apply separately.

The views expressed are those of the author and do not necessarily reflect those of the Czech National Bank.

# Small Business Incentive Index

Alessandro Chiari | Czech National Bank | Version 0.2.0

A lower turnover ceiling concentrates relief on smaller firms. It can also reduce the number of firms that qualify. The Small Business Incentive Index (SBII) describes these two aspects of tax policy separately for **31 European countries, 2010–2025**.

- **SBII-T (targeting)** is the original corporate-compatible index. Its six equally weighted scores describe the availability, rate preference and size targeting of national provisions. It ranges from 0 to 1.
- **SBII-G (generosity)** measures the statutory savings those policies imply for a common portfolio of small businesses, as a percentage of portfolio turnover. It includes estimated compliance savings. A score of 0.60 means €0.60 per €100 of turnover, not a 60% tax reduction.

Neither series measures observed take-up or government expenditure. SBII-G is a model-based companion, not a rescaling of SBII-T. Do not average the two scores.

## Data

The EU27, Iceland, Norway, Switzerland and the United Kingdom each have 16 observations in both series. [Variable definitions](CODEBOOK.md) · [Targeting methodology](METHODOLOGY.md) · [Generosity methodology and sources](generosity/README.md)

| File | Contents |
|---|---|
| [Annual panel](data_sbii.csv) | Both scores and annual ranks for 496 country-years |
| [Country rankings](country_rankings.csv) | Period means, rankings and differences in rank |
| [SBII-T](data_corporate.csv) | Six components and overall score, unchanged from v0.1.0 |
| [SBII-G](data_generosity.csv) | Seven monetary contributions, fiscal and administrative subtotals and overall score |
| [Broader legal-form companion](data_broader.csv) | Alternative scope for targeting only; 471 complete scores and 25 unresolved |

The broader companion adds selected regimes for natural persons and unincorporated businesses. It is not a self-employed-only measure and does not enter the T/G comparison. The unfinished 2007–2009 extension is excluded.

## Country comparisons

Countries are ranked by the mean of their annual scores, not by their mean rank. Hungary ranks first on both measures. Spain ranks 23rd on targeting and third on generosity. Finland ranks sixth and 25th, respectively. Across the 31 countries the Spearman rank correlation is 0.569.

![Country ranks for targeting and generosity](charts/rankings.png)

[Rankings, PDF](charts/rankings.pdf) · [Annual comparison, PDF](charts/country_paths.pdf)

![Annual scores in common country order, with separate scales](charts/country_paths.png)

The original 2025-ordered charts compare [incorporated businesses](corporate_heatmap.png) and [broader legal forms](broader_heatmap.png) on the same targeting scale. Grey denotes unresolved observations.

## Sources

The [SBII-G calculation guide](generosity/README.md) explains the reference firms, legal screens, pricing assumptions and treatment of overlapping relief. The [prepared inputs](generosity/inputs) include links to the underlying sources. [Worked examples for France and Italy](WORKED_EXAMPLES.md) illustrate SBII-T.

The following source archive covers **targeting and its broader legal-form companion**. The handbook retains the original v0.1.0 date because those scores have not changed.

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

The numerical rebuild works offline once dependencies are installed. From the repository directory, run:

```sh
python -m pip install -r requirements.txt
python rebuild.py
python -m unittest -v test_validation.py test_generosity.py
python validate_release.py
python build_user_guides.py --check
```

The scripts reconstruct SBII-T from annual policy inputs, aggregate the broader companion from reviewed components, and calculate SBII-G and both sets of ranks from the supplied inputs and synthetic profiles. Results are checked against the distributed CSVs and written to `build/`; inputs are left unchanged. Tests cover scoring, missing values, source links and documentation consistency.

The broader rebuild reproduces aggregation, not the legal coding of additional regimes. Alternative corporate reference scales and selected weighting schemes are written to `build/expanded_index_panel.csv`; the package does not reproduce every PCA and robustness exhibit in the paper. Computational reproducibility does not independently validate legal interpretation.

To regenerate both comparative charts, install `requirements-charts.txt` and run `python plot_comparison.py`. This replaces the PNG and PDF exports in `charts/`; use a separate checkout if you wish to preserve the original files.

The [GitHub workflow](.github/workflows/verify.yml) runs checks on pushes and pull requests. Exact tested dependencies are in `requirements-ci.txt`. To rebuild the source tables, run `python build_documentation.py`. For the PDF, install `requirements-documentation.txt` and run `python render_documentation_pdf.py`. See the [documentation guide](documentation/README.md) for details and the [data dictionary](CODEBOOK.md) for the input files.

## Citation and corrections

Chiari, Alessandro (2026). *Small Business Incentive Index (SBII)*. Version 0.2.0. Please identify the series and legal scope used. Machine-readable citation information is in [CITATION.cff](CITATION.cff). No DOI has been assigned.

Report corrections in an issue, identifying the country, year, component, legal source and effective date. Corrections should be made to the underlying records before rebuilding the index. The [change log](CHANGELOG.md) records revisions, including employer-charge corrections for Denmark (2010-2025) and the Netherlands (2011-2013). These are coding corrections, not reform dates. File hashes are in [manifest.json](manifest.json).

The data, construction code and source documentation are publicly available for inspection and download. No reuse licence has been granted. This repository contains policy data only: no CompNet or Orbis microdata, regression outputs or manuscript. Source publishers' terms apply separately.

The views expressed are those of the author and do not necessarily reflect those of the Czech National Bank.

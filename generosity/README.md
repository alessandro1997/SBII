# SBII-G: statutory generosity

What would a fixed group of small incorporated businesses save under each country's policies? The calculation holds firms and prices constant and changes policy schedules. It is not a forecast of the savings actually claimed, a national tax expenditure estimate or a measure of firms' responses.

[Annual contributions](../data_generosity.csv) · [Combined panel](../data_sbii.csv) · [Country ranks](../country_rankings.csv) · [Targeting methodology](../METHODOLOGY.md)

## 1. Unit of measurement

For profile *i*, let *x* be annual turnover in euros, *p* its portfolio weight and *s* the annual euro saving from provision *j* in country *c* and year *t*. The contribution in percentage points of portfolio turnover is

$$
G_{jct}=100\frac{\sum_i p_i s_{ijct}}{\sum_i p_i x_i},
\qquad SBII\text{-}G_{ct}=\sum_j G_{jct}.
$$

This is a ratio of sums. A €100 saving has the same value wherever it occurs in the portfolio, conditional on weight. Averaging the individual firms' percentage savings instead would give more influence to low-turnover firms. There is no min-max transformation, ceiling of one, or additional weighting across provisions.

**France, 2025.** Corporate tax relief contributes 0.330575 points and VAT relief 0.019712. The other two fiscal contributions are zero. Audit, reporting and additional filing relief contribute 0.416705, 0.027990 and 0.159579 points. The resulting 0.350287 fiscal and 0.604274 administrative points give **0.954561% of turnover**. This includes avoided private costs, not just taxes.

## 2. A common portfolio

[profiles.csv](inputs/profiles.csv) contains 960 synthetic profiles, 952 with positive weight. They cover eight NACE Rev. 2 groups (C, F, G47, I, J, M, S95, S96) and three employment bands (0–9, 10–19 and 20–49). The synthetic firms have at least one person working. These are reference businesses, not a census or individual company accounts.

| Profile fields | Meaning |
|---|---|
| `nace_r2`, `industry`, `size_emp`, `support` | Activity, label, size band and origin of the grid point |
| `x`, `n`, `w` | Annual turnover, persons working including the working owner, annual pay per person in euros. |
| `margin`, `ratio` | Profit and assets, each relative to turnover |
| `consumer`, `q` | Consumer sales share and recoverable input base relative to sales, both proxies |
| `mid` | Fixed enterprise weight in the equation; weights sum to one |

[European cell totals](inputs/eu_cells.csv) use [Eurostat structural business statistics](https://ec.europa.eu/eurostat/databrowser/view/sbs_sc_ovw/default/table?lang=en) for 2021–2024. The average enterprise count in each of 24 industry-size cells determines its share of total weight. The model checks these shares on every rebuild. Weighted turnover is €288,988.73.

For the smallest band, [distribution targets](inputs/distribution_targets.csv) use Finnish StatFin tables 13vz and 13w1 (2021–2024). These are separate turnover and staff distributions, not matched records. If *L* firms have turnover below €40,000, *M* have fewer than ten full-time equivalents and *N* is the total, the overlap lies between max(0, L + M − N) and min(L, M). The calibration uses the midpoint divided by *M* and also constrains the €40,000–99,999 band. The low-band mean turnover for construction uses the cross-industry median where sales are suppressed. The Finnish distribution is a common proxy, not a country estimate.

Profit margins and asset ratios draw on [INSEE, Ésane 2022](https://www.insee.fr/fr/statistiques/fichier/8241021/DD_esane22ep_caracteristiques_taille.xlsx). Pay, input and sales assumptions are fixed in the profile file. Applying the same profiles back to 2010 is a standardisation exercise. There is no inflation adjustment. [Exchange rates](../inputs_exchange_rates.csv) are fixed as in SBII-T.

## 3. Fiscal contributions

[Model code](model.py) applies the following rules to each profile **before** aggregation. Assume an established, compliant, standalone domestic business. Non-size conditions are generally held satisfied unless explicitly screened. A zero means no positive saving in scope for the chosen profiles, not necessarily that a country offers no support.

- **CIT.** Compare tax on the same profit under the ordinary schedule and the qualifying small-business schedule, respecting tranche limits. A low rate applying to firms of any size at that profit is not counted. [Annual rates, scope flags and sources](inputs/profit_tax.csv) feed [the country rules](rules.py).
- **Special regimes.** Take only the positive additional saving relative to liability *after* the CIT preference. Where the alternative replaces employer charges, include the displaced charges in the comparator. The [micro availability gate](../inputs_policy.csv) and country rules cover Hungary, Latvia, Portugal, Romania and Slovenia. The Romanian calculation tracks exit from the elective regime from 2023 and assumes equal quarterly sales when applying the later rate threshold. The Portuguese 2014 floor of €4,122 is a retained modelling assumption, not an independently confirmed parameter.
- **Payroll.** Value recurring, size-dependent charge reductions using the profile wage bill. The priced schedules cover Austria, the Netherlands from 2022 and the UK in 2020–2024. They do not extrapolate conditional hiring, training or quota incentives to all employers. See [schedule parameters](inputs/payroll.csv) and [evidence by year](inputs/employer_sources.csv). Blank schedule fields outside operative years are not used.
- **VAT.** Apply the [annual ceiling and boundary test](inputs/vat.csv) to the profile's sales. C and G47 use the goods limit; other activities use the receipts limit. There are 427 ceiling screens and 69 country-years without an exemption in scope. For an eligible firm with standard rate *t* in decimals, consumer share *b* and input ratio *q*, the benefit is max(0, x t (b − q) / (1 + b t)). This allows for the loss of input deductions. See [rate sources](inputs/vat_sources.tsv).

## 4. Administrative contributions

[Annual rules](inputs/administration.csv) and [audit thresholds](../inputs_audit_rules.csv) distinguish turnover, assets and headcount conditions, including two-of-three tests and overrides. The model values statutory eligibility, not estimated take-up.

- **Audit.** Apply a common [fee schedule](inputs/fees.csv) by turnover band, converted from Swedish kronor. Source SEfee: [Swedish National Audit Office, RiR 2017:35, Appendix 5, Table 1](https://www.riksrevisionen.se/download/18.2008b69c18bd0f6ed3f28d3e/1518435499138/RiR_2017_35_REVISIONSPLIKT_BILAGA5.pdf), 2015 panel. Where a lighter review remains, count half the fee. These are benchmark prices, not observed fees in all countries.
- **Abridged reporting.** Count €92 per year if available, subject to the common screen of at most €700,000 turnover and ten persons. This is a valuation convention, not a national filing tariff.
- **Fewer VAT returns.** Price each avoided return at €60. Count only max(0, filing saving − VAT exemption saving). Thus the combined benefit is the larger of the two, not their sum. The Swiss net method before 2025 is excluded from filing savings. See [schedule code](filing.py), [annual evidence](inputs/filing_sources.csv) and [additional sources](inputs/filing_sources.tsv).

The fee schedule, half-fee review assumption, €92 and €60 unit costs affect cross-country comparisons. Use the fiscal subtotal when the question excludes private compliance costs. Grants, loans, guarantees and separate investment or R&D programmes are not added to this version.

## 5. Reproduction and evidence

Run `python rebuild.py` from the repository root. [comparison.py](../comparison.py) joins the two series one-to-one, averages the 16 scores for each country and ranks them separately. See the [data dictionary](../CODEBOOK.md) for ties and rank differences. No network access is required after installation.

The reproducible calculation starts from the supplied statutory inputs and calibrated reference grid. It does not re-extract source documents or re-estimate the grid from raw national files. The [country dossiers](../documentation/countries) and [annual parameter records](../documentation/parameter_audit.csv) describe the underlying targeting rules. The schedules above add monetary assumptions and source links. Some annual records carry forward an earlier rule; a complete model panel does not imply fresh legal verification every year.

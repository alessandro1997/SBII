# Construction and interpretation

This page describes **SBII-T** and the broader legal-form sensitivity. For **SBII-G** see the [statutory savings model](generosity/README.md). [Country rankings](CODEBOOK.md) compare separate measures on the same country-years; they do not combine them.

The baseline concerns national rules for ordinary incorporated operating businesses within each retained regime's stated scope. Non-tax labour regulation, sector-only or regional measures, general investment subsidies and unrelated owner-level concessions are outside this measure. Calendar-year rows record provisions operative at year end, not annual expenditure.

## Six scores

Let `I` be availability, `T` the applicable turnover ceiling in euros and `B = EUR 1,000,000` the common fixed benchmark. Absence scores zero only when supported within the specified scope. Unresolved necessary inputs yield missing scores.

- **Corporate rate preference:** `clip((standard rate - preferential rate)/20, 0, 1)`. Rates are in percentage points on the same central profit-tax base. The score is a schedule summary, not a liability calculation or proof of a whole-base tax notch.
- **Micro-regime targeting:** `I_micro / (1 + T_micro/B)`. The smallest applicable ordinary ceiling among retained regimes is used with its additional conditions. Documented uncapped continuation gives zero targeting and can retain positive availability.
- **Micro-regime availability:** `I_micro`, either zero or one. This covers retained ordinary turnover/lump-sum/deemed-income replacements, not every SME tax preference.
- **VAT targeting:** `I_VAT / (1 + T_VAT/B)` for the domestic small-business exemption. The minimum ordinary activity-category ceiling is retained where categories differ. It is not a cash-accounting or filing-frequency ceiling.
- **Employer-charge relief:** zero or one for a retained employer-size-dependent provision. This includes qualifying first-employer arrangements; benefits need not be withdrawn on later growth. It is neither the relief amount nor an estimated growth penalty.
- **Administration:** `(0.60*a + 0.20*b + 0.10*f + 0.05*c)/0.95`, where `a` is audit targeting and `b`, `f`, `c` indicate abridged accounts, reduced filing frequency and size-conditioned cash recognition.

Audit targeting is `1/(1 + q*)` when an exemption is available. Normalize turnover, assets and workers by a fixed profile of EUR1 million, EUR0.5 million and 10 employees. For a two-of-three test, `q*` is the median normalized limit; an all-three test uses the minimum. The machine-readable mappings identify absent limbs and additional mandatory-audit triggers. Non-size qualifications remain in the notes. This profile normalizes legal thresholds; it is not an observed representative firm or an estimate of coverage.

The SBII is `sum(six scores)/6`. Weights never renormalize around missing components. Micro availability and targeting jointly receive one third of the baseline weight. This is a declared feature-based design choice, not an estimate of fiscal or welfare importance. Equal-family and equal-admin variants are retained in the corporate reconstruction. Outcome-regression significance does not select weights.

Currency conversion uses fixed 2015 annual averages for continuing non-euro currencies and irrevocable rates for predecessor euro currencies. There is no inflation adjustment. The common benchmark, not national enterprise turnover, determines the baseline. The stored national SBS benchmark is used only for a qualified sensitivity: common years and sectors do not guarantee identical national enterprise populations.

## Broader legal-form companion

Add selected ordinary natural-person and unincorporated business-income and VAT regimes to the corporate-compatible menu. The maximum targeting score across eligible regimes gives the broader micro or VAT score, while availability records whether a micro regime exists. The other three scores are unchanged. This is a union of possible regimes across populations, not a stack of benefits jointly available to a firm.

`inputs_broader.csv` stores the reviewed scores with sources and conditions. The executable rebuild checks their fixed-weight aggregation and known-value bounds; it does not independently interpret the legal sources.

## Missingness and evidence

The corporate baseline has 496 complete scores. The broader companion has 25 unresolved scores. Blanks remain missing; zeros mean documented absence or a defined zero score. Lower/upper bounds retain known and partially known legal information. For example, a regime's availability may be supported even when its ceiling prevents releasing a complete point-score pair. These reviewed bounds can be narrower than replacing every blank component with [0,1]. The rebuild checks that the supplied legal bounds lie inside those unrestricted missing-component bounds and collapse to the point estimate for complete rows; it does not reconstruct partial legal judgments from scratch. Bounds are not confidence intervals or substitutes for point estimates. Evidence-status labels distinguish source observations, continuity, scoped inference and structural inapplicability.

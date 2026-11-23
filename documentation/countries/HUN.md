# Hungary: sources and construction, 2010-2025



Saved-source documentation; no fresh legal verification and no score changes.



## Coverage and annual scores



Hungary (HUN). Corporate-compatible: 16 complete annual scores. Broader scope: 16 complete scores out of 16. Source records describe the retained legal scope, not all conceivable business incentives.

Scores below are rounded to four decimals for reading; CSVs retain precision. The six component columns describe the corporate-compatible baseline. The broader total is shown separately; its components and calculations follow in the legal-form section.



| Year | CIT | Micro T | Micro I | VAT | Payroll | Admin | Corporate | Broader |

| --- | --- | --- | --- | --- | --- | --- | --- | --- |

| 2010 | 0.4500 | 0.9254 | 1.0000 | 0.9841 | 1.0000 | 0.7933 | 0.8588 | 0.8635 |

| 2011 | 0.4500 | 0.9254 | 1.0000 | 0.9841 | 1.0000 | 0.7933 | 0.8588 | 0.8635 |

| 2012 | 0.4500 | 0.9118 | 1.0000 | 0.9841 | 1.0000 | 0.6997 | 0.8409 | 0.8479 |

| 2013 | 0.4500 | 0.9118 | 1.0000 | 0.9810 | 1.0000 | 0.7523 | 0.8492 | 0.8562 |

| 2014 | 0.4500 | 0.9118 | 1.0000 | 0.9810 | 1.0000 | 0.6894 | 0.8387 | 0.8457 |

| 2015 | 0.4500 | 0.9118 | 1.0000 | 0.9810 | 1.0000 | 0.6894 | 0.8387 | 0.8457 |

| 2016 | 0.4500 | 0.9118 | 1.0000 | 0.9810 | 1.0000 | 0.6894 | 0.8387 | 0.8457 |

| 2017 | 0.0000 | 0.9118 | 1.0000 | 0.9748 | 1.0000 | 0.6894 | 0.7627 | 0.7697 |

| 2018 | 0.0000 | 0.9118 | 1.0000 | 0.9748 | 1.0000 | 0.6894 | 0.7627 | 0.7697 |

| 2019 | 0.0000 | 0.9118 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.7606 | 0.7677 |

| 2020 | 0.0000 | 0.2366 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.6481 | 0.7677 |

| 2021 | 0.0000 | 0.0937 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.6243 | 0.7677 |

| 2022 | 0.0000 | 0.0937 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.6243 | 0.7652 |

| 2023 | 0.0000 | 0.0937 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.6243 | 0.7616 |

| 2024 | 0.0000 | 0.0937 | 1.0000 | 0.9627 | 1.0000 | 0.6894 | 0.6243 | 0.7598 |

| 2025 | 0.0000 | 0.0937 | 1.0000 | 0.9451 | 1.0000 | 0.5836 | 0.6037 | 0.7379 |



## Corporate rate preference





| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2016 | clip(9 / 20, 0, 1) = 0.4500 | 0.4500 | 0.0750 |

| 2017-2025 | clip(0 / 20, 0, 1) = 0.0000 | 0.0000 | 0.0000 |



### Corporate tax-rate gap (percentage points) | 2010-2016



Recorded value: 9; unit: percentage_points. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: LEGACY GENERAL PROFIT BRACKET, NO FIRM-SIZE ELIGIBILITY:19 minus10 on firstHUF500m profit; year-end2010, not whole-year average.

Original source IDs: F_HUNC



Sources: [Sa13341d4ebbb](../sources.html#Sa13341d4ebbb)



### Corporate tax-rate gap (percentage points) | 2017-2025



Recorded value: 0; unit: percentage_points. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Scoped zero: uniform9% ordinary profit schedule; KIVA/EVA are not ordinary CIT rate reductions.

Original source IDs: F_HUNC|F_OECD



Sources: [S1d9a0f93d621](../sources.html#S1d9a0f93d621), [Sa13341d4ebbb](../sources.html#Sa13341d4ebbb)



## Micro-regime targeting





| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2011 | 25000000 HUF / 310 = EUR 80645.161; 1 / (1 + 80645.161 / 1000000) = 0.9254 | 0.9254 | 0.1542 |

| 2012-2019 | 30000000 HUF / 310 = EUR 96774.194; 1 / (1 + 96774.194 / 1000000) = 0.9118 | 0.9118 | 0.1520 |

| 2020 | 1e+09 HUF / 310 = EUR 3225806.5; 1 / (1 + 3225806.5 / 1000000) = 0.2366 | 0.2366 | 0.0394 |

| 2021-2025 | 3e+09 HUF / 310 = EUR 9677419.4; 1 / (1 + 9677419.4 / 1000000) = 0.0937 | 0.0937 | 0.0156 |



### Micro regime available | 2010-2011



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA, includesKft/Bt;2011 continuity.

Original source IDs: F_HUNE10|F_HUNE12|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S3175eb1e6e86](../sources.html#S3175eb1e6e86), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro regime available | 2012-2018



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.

Original source IDs: F_HUNE12|HUNEVA16|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S6385891853f7](../sources.html#S6385891853f7), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro regime available | 2019



Recorded value: 1; unit: boolean. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Operative corporate EVA incumbent ceiling, includingKft/Bt. Sections2(4)-(5):30m statutory revenue, including VAT where prescribed; section3(1)(c):status ends day after exceeding ceiling. Section24 closes elections after20Dec2018, not incumbent entitlement. Repeal effective1Jan2020. Minimum applicable ordinary ceiling includes incumbents, so EVA30m rather than wider KIVA1bn; not a KATA excess-rate breakpoint.

Original source IDs: F_HUNE19LAW



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d)



### Micro regime available | 2020



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA corporate-compatible revenue AND balance-sheet entry ceiling plus<=50 employees. EVA remained operative for incumbents in2019 at30m, but was repealed1Jan2020; this2020 ceiling is the minimum applicable remaining ordinary regime ceiling.

Original source IDs: F_HUNK19|HUNK20



Sources: [S96c4a61f27c1](../sources.html#S96c4a61f27c1), [Sae6b954cfe8f](../sources.html#Sae6b954cfe8f)



### Micro regime available | 2021



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK21



Sources: [Sc47afbb55d82](../sources.html#Sc47afbb55d82)



### Micro regime available | 2022-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK22|HUNK25



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0)



### Micro-regime ceiling | 2010-2011



Recorded value: 25000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA, includesKft/Bt;2011 continuity.

Original source IDs: F_HUNE10|F_HUNE12|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S3175eb1e6e86](../sources.html#S3175eb1e6e86), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro-regime ceiling | 2012-2018



Recorded value: 30000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.

Original source IDs: F_HUNE12|HUNEVA16|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S6385891853f7](../sources.html#S6385891853f7), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro-regime ceiling | 2019



Recorded value: 30000000; unit: HUF. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Operative corporate EVA incumbent ceiling, includingKft/Bt. Sections2(4)-(5):30m statutory revenue, including VAT where prescribed; section3(1)(c):status ends day after exceeding ceiling. Section24 closes elections after20Dec2018, not incumbent entitlement. Repeal effective1Jan2020. Minimum applicable ordinary ceiling includes incumbents, so EVA30m rather than wider KIVA1bn; not a KATA excess-rate breakpoint.

Original source IDs: F_HUNE19LAW



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d)



### Micro-regime ceiling | 2020



Recorded value: 1000000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA corporate-compatible revenue AND balance-sheet entry ceiling plus<=50 employees. EVA remained operative for incumbents in2019 at30m, but was repealed1Jan2020; this2020 ceiling is the minimum applicable remaining ordinary regime ceiling.

Original source IDs: F_HUNK19|HUNK20



Sources: [S96c4a61f27c1](../sources.html#S96c4a61f27c1), [Sae6b954cfe8f](../sources.html#Sae6b954cfe8f)



### Micro-regime ceiling | 2021



Recorded value: 3000000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK21



Sources: [Sc47afbb55d82](../sources.html#Sc47afbb55d82)



### Micro-regime ceiling | 2022-2025



Recorded value: 3000000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK22|HUNK25



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0)



### Micro-regime statutory currency | 2010-2011



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA, includesKft/Bt;2011 continuity.

Original source IDs: F_HUNE10|F_HUNE12|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S3175eb1e6e86](../sources.html#S3175eb1e6e86), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro-regime statutory currency | 2012-2018



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.

Original source IDs: F_HUNE12|HUNEVA16|HUNEVAFORMS



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S6385891853f7](../sources.html#S6385891853f7), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f)



### Micro-regime statutory currency | 2019



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Operative corporate EVA incumbent ceiling, includingKft/Bt. Sections2(4)-(5):30m statutory revenue, including VAT where prescribed; section3(1)(c):status ends day after exceeding ceiling. Section24 closes elections after20Dec2018, not incumbent entitlement. Repeal effective1Jan2020. Minimum applicable ordinary ceiling includes incumbents, so EVA30m rather than wider KIVA1bn; not a KATA excess-rate breakpoint.

Original source IDs: F_HUNE19LAW



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d)



### Micro-regime statutory currency | 2020



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA corporate-compatible revenue AND balance-sheet entry ceiling plus<=50 employees. EVA remained operative for incumbents in2019 at30m, but was repealed1Jan2020; this2020 ceiling is the minimum applicable remaining ordinary regime ceiling.

Original source IDs: F_HUNK19|HUNK20



Sources: [S96c4a61f27c1](../sources.html#S96c4a61f27c1), [Sae6b954cfe8f](../sources.html#Sae6b954cfe8f)



### Micro-regime statutory currency | 2021



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK21



Sources: [Sc47afbb55d82](../sources.html#Sc47afbb55d82)



### Micro-regime statutory currency | 2022-2025



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.

Original source IDs: HUNK22|HUNK25



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0)



## Micro-regime availability



The availability source records are shown under Micro-regime targeting; the same flag supplies this separate component.



| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2025 | Availability indicator = 1 | 1.0000 | 0.1667 |



## VAT targeting





| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2012 | 5000000 HUF / 310 = EUR 16129.032; 1 / (1 + 16129.032 / 1000000) = 0.9841 | 0.9841 | 0.1640 |

| 2013-2016 | 6000000 HUF / 310 = EUR 19354.839; 1 / (1 + 19354.839 / 1000000) = 0.9810 | 0.9810 | 0.1635 |

| 2017-2018 | 8000000 HUF / 310 = EUR 25806.452; 1 / (1 + 25806.452 / 1000000) = 0.9748 | 0.9748 | 0.1625 |

| 2019-2024 | 12000000 HUF / 310 = EUR 38709.677; 1 / (1 + 38709.677 / 1000000) = 0.9627 | 0.9627 | 0.1605 |

| 2025 | 18000000 HUF / 310 = EUR 58064.516; 1 / (1 + 58064.516 / 1000000) = 0.9451 | 0.9451 | 0.1575 |



### VAT exemption available | 2010-2012



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Judgment quotes historical national law; carryback to2010 inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT exemption available | 2013-2016



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: 2013 commencement explicit; continuation inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT exemption available | 2017



Recorded value: 1; unit: boolean. Evidence status: observed_official_snapshot.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Commission pre2018 table and2018 national anchor.

Original source IDs: F_ECV17|HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S8acd9cc908cb](../sources.html#S8acd9cc908cb)



### VAT exemption available | 2018



Recorded value: 1; unit: boolean. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; 2018 old value explicitly stated in December 2018 notice

Original source IDs: HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d)



### VAT exemption available | 2019-2023



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31; continuity between legal anchors inferred, not separately verified annually

Original source IDs: HUNV19|HUNV25



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT exemption available | 2024



Recorded value: 1; unit: boolean. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; calendar-year turnover; Inherited dated field; old threshold explicitly identified in 2025 notice

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT exemption available | 2025



Recorded value: 1; unit: boolean. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Retrospective effect; election deadline 28 February 2025.; See source for additional statutory conditions.; prior actual AND current expected/actual calendar-year turnover; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT exemption ceiling | 2010-2012



Recorded value: 5000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Judgment quotes historical national law; carryback to2010 inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT exemption ceiling | 2013-2016



Recorded value: 6000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: 2013 commencement explicit; continuation inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT exemption ceiling | 2017



Recorded value: 8000000; unit: HUF. Evidence status: observed_official_snapshot.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Commission pre2018 table and2018 national anchor.

Original source IDs: F_ECV17|HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S8acd9cc908cb](../sources.html#S8acd9cc908cb)



### VAT exemption ceiling | 2018



Recorded value: 8000000; unit: HUF. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; 2018 old value explicitly stated in December 2018 notice

Original source IDs: HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d)



### VAT exemption ceiling | 2019-2023



Recorded value: 12000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31; continuity between legal anchors inferred, not separately verified annually

Original source IDs: HUNV19|HUNV25



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT exemption ceiling | 2024



Recorded value: 12000000; unit: HUF. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; calendar-year turnover; Inherited dated field; old threshold explicitly identified in 2025 notice

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT exemption ceiling | 2025



Recorded value: 18000000; unit: HUF. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Retrospective effect; election deadline 28 February 2025.; See source for additional statutory conditions.; prior actual AND current expected/actual calendar-year turnover; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT statutory currency | 2010-2012



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Judgment quotes historical national law; carryback to2010 inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT statutory currency | 2013-2016



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: 2013 commencement explicit; continuation inferred.

Original source IDs: F_HUNV10



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT statutory currency | 2017



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: observed_official_snapshot.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Commission pre2018 table and2018 national anchor.

Original source IDs: F_ECV17|HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S8acd9cc908cb](../sources.html#S8acd9cc908cb)



### VAT statutory currency | 2018



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; 2018 old value explicitly stated in December 2018 notice

Original source IDs: HUNV19



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d)



### VAT statutory currency | 2019-2023



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31; continuity between legal anchors inferred, not separately verified annually

Original source IDs: HUNV19|HUNV25



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT statutory currency | 2024



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: See source for additional statutory conditions.; calendar-year turnover; Inherited dated field; old threshold explicitly identified in 2025 notice

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT statutory currency | 2025



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: observed_primary.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Retrospective effect; election deadline 28 February 2025.; See source for additional statutory conditions.; prior actual AND current expected/actual calendar-year turnover; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31

Original source IDs: HUNV25



Sources: [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



## Employer-charge relief





| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2025 | Qualifying employer-charge provision available = 1; no amount weighting. | 1.0000 | 0.1667 |



### Employer-charge provision available | 2010-2011



Recorded value: 1; unit: boolean. Evidence status: inferred_classification_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: <=20 workers outside rehabilitation levy, historical2011 anchor with2010 continuity. CLASSIFICATION: broad employer payroll/headcount levy scope; not necessarily an ordinary SSC rate discount. Review separately if parent restricts payroll to SSC.

Original source IDs: F_HUNP11



Sources: [S6d3169b1099f](../sources.html#S6d3169b1099f)



### Employer-charge provision available | 2012



Recorded value: 1; unit: boolean. Evidence status: inferred_classification_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: <=25 workers outside rehabilitation levy from2012. CLASSIFICATION: broad employer payroll/headcount levy scope; not necessarily an ordinary SSC rate discount. Review separately if parent restricts payroll to SSC.

Original source IDs: F_HUNP12



Sources: [Sc5a3e916d8d7](../sources.html#Sc5a3e916d8d7)



### Employer-charge provision available | 2013-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: KIVA firm-size-contingent replacement of employer social contribution plus CIT; bundled with micro, not an independent additive benefit.

Original source IDs: HUN13KIVA|HUN16LAW|HUNASZ|HUNK22|HUNK25



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S36de1a5aad1f](../sources.html#S36de1a5aad1f), [S41d0569762c0](../sources.html#S41d0569762c0), [S478ac0217ca4](../sources.html#S478ac0217ca4), [Sd0852b82fa90](../sources.html#Sd0852b82fa90)



## Administrative and audit relief





| Years | Calculation | Score | Contribution |

| --- | --- | --- | --- |

| 2010-2011 | Audit rule all_available; EUR turnover / EUR assets / employees = 322580.65 / unresolved / inapplicable / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.7561. (0.60*0.75609756 + 0.20*1 + 0.10*1 + 0.05*0) / 0.95 = 0.7933 | 0.7933 | 0.1322 |

| 2012 | Audit rule all_available; EUR turnover / EUR assets / employees = 645161.29 / unresolved / inapplicable / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.6078. (0.60*0.60784314 + 0.20*1 + 0.10*1 + 0.05*0) / 0.95 = 0.6997 | 0.6997 | 0.1166 |

| 2013 | Audit rule all_available; EUR turnover / EUR assets / employees = 645161.29 / unresolved / inapplicable / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.6078. (0.60*0.60784314 + 0.20*1 + 0.10*1 + 0.05*1) / 0.95 = 0.7523 | 0.7523 | 0.1254 |

| 2014-2024 | Audit rule all_available; EUR turnover / EUR assets / employees = 967741.94 / unresolved / inapplicable / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.5082. (0.60*0.50819672 + 0.20*1 + 0.10*1 + 0.05*1) / 0.95 = 0.6894 | 0.6894 | 0.1149 |

| 2025 | Audit rule all_available; EUR turnover / EUR assets / employees = 1935483.9 / unresolved / inapplicable / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.3407. (0.60*0.34065934 + 0.20*1 + 0.10*1 + 0.05*1) / 0.95 = 0.5836 | 0.5836 | 0.0973 |



### Audit exemption available | 2010-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit turnover limit | 2010-2011



Recorded value: 100000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit turnover limit | 2012-2013



Recorded value: 200000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit turnover limit | 2014-2024



Recorded value: 300000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit turnover limit | 2025



Recorded value: 600000000; unit: HUF. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit asset limit | 2010-2025



Recorded value: [blank]; unit: HUF. Evidence status: not_applicable.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Legally absent criterion, not unknown or zero. Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit employee limit | 2010-2025



Recorded value: 50; unit: persons. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Audit statutory currency | 2010-2025



Recorded value: HUF; unit: ISO_4217_or_statutory_reference_currency. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Saved audit-logic description | 2010-2025



Recorded value: Exempt if preceding TWO-year average revenue<=threshold AND average employees<=50; NO asset test; statutory excluded entities still audited.; unit: legal_joint_rule. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes.

Coding interpretation: Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown.

Original source IDs: F_HUNA12|F_HUNA|F_HUNA25



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Abridged accounts available | 2010-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes. Parameter definition: Size-based abbreviated financial statements or reduced statement set.

Coding interpretation: Size-based simplified annual accounts; 2010/11 official and current-law anchors.

Original source IDs: F_HUNA12|F_HUNA



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [Sb5f14ea28707](../sources.html#Sb5f14ea28707)



### Reduced filing frequency available | 2010-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes. Parameter definition: Size-based less frequent tax return filing; not merely instalment/payment relief.

Coding interpretation: Small-liability quarterly/annual VAT frequency;2012 legal anchor, backward2010-11 and forward continuity, not annual verification.

Original source IDs: F_HUNF12



Sources: [Sa2a6b5dc10eb](../sources.html#Sa2a6b5dc10eb)



### Size-conditioned cash recognition available | 2010-2012



Recorded value: 0; unit: boolean. Evidence status: scoped_inference_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes. Parameter definition: General small-corporation cash-based VAT liability or cash-income profit-tax recognition; not necessarily cash statutory accounts. Excludes sector-only schemes and duplicate micro-regime receipt records.

Coding interpretation: Ordinary corporate accrual accounts; general small-payer cash VAT first2013. EVA turnover-tax receipt records not counted again as an independent cash-accounting option.

Original source IDs: F_HUNA|F_HUNCASH13



Sources: [S1a04fd3c1184](../sources.html#S1a04fd3c1184), [S93734384bb01](../sources.html#S93734384bb01)



### Size-conditioned cash recognition available | 2013-2014



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes. Parameter definition: General small-corporation cash-based VAT liability or cash-income profit-tax recognition; not necessarily cash statutory accounts. Excludes sector-only schemes and duplicate micro-regime receipt records.

Coding interpretation: First2013 cash VAT option; not election in2012 for2013.

Original source IDs: F_HUNCASH13|F_OECDSME



Sources: [S34c5086d250b](../sources.html#S34c5086d250b), [S93734384bb01](../sources.html#S93734384bb01)



### Size-conditioned cash recognition available | 2015-2025



Recorded value: 1; unit: boolean. Evidence status: inferred_continuity.

Legal scope: Ordinary resident nonfinancial incorporated businesses; excludes sector-only and individual-only regimes. Parameter definition: General small-corporation cash-based VAT liability or cash-income profit-tax recognition; not necessarily cash statutory accounts. Excludes sector-only schemes and duplicate micro-regime receipt records.

Coding interpretation: General small-business VAT cash accounting,125m HUF initial ceiling; forward continuity from2015 questionnaire, threshold not carried as a new annual measurement.

Original source IDs: F_OECDSME



Sources: [S34c5086d250b](../sources.html#S34c5086d250b)



### Operative audit mapping | 2010-2025



Rule: all_available. Override turnover/assets/headcount/currency: [not applicable] / [not applicable] / [not applicable] / [not applicable]

Mapping interpretation: Exempt if preceding TWO-year average revenue<=threshold AND average employees<=50; NO asset test; statutory excluded entities still audited. Revenue AND employment, not two-of-three. Asset field is structural not_applicable, not unknown. KNOWN LAW / RULE SEMANTICS: turnover AND headcount, no asset limb. r*=min(turnoverEUR/1m,headcount/10). all_available used as all legally present criteria (NO ASSET criterion here, not NO HEADCOUNT). This extends the wording of the earlier no-headcount example but matches the implemented minimum-of-actual-limbs formula. Do not impute assets; review this semantic distinction. Non-size and filing conditions assumed satisfied; stable profile across statutory look-back periods. Not an actual population eligibility share.



Sources: [Sb5f14ea28707](../sources.html#Sb5f14ea28707), [Sa6e9ab67b239](../sources.html#Sa6e9ab67b239), [S1a04fd3c1184](../sources.html#S1a04fd3c1184)



## Broader legal-form additions



Only micro targeting, micro availability and VAT targeting can change. Corporate-rate, employer-charge and administrative components remain identical. Additional regimes are a menu across taxpayer types, not benefits cumulatively available to a firm.

Eligibility context comes from the saved clarified annual extension. The released broader input is the scoring record. Any unresolved selector remains missing rather than being resolved by an old candidate spell.



| Years | Micro-regime targeting calculation | Score |

| --- | --- | --- |

| 2010-2011 | max(corporate targeting 0.92537313, additional targeting 0.95384615) = 0.9538; additional ceiling EUR 48387.097, rule capped. | 0.9538 |

| 2012-2019 | max(corporate targeting 0.91176471, additional targeting 0.95384615) = 0.9538; additional ceiling EUR 48387.097, rule capped. | 0.9538 |

| 2020 | max(corporate targeting 0.23664122, additional targeting 0.95384615) = 0.9538; additional ceiling EUR 48387.097, rule capped. | 0.9538 |

| 2021 | max(corporate targeting 0.093655589, additional targeting 0.95384615) = 0.9538; additional ceiling EUR 48387.097, rule capped. | 0.9538 |

| 2022 | max(corporate targeting 0.093655589, additional targeting 0.9391435) = 0.9391; additional ceiling EUR 64800, rule capped. | 0.9391 |

| 2023 | max(corporate targeting 0.093655589, additional targeting 0.91759413) = 0.9176; additional ceiling EUR 89806.452, rule capped. | 0.9176 |

| 2024 | max(corporate targeting 0.093655589, additional targeting 0.90639034) = 0.9064; additional ceiling EUR 103277.42, rule capped. | 0.9064 |

| 2025 | max(corporate targeting 0.093655589, additional targeting 0.89882167) = 0.8988; additional ceiling EUR 112567.74, rule capped. | 0.8988 |



| Years | Micro-regime availability calculation | Score |

| --- | --- | --- |

| 2010-2025 | max(corporate availability 1, additional-regime availability 1) = 1.0000 | 1.0000 |



| Years | VAT targeting calculation | Score |

| --- | --- | --- |

| 2010-2012 | max(corporate targeting 0.98412698, additional targeting 0.98412698) = 0.9841; additional ceiling EUR 16129.032, rule capped. | 0.9841 |

| 2013-2016 | max(corporate targeting 0.98101266, additional targeting 0.98101266) = 0.9810; additional ceiling EUR 19354.839, rule capped. | 0.9810 |

| 2017-2018 | max(corporate targeting 0.97484277, additional targeting 0.97484277) = 0.9748; additional ceiling EUR 25806.452, rule capped. | 0.9748 |

| 2019-2024 | max(corporate targeting 0.96273292, additional targeting 0.96273292) = 0.9627; additional ceiling EUR 38709.677, rule capped. | 0.9627 |

| 2025 | max(corporate targeting 0.94512195, additional targeting 0.94512195) = 0.9451; additional ceiling EUR 58064.516, rule capped. | 0.9451 |



### MICRO additional legal forms | 2010



Regime IDs: HUN_EVA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_source_observation

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Sole entrepreneurs also eligible, with operating-history and activity restrictions. Gross receipts include VAT; ceiling exceeds selected general flat-rate-expense ceiling. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: EVA, includesKft/Bt;2011 continuity.



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S3175eb1e6e86](../sources.html#S3175eb1e6e86), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2011



Regime IDs: HUN_EVA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Sole entrepreneurs also eligible, with operating-history and activity restrictions. Gross receipts include VAT; ceiling exceeds selected general flat-rate-expense ceiling. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: EVA, includesKft/Bt;2011 continuity.



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S3175eb1e6e86](../sources.html#S3175eb1e6e86), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2012



Regime IDs: HUN_EVA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Higher than personal flat-rate ceiling; VAT-inclusive receipts. Ordinary status ends after ceiling exceeded. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S6385891853f7](../sources.html#S6385891853f7), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2013-2016



Regime IDs: HUN_EVA|HUN_old_KATA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Higher than personal flat-rate ceiling; VAT-inclusive receipts. Ordinary status ends after ceiling exceeded. Sole entrepreneurs and specified natural-person-owned partnerships. Monthly lump sum plus 40% on receipts above breakpoint. No gross-receipts eligibility ceiling. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.



Sources: [S240f1d534e6e](../sources.html#S240f1d534e6e), [S28af2e5a488d](../sources.html#S28af2e5a488d), [S48269f1bae60](../sources.html#S48269f1bae60), [S6385891853f7](../sources.html#S6385891853f7), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2017-2018



Regime IDs: HUN_EVA|HUN_old_KATA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Higher than personal flat-rate ceiling; VAT-inclusive receipts. Ordinary status ends after ceiling exceeded. Receipts breakpoint changes, not eligibility ceiling; later payer-concentration surcharge is not a hard revenue exit. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: EVA corporate-compatible entry; KATA6m/12m triggers are excess-tax thresholds, not entry ceilings. KIVA wider.2017-18 continuity.



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S478ac0217ca4](../sources.html#S478ac0217ca4), [S516327744d9c](../sources.html#S516327744d9c), [S6385891853f7](../sources.html#S6385891853f7), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sb2d38fdd911f](../sources.html#Sb2d38fdd911f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2019



Regime IDs: HUN_EVA|HUN_old_KATA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Incumbents retained after last election December2018; repeal January2020. Closed entry does not waive ceiling. Receipts breakpoint changes, not eligibility ceiling; later payer-concentration surcharge is not a hard revenue exit. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: Operative corporate EVA incumbent ceiling, includingKft/Bt. Sections2(4)-(5):30m statutory revenue, including VAT where prescribed; section3(1)(c):status ends day after exceeding ceiling. Section24 closes elections after20Dec2018, not incumbent entitlement. Repeal effective1Jan2020. Minimum applicable ordinary ceiling includes incumbents, so EVA30m rather than wider KIVA1bn; not a KATA excess-rate breakpoint.



Sources: [S28af2e5a488d](../sources.html#S28af2e5a488d), [S478ac0217ca4](../sources.html#S478ac0217ca4), [S516327744d9c](../sources.html#S516327744d9c), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2020



Regime IDs: HUN_old_KATA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_anchors_continuity

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Receipts breakpoint changes, not eligibility ceiling; later payer-concentration surcharge is not a hard revenue exit. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: KIVA corporate-compatible revenue AND balance-sheet entry ceiling plus<=50 employees. EVA remained operative for incumbents in2019 at30m, but was repealed1Jan2020; this2020 ceiling is the minimum applicable remaining ordinary regime ceiling.



Sources: [S478ac0217ca4](../sources.html#S478ac0217ca4), [S516327744d9c](../sources.html#S516327744d9c), [S7ebdef13c588](../sources.html#S7ebdef13c588), [S96c4a61f27c1](../sources.html#S96c4a61f27c1), [Sae6b954cfe8f](../sources.html#Sae6b954cfe8f), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76)



### MICRO additional legal forms | 2021



Regime IDs: HUN_old_KATA|HUN_flat_rate_expenses

Review / evidence: reviewed / official_source_observation

Selected additional ceiling EUR: 48387.097; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. Receipts breakpoint changes, not eligibility ceiling; later payer-concentration surcharge is not a hard revenue exit. General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment.

Corporate-menu conditions: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.



Sources: [S478ac0217ca4](../sources.html#S478ac0217ca4), [S516327744d9c](../sources.html#S516327744d9c), [S7ebdef13c588](../sources.html#S7ebdef13c588), [Sbe0af63f9a76](../sources.html#Sbe0af63f9a76), [Sc47afbb55d82](../sources.html#Sc47afbb55d82)



### MICRO additional legal forms | 2022



Regime IDs: HUN_flat_rate_expenses|HUN_new_KATA

Review / evidence: reviewed / official_dated_sources_full_year_entitlement_cohort_adjudication

Selected additional ceiling EUR: 64800; selector: additional_forms

Coding interpretation: Minimum across the full ordinary menu not resolved. Smaller ordinary entry test: prior-2021 receipts <=20088000; current-2022 ceiling 24000000. September former-KATA transition waives prior-year test for specified taxpayers; not a fabricated common ceiling. Operative from 1 September 2022; full-time sole entrepreneurs, generally no business payers except taxi exception. HUF18m excess-receipts rate breakpoint is NOT an eligibility ceiling. GAPS: Two different turnover test years and September KATA transition; do not force a single reviewed common 2022 ceiling. Parent adjudication: Minimum ordinary full-year receipts test governing an operative2022 cohort: HUF20088000 on2021 receipts, alongside the HUF24000000 forecast2022 test. The former-KATA transition waives the prior-year test for a specified cohort; it does not erase ordinary full-year eligibility. Not a universal ceiling on2022 receipts and not an invented annualization of a part-year limit. See IRINA_FINAL_ADJUDICATION_20261109.txt for source locators and qualifications.

Corporate-menu conditions: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0), [S516327744d9c](../sources.html#S516327744d9c), [S6e0decebda7e](../sources.html#S6e0decebda7e), [Sed10ea401616](../sources.html#Sed10ea401616), [Sf4223f1b5ecc](../sources.html#Sf4223f1b5ecc)



### MICRO additional legal forms | 2023



Regime IDs: HUN_flat_rate_expenses|HUN_new_KATA

Review / evidence: reviewed / official_source_observation

Selected additional ceiling EUR: 89806.452; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. Operative from 1 September 2022; full-time sole entrepreneurs, generally no business payers except taxi exception. HUF18m excess-receipts rate breakpoint is NOT an eligibility ceiling.

Corporate-menu conditions: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0), [S516327744d9c](../sources.html#S516327744d9c), [Sb2506e862733](../sources.html#Sb2506e862733), [Sc62b7f0c87a4](../sources.html#Sc62b7f0c87a4), [Sf4223f1b5ecc](../sources.html#Sf4223f1b5ecc)



### MICRO additional legal forms | 2024



Regime IDs: HUN_flat_rate_expenses|HUN_new_KATA

Review / evidence: reviewed / official_source_observation

Selected additional ceiling EUR: 103277.42; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. Operative from 1 September 2022; full-time sole entrepreneurs, generally no business payers except taxi exception. HUF18m excess-receipts rate breakpoint is NOT an eligibility ceiling.

Corporate-menu conditions: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0), [S516327744d9c](../sources.html#S516327744d9c), [Sc62b7f0c87a4](../sources.html#Sc62b7f0c87a4), [Sf4223f1b5ecc](../sources.html#Sf4223f1b5ecc)



### MICRO additional legal forms | 2025



Regime IDs: HUN_flat_rate_expenses|HUN_new_KATA

Review / evidence: reviewed / official_source_observation

Selected additional ceiling EUR: 112567.74; selector: additional_forms

Coding interpretation: Selected: HUN_flat_rate_expenses. General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. Operative from 1 September 2022; full-time sole entrepreneurs, generally no business payers except taxi exception. HUF18m excess-receipts rate breakpoint is NOT an eligibility ceiling.

Corporate-menu conditions: KIVA bundled payroll/cash-flow base, not conventional profit tax. Revenue AND assets ceiling AND <=50 entry employees; related-party aggregation. EVA no longer operative from2020.



Sources: [S32c1bb635638](../sources.html#S32c1bb635638), [S41d0569762c0](../sources.html#S41d0569762c0), [S516327744d9c](../sources.html#S516327744d9c), [S6185b405cd6f](../sources.html#S6185b405cd6f), [Sc62b7f0c87a4](../sources.html#Sc62b7f0c87a4), [Sf4223f1b5ecc](../sources.html#Sf4223f1b5ecc)



### MICRO annual eligibility context | 2010



Eligible forms: sole entrepreneur; eligible entities/partnerships also in corporate baseline; natural-person business

Availability / ceiling / currency / ceiling type: 1 / 15000000 / HUF / capped

Status: reviewed / official_source_observation



Sources: 



### MICRO annual eligibility context | 2011-2012



Eligible forms: sole entrepreneur; eligible entities/partnerships also in corporate baseline; natural-person business

Availability / ceiling / currency / ceiling type: 1 / 15000000 / HUF / capped

Status: reviewed / official_anchors_continuity



Sources: 



### MICRO annual eligibility context | 2013-2019



Eligible forms: sole entrepreneur; eligible entities/partnerships also in corporate baseline; sole entrepreneur; individual company; natural-person-only Bt/Kkt; natural-person business

Availability / ceiling / currency / ceiling type: 1 / 15000000 / HUF / capped

Status: reviewed / official_anchors_continuity



Sources: 



### MICRO annual eligibility context | 2020



Eligible forms: sole entrepreneur; individual company; natural-person-only Bt/Kkt; natural-person business

Availability / ceiling / currency / ceiling type: 1 / 15000000 / HUF / capped

Status: reviewed / official_anchors_continuity



Sources: 



### MICRO annual eligibility context | 2021



Eligible forms: sole entrepreneur; individual company; natural-person-only Bt/Kkt; natural-person business

Availability / ceiling / currency / ceiling type: 1 / 15000000 / HUF / capped

Status: reviewed / official_source_observation



Sources: 



### MICRO annual eligibility context | 2022



Eligible forms: natural-person business

Availability / ceiling / currency / ceiling type: 1 / 20088000 / HUF / capped

Status: reviewed / official_dated_sources_full_year_entitlement_cohort_adjudication



Sources: 



### MICRO annual eligibility context | 2023



Eligible forms: natural-person business

Availability / ceiling / currency / ceiling type: 1 / 27840000 / HUF / capped

Status: reviewed / official_source_observation



Sources: 



### MICRO annual eligibility context | 2024



Eligible forms: natural-person business

Availability / ceiling / currency / ceiling type: 1 / 32016000 / HUF / capped

Status: reviewed / official_source_observation



Sources: 



### MICRO annual eligibility context | 2025



Eligible forms: natural-person business

Availability / ceiling / currency / ceiling type: 1 / 34896000 / HUF / capped

Status: reviewed / official_source_observation



Sources: 



### VAT additional legal forms | 2010-2012



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 16129.032; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: Judgment quotes historical national law; carryback to2010 inferred.



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT additional legal forms | 2013-2016



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 19354.839; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: 2013 commencement explicit; continuation inferred.



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1)



### VAT additional legal forms | 2017



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 25806.452; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: Commission pre2018 table and2018 national anchor.



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S81030c84c5a1](../sources.html#S81030c84c5a1), [S8acd9cc908cb](../sources.html#S8acd9cc908cb)



### VAT additional legal forms | 2018



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 25806.452; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; 2018 old value explicitly stated in December 2018 notice



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S81030c84c5a1](../sources.html#S81030c84c5a1), [S8acd9cc908cb](../sources.html#S8acd9cc908cb)



### VAT additional legal forms | 2019-2023



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 38709.677; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: See source for additional statutory conditions.; prior/current calendar years; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31; continuity between legal anchors inferred, not separately verified annually



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S81030c84c5a1](../sources.html#S81030c84c5a1), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT additional legal forms | 2024



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 38709.677; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: See source for additional statutory conditions.; calendar-year turnover; Inherited dated field; old threshold explicitly identified in 2025 notice



Sources: [S7545851c4b4d](../sources.html#S7545851c4b4d), [S81030c84c5a1](../sources.html#S81030c84c5a1), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT additional legal forms | 2025



Regime IDs: HUN_domestic_VAT

Review / evidence: reviewed / inherited_official_history_form_scope_rechecked

Selected additional ceiling EUR: 58064.516; selector: equal_scores

Coding interpretation: Selected: HUN_domestic_VAT. Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. Frozen corporate comparison: same_general_menu_not_legal_form_effect.

Corporate-menu conditions: Retrospective effect; election deadline 28 February 2025.; See source for additional statutory conditions.; prior actual AND current expected/actual calendar-year turnover; Inherited dated field; explicit_effective_date; end clipped to next reviewed change or 2025-12-31



Sources: [S81030c84c5a1](../sources.html#S81030c84c5a1), [Sbc4be7299d86](../sources.html#Sbc4be7299d86)



### VAT annual eligibility context | 2010-2012



Eligible forms: domestic natural/legal taxable persons; eligible unincorporated businesses

Availability / ceiling / currency / ceiling type: 1 / 5000000 / HUF / capped

Status: reviewed / inherited_official_history_form_scope_rechecked



Sources: 



### VAT annual eligibility context | 2013-2016



Eligible forms: domestic natural/legal taxable persons; eligible unincorporated businesses

Availability / ceiling / currency / ceiling type: 1 / 6000000 / HUF / capped

Status: reviewed / inherited_official_history_form_scope_rechecked



Sources: 



### VAT annual eligibility context | 2017-2018



Eligible forms: domestic natural/legal taxable persons; eligible unincorporated businesses

Availability / ceiling / currency / ceiling type: 1 / 8000000 / HUF / capped

Status: reviewed / inherited_official_history_form_scope_rechecked



Sources: 



### VAT annual eligibility context | 2019-2024



Eligible forms: domestic natural/legal taxable persons; eligible unincorporated businesses

Availability / ceiling / currency / ceiling type: 1 / 12000000 / HUF / capped

Status: reviewed / inherited_official_history_form_scope_rechecked



Sources: 



### VAT annual eligibility context | 2025



Eligible forms: domestic natural/legal taxable persons; eligible unincorporated businesses

Availability / ceiling / currency / ceiling type: 1 / 18000000 / HUF / capped

Status: reviewed / inherited_official_history_form_scope_rechecked



Sources: 



## Unscored inputs and supplementary review history



The dossier retains the unscored residual administrative flag below. Detailed payroll classification, cash-accounting and candidate-regime reviews are available in the companion JSON/CSV inputs. They are historical supporting material and must not override later accepted annual inputs.



### Unscored other administrative relief | 2010-2025



Value: 1; status: inferred_continuity

This stored flag is not a seventh baseline component and carries zero additional weight.

Accounting Act96(1): simplified annual-report entities do not prepare separate management/business report. Distinct from abridged financial statements.



Sources: [Sb5f14ea28707](../sources.html#Sb5f14ea28707), [S1a04fd3c1184](../sources.html#S1a04fd3c1184)



## Additional-regime candidate inventory



These saved dated spells include retained and excluded candidates. A screening interval can delimit review scope without asserting constant law. Current annual adjudication governs the scores. Full source URLs and notes are in documentation_inputs/broader_regime_spells.json.



| Regime | Margin | Saved interval | Decision | Eligible forms | Conditions / coding reason |

| --- | --- | --- | --- | --- | --- |

| HUN_EVA | micro | 2010-01-01 to 2011-12-31 | retained | sole entrepreneur; eligible entities/partnerships also in corporate baseline | Sole entrepreneurs also eligible, with operating-history and activity restrictions. Gross receipts include VAT; ceiling exceeds selected general flat-rate-expense ceiling. |

| HUN_EVA | micro | 2012-01-01 to 2018-12-31 | retained | sole entrepreneur; eligible entities/partnerships also in corporate baseline | Higher than personal flat-rate ceiling; VAT-inclusive receipts. Ordinary status ends after ceiling exceeded. |

| HUN_EVA | micro | 2019-01-01 to 2019-12-31 | retained | sole entrepreneur; eligible entities/partnerships also in corporate baseline | Incumbents retained after last election December2018; repeal January2020. Closed entry does not waive ceiling. |

| HUN_old_KATA | micro | 2013-01-01 to 2016-12-31 | retained | sole entrepreneur; individual company; natural-person-only Bt/Kkt | Sole entrepreneurs and specified natural-person-owned partnerships. Monthly lump sum plus 40% on receipts above breakpoint. No gross-receipts eligibility ceiling. |

| HUN_old_KATA | micro | 2017-01-01 to 2021-12-31 | retained | sole entrepreneur; individual company; natural-person-only Bt/Kkt | Receipts breakpoint changes, not eligibility ceiling; later payer-concentration surcharge is not a hard revenue exit. |

| HUN_flat_rate_expenses | micro | 2010-01-01 to 2021-12-31 | retained | natural-person business | General sole-entrepreneur receipts ceiling; exclusive-retail higher ceiling not selected. Prior-year/current-year tests and time apportionment. |

| HUN_flat_rate_expenses | micro | 2022-01-01 to 2022-12-31 | retained | natural-person business | Smaller ordinary entry test: prior-2021 receipts <=20088000; current-2022 ceiling 24000000. September former-KATA transition waives prior-year test for specified taxpayers; not a fabricated common ceiling. |

| HUN_flat_rate_expenses | micro | 2023-01-01 to 2023-12-31 | retained | natural-person business | General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. |

| HUN_flat_rate_expenses | micro | 2024-01-01 to 2024-12-31 | retained | natural-person business | General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. |

| HUN_flat_rate_expenses | micro | 2025-01-01 to 2025-12-31 | retained | natural-person business | General ceiling: ten times annual Jan1 minimum wage. Previous-year test removed from 2023. Exclusive retail has higher ceiling. Do not use midyear wage change. |

| HUN_new_KATA | micro | 2022-01-01 to 2025-12-31 | retained | natural-person business | Operative from 1 September 2022; full-time sole entrepreneurs, generally no business payers except taxi exception. HUF18m excess-receipts rate breakpoint is NOT an eligibility ceiling. |

| HUN_domestic_VAT | vat | 2010-01-01 to 2012-12-31 | retained | domestic natural/legal taxable persons; eligible unincorporated businesses | Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. |

| HUN_domestic_VAT | vat | 2013-01-01 to 2016-12-31 | retained | domestic natural/legal taxable persons; eligible unincorporated businesses | Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. |

| HUN_domestic_VAT | vat | 2017-01-01 to 2018-12-31 | retained | domestic natural/legal taxable persons; eligible unincorporated businesses | Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. |

| HUN_domestic_VAT | vat | 2019-01-01 to 2024-12-31 | retained | domestic natural/legal taxable persons; eligible unincorporated businesses | Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. |

| HUN_domestic_VAT | vat | 2025-01-01 to 2025-12-31 | retained | domestic natural/legal taxable persons; eligible unincorporated businesses | Vamos, natural-person trader: general small-business exemption. Higher 2025 HUF18m applies across forms; KATA excess-tax breakpoint is unrelated to VAT eligibility. |



## Source catalogue



### S1a04fd3c1184



[https://njt.jog.gov.hu/jogszabaly/2000-100-00-00](https://njt.jog.gov.hu/jogszabaly/2000-100-00-00)

Saved title: Accounting Act C/2000

Saved locator: sections 9, 155(3), legislative footnotes

Recorded access date: 2026-10-28



### S1d9a0f93d621



[https://data-explorer.oecd.org/](https://data-explorer.oecd.org/)

Saved title: OECD corporate tax database, frozen parent v2 extract

Saved locator: DSD_TAX_CIT@DF_CIT(2.0); CIT, S1311, ST/TA; 2010-2025

Recorded access date: 2026-10-28



### S240f1d534e6e



[https://nav.gov.hu/print/sajtoszoba/hirek/Jo_dontes_20150625](https://nav.gov.hu/print/sajtoszoba/hirek/Jo_dontes_20150625)

Saved title: NAV: Jo dontes, 25 June 2015

Saved locator: KIVA and KATA explanatory paragraphs | NAV 25 June 2015

Recorded access date: 2026-10-28 | 2026-11-09



### S28af2e5a488d



[https://njt.jog.gov.hu/jogszabaly/2002-43-00-00](https://njt.jog.gov.hu/jogszabaly/2002-43-00-00)

Saved title: Act XLIII/2002 final consolidation and legislative footnotes | EVA Act XLIII/2002, final operative consolidation dated21December2018

Saved locator: Sections2(2)(c)-(f),2(4)-(5),3(1)(c),24; repeal footnote1 | section 2(2), footnote 7: replaced by Act CXVI/2009 section 31(1); footnote 1: repeal by Act LXXIII/2019 section 36 | sections 2(2)(a), 2(4)-(5), 3; repeal footnote

Recorded access date: 2026-10-28 | 2026-11-09



### S3175eb1e6e86



[https://nav.gov.hu/pfile/file?path=%2Fsajtoszoba%2Fhirek%2FLd_Hirek%2FA_tarsasagiado-_az_szja-_es_az_evabevallasok_tapasztalatai](https://nav.gov.hu/pfile/file?path=%2Fsajtoszoba%2Fhirek%2FLd_Hirek%2FA_tarsasagiado-_az_szja-_es_az_evabevallasok_tapasztalatai)

Saved title: NAV 2010 tax-return review, 13 September 2011

Saved locator: 2010 return review, EVA section p14 | p14 EVA

Recorded access date: 2026-10-28 | 2026-11-09



### S32c1bb635638



[https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2022%2F92.-informacios-fuzet---a-kisvallalati-ado-szabalyozasa](https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2022%2F92.-informacios-fuzet---a-kisvallalati-ado-szabalyozasa)

Saved title: NAV: KIVA 2022 booklet

Saved locator: pp2-5

Recorded access date: 2026-10-28



### S34c5086d250b



[https://www.oecd.org/content/dam/oecd/en/publications/reports/2015/09/taxation-of-smes-in-oecd-and-g20-countries_g1g59f77/9789264243507-en.pdf](https://www.oecd.org/content/dam/oecd/en/publications/reports/2015/09/taxation-of-smes-in-oecd-and-g20-countries_g1g59f77/9789264243507-en.pdf)

Saved title: OECD Taxation of SMEs 2015 | OECD Taxation of SMEs in OECD and G20 Countries (2015) | OECD Taxation of SMEs2015 | Taxation of SMEs in OECD and G20 Countries2015

Saved locator: Chapter4 tables4.2 and4.8, printed97 and126; PDF pages98 and127 zero-based | Chapter4, tables4.2,4.6,4.7,4.8 | Tables 4.2 pp97-98, 4.8 p126; table4.8 rendered and visually inspected | tables4.2,4.6,4.7 pp97-113

Recorded access date: 2026-10-28 | 2026-11-09



### S36de1a5aad1f



[https://nav.gov.hu/pfile/file?path=/nyomtatvanyok/letoltesek/nyomtatvanykitolto_programok/archiv_programok/nyomtkitolto_2013/13kiva/13KIVA_kitoltesi_utmutato](https://nav.gov.hu/pfile/file?path=/nyomtatvanyok/letoltesek/nyomtatvanykitolto_programok/archiv_programok/nyomtkitolto_2013/13kiva/13KIVA_kitoltesi_utmutato)

Saved title: NAV instructions for 13KIVA (2013 tax return)

Saved locator: printed p3, eligibility conditions; document is the 2013 return instruction

Recorded access date: 2026-10-28



### S41d0569762c0



[https://2020-2025.kormany.hu/nemzetgazdasagi-miniszterium/kiva?Hash=00a4cab4ebb5fc9b59a4b638f6b13d7&pageType=static_page](https://2020-2025.kormany.hu/nemzetgazdasagi-miniszterium/kiva?Hash=00a4cab4ebb5fc9b59a4b638f6b13d7&pageType=static_page)

Saved title: Hungarian government: KIVA 2025

Saved locator: eligibility paragraph

Recorded access date: 2026-10-28



### S478ac0217ca4



[https://nav.gov.hu/pfile/file?path=/kozadat/altalanos_kozzeteteli_lista/3_1_a_mukodes_torvenyessege_ellenorzesek/asz_ellenorzesei/ld_az_allami_szamvevoszek_ellenorzesei_ld/asz-jelentes-a-nav-ellenorzeserol---a-nav-kisadozo-vallalkozasok-teteles-adojaval-es-a-kisvallalati-adoval-valamint-egyeb-feladataival-kapcsolatos-tevekenysegenek-ellenorzese](https://nav.gov.hu/pfile/file?path=/kozadat/altalanos_kozzeteteli_lista/3_1_a_mukodes_torvenyessege_ellenorzesek/asz_ellenorzesei/ld_az_allami_szamvevoszek_ellenorzesei_ld/asz-jelentes-a-nav-ellenorzeserol---a-nav-kisadozo-vallalkozasok-teteles-adojaval-es-a-kisvallalati-adoval-valamint-egyeb-feladataival-kapcsolatos-tevekenysegenek-ellenorzese)

Saved title: State Audit Office report 22002 on NAV KATA and KIVA administration

Saved locator: State Audit Office report22002, p7, 2017-20 period | p7: audited period 2017-2020

Recorded access date: 2026-10-28 | 2026-11-09



### S48269f1bae60



[https://njt.jog.gov.hu/jogszabaly/2012-147-00-00.10](https://njt.jog.gov.hu/jogszabaly/2012-147-00-00.10)

Saved title: Act CXLVII/2012, consolidation effective 1 January 2014

Saved locator: 2014 consolidation; sections 3 and 8(6) | sections 3; 7(4); 8(1),(2),(4a),(6); 9(2); 16(1)-(3); 19(5)(a),(h); 20(1); 21; 30(3)

Recorded access date: 2026-10-28 | 2026-11-09



### S516327744d9c



[https://nav.gov.hu/ado/katas-voltam/gyakran-ismetelt-kerdesek/uj-kataval-kapcsolatos-gyakran-ismetelt-kerdesek](https://nav.gov.hu/ado/katas-voltam/gyakran-ismetelt-kerdesek/uj-kataval-kapcsolatos-gyakran-ismetelt-kerdesek)

Saved title: Not recorded

Saved locator: new KATA FAQs

Recorded access date: 2026-11-09



### S6185b405cd6f



[https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F25SZJA%2F25szja-kitoltesi-utmutato](https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F25SZJA%2F25szja-kitoltesi-utmutato)

Saved title: Not recorded

Saved locator: 2025 return instructions

Recorded access date: 2026-11-09



### S6385891853f7



[https://njt.jog.gov.hu/jogszabaly/2002-43-00-00.32](https://njt.jog.gov.hu/jogszabaly/2002-43-00-00.32)

Saved title: Act XLIII/2002 (EVA), consolidation effective 1 January 2016

Saved locator: sections 2(2)-(7), 4(2)-(3), 9(1)-(2)

Recorded access date: 2026-10-28



### S6d3169b1099f



[https://nav.gov.hu/pfile/file?path=%2Fkiadvanyok%2FKorabbi_evek_kiadvanyai%2FADOVLAG%2Fld_tartalmak_cikkek%2Fld_adovilag_2011%2Fcikk2011_07Honlapra.pdf](https://nav.gov.hu/pfile/file?path=%2Fkiadvanyok%2FKorabbi_evek_kiadvanyai%2FADOVLAG%2Fld_tartalmak_cikkek%2Fld_adovilag_2011%2Fcikk2011_07Honlapra.pdf)

Saved title: NAV2011 rehabilitation contribution explanation | NAV2011 vocational-training contribution guide

Saved locator: employer liability and amount | p3 own-worker training

Recorded access date: 2026-10-28



### S6e0decebda7e



[https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2022%2F03.-informacios-fuzet---az-egyeni-vallalkozok-szja--es-jarulekkotelezettsege](https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2022%2F03.-informacios-fuzet---az-egyeni-vallalkozok-szja--es-jarulekkotelezettsege)

Saved title: Not recorded

Saved locator: 2022 entrepreneur booklet, p20 onward

Recorded access date: 2026-11-09



### S7545851c4b4d



[https://nav.gov.hu/print/ado/afa/Tajekoztato_20181214](https://nav.gov.hu/print/ado/afa/Tajekoztato_20181214)

Saved title: NAV: VAT exemption threshold change from 2019

Saved locator: Act LXXXII/2018 sections 57 and 60 | Frozen corporate East VAT rows; exact source IDs/notes preserved in corporate_vat_snapshot.csv

Recorded access date: 2026-10-28



### S7ebdef13c588



[https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtatvanykitolto_2010%2F1053%2F1053](https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtatvanykitolto_2010%2F1053%2F1053)

Saved title: Not recorded

Saved locator: 2010 return instructions, flat-rate taxation

Recorded access date: 2026-11-09



### S81030c84c5a1



[https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62016CJ0566](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62016CJ0566)

Saved title: CJEU Vamos judgment C-566/16

Saved locator: Domestic exemption and natural-person form scope; see country note | Frozen corporate East VAT rows; exact source IDs/notes preserved in corporate_vat_snapshot.csv | paragraphs 14-15

Recorded access date: 2026-10-28 | 2026-11-09



### S8acd9cc908cb



[https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52018SC0009](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52018SC0009)

Saved title: European Commission SME VAT impact assessment

Saved locator: Annex 9 national threshold table | Frozen corporate East VAT rows; exact source IDs/notes preserved in corporate_vat_snapshot.csv

Recorded access date: 2026-10-28



### S93734384bb01



[https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtkitolto_2013%2F1365%2F1365_Kitoltes_utmutato](https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtkitolto_2013%2F1365%2F1365_Kitoltes_utmutato)

Saved title: NAV2013 VAT return instructions

Saved locator: Penzforgalmi elszamolas

Recorded access date: 2026-10-28



### S96c4a61f27c1



[https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2020/92._informacios_fuzet_-_A_kisvallalati_ado_szabalyozasa](https://nav.gov.hu/pfile/file?path=/ugyfeliranytu/nezzen-utana/inf_fuz/2020/92._informacios_fuzet_-_A_kisvallalati_ado_szabalyozasa)

Saved title: NAV: KIVA 2020 information booklet 92

Saved locator: eligibility and rate sections

Recorded access date: 2026-10-28



### Sa13341d4ebbb



[https://ngmszakmaiteruletek.kormany.hu/download/e/f9/23000/Restoring%20the%20Competitiveness%20of%20the%20Hungarian%20Tax%20System%20in%20the%202010s.pdf](https://ngmszakmaiteruletek.kormany.hu/download/e/f9/23000/Restoring%20the%20Competitiveness%20of%20the%20Hungarian%20Tax%20System%20in%20the%202010s.pdf)

Saved title: Hungarian Ministry: tax reform retrospective

Saved locator: p38 corporate taxation

Recorded access date: 2026-10-28



### Sa2a6b5dc10eb



[https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtatvanykitolto_2012%2F1265%2F1265_Kitoltesi_utmutato](https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Farchiv_programok%2Fnyomtatvanykitolto_2012%2F1265%2F1265_Kitoltesi_utmutato)

Saved title: NAV2012 VAT return instructions

Saved locator: frequency and period codes

Recorded access date: 2026-10-28



### Sa6e9ab67b239



[https://mklk.hu/hivatalos-lapok/A134rVpmacUFSiKcmcFP673cf010b55eb/dokumentumok/511504a912d5395ce0c7f9219015f4dcef4054ae/letoltes](https://mklk.hu/hivatalos-lapok/A134rVpmacUFSiKcmcFP673cf010b55eb/dokumentumok/511504a912d5395ce0c7f9219015f4dcef4054ae/letoltes)

Saved title: Official Gazette 2024 accounting amendments

Saved locator: Act LV/2024 section 176(17)

Recorded access date: 2026-10-28



### Sae6b954cfe8f



[https://akadalymentes.2015-2019.kormany.hu/hu/hirek/a-parlament-elfogadta-az-adotorvenyek-modositasarol-es-a-bevandorlasi-kulonadorol-szolo-torvenyjavaslatot](https://akadalymentes.2015-2019.kormany.hu/hu/hirek/a-parlament-elfogadta-az-adotorvenyek-modositasarol-es-a-bevandorlasi-kulonadorol-szolo-torvenyjavaslatot)

Saved title: Government: enacted2019 tax amendments

Saved locator: KIVA paragraph

Recorded access date: 2026-10-28



### Sb2506e862733



[https://nav.gov.hu/ado/szja/A_minimalber_es_a_garantalt_berminimum_december_1-jei_emelkedesevel_az_adokotelezettsegek_is_valtoznak](https://nav.gov.hu/ado/szja/A_minimalber_es_a_garantalt_berminimum_december_1-jei_emelkedesevel_az_adokotelezettsegek_is_valtoznak)

Saved title: Not recorded

Saved locator: 2023 minimum wage change

Recorded access date: 2026-11-09



### Sb2d38fdd911f



[https://2010-2014.kormany.hu/hu/gyik/a-megujulo-magyarorszag-adorendszere](https://2010-2014.kormany.hu/hu/gyik/a-megujulo-magyarorszag-adorendszere)

Saved title: Government 2012 tax reforms FAQ

Saved locator: 2012 reform explanation, EVA section | EVA

Recorded access date: 2026-10-28 | 2026-11-09



### Sb5f14ea28707



[https://2010-2014.kormany.hu/download/2/30/31000/KKV_evkonyv_2010-2011_egyben_honlapra.pdf](https://2010-2014.kormany.hu/download/2/30/31000/KKV_evkonyv_2010-2011_egyben_honlapra.pdf)

Saved title: Government SME yearbook 2010-2011

Saved locator: section 1.3.3.2, p33

Recorded access date: 2026-10-28



### Sbc4be7299d86



[https://nav.gov.hu/print/ado/afa/tajekoztato-az-alanyi-adomentesseg-valasztasara-jogosito-ertekhatar-emeleserol](https://nav.gov.hu/print/ado/afa/tajekoztato-az-alanyi-adomentesseg-valasztasara-jogosito-ertekhatar-emeleserol)

Saved title: NAV: VAT exemption threshold increase, 29 January 2025

Saved locator: Frozen corporate East VAT rows; exact source IDs/notes preserved in corporate_vat_snapshot.csv | opening and conditions

Recorded access date: 2026-10-28



### Sbe0af63f9a76



[https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F21szja%2F21szja-kitoltesi-utmutato](https://nav.gov.hu/pfile/file?path=%2Fnyomtatvanyok%2Fletoltesek%2Fnyomtatvanykitolto_programok%2Fnyomtatvanykitolto_programok_nav%2F21szja%2F21szja-kitoltesi-utmutato)

Saved title: Not recorded

Saved locator: 2021 return instructions

Recorded access date: 2026-11-09



### Sc47afbb55d82



[https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2021%2F92._informacios_fuzet_-_A_kisvallalati_ado_szabalyozasa](https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Fnezzen-utana%2Finf_fuz%2F2021%2F92._informacios_fuzet_-_A_kisvallalati_ado_szabalyozasa)

Saved title: NAV: KIVA 2021 booklet

Saved locator: sections 2(a), 2(c), 2(e)

Recorded access date: 2026-10-28



### Sc5a3e916d8d7



[https://njt.jog.gov.hu/jogszabaly/2011-191-00-00.2](https://njt.jog.gov.hu/jogszabaly/2011-191-00-00.2)

Saved title: ActCXCI/2011 original2012 consolidation

Saved locator: sections23-24

Recorded access date: 2026-10-28



### Sc62b7f0c87a4



[https://nav.gov.hu/ado/szja/Kedvezo_valtozasok_2023-tol_az_egyeni_vallalkozok_atalanyadozasaban](https://nav.gov.hu/ado/szja/Kedvezo_valtozasok_2023-tol_az_egyeni_vallalkozok_atalanyadozasaban)

Saved title: Not recorded

Saved locator: changes from 1 January 2023

Recorded access date: 2026-11-09



### Sd0852b82fa90



[https://njt.jog.gov.hu/jogszabaly/2012-147-00-00.12](https://njt.jog.gov.hu/jogszabaly/2012-147-00-00.12)

Saved title: Act CXLVII/2012, consolidation effective 1 January 2016

Saved locator: sections 3; 8; 16(1)-(3); 19(5)(a),(h); 20(1); 21(1)-(2)

Recorded access date: 2026-10-28



### Sed10ea401616



[https://nav.gov.hu/szja/tajekoztatok/kedvezo-valtozasok-2022-tol-az-egyeni-vallalkozok-atalanyadozasaban](https://nav.gov.hu/szja/tajekoztatok/kedvezo-valtozasok-2022-tol-az-egyeni-vallalkozok-atalanyadozasaban)

Saved title: Not recorded

Saved locator: section I.1 and I.2

Recorded access date: 2026-11-09



### Sf4223f1b5ecc



[https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Ffiataloknak%2Fdiakevek%2Fvegzos-diakoknak-adozasi-utmutato](https://nav.gov.hu/pfile/file?path=%2Fugyfeliranytu%2Ffiataloknak%2Fdiakevek%2Fvegzos-diakoknak-adozasi-utmutato)

Saved title: Not recorded

Saved locator: 2024 business comparison table

Recorded access date: 2026-11-09


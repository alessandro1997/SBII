# Two worked SBII examples

These examples reconstruct released policy-index values, not empirical estimates or simulated firm data. Values are rounded here; calculations use full precision. No legal rules were newly verified for this guide.

## 1. France, 2023: from legal rules to the corporate-compatible SBII

The corporate-rate input is the 25% ordinary headline rate minus the 15% SME rate on the first EUR42,500 of qualifying profit: a 10-percentage-point differential. The saved scope includes the EUR10 million turnover and paid-up-capital/ownership conditions. This is not a whole-base notch or a tax saving for every company.

The micro-regime flags are zero for the retained entity-level corporate-tax scope. Personal-business and owner-taxed regimes are not silently treated as corporate-profit replacements.

The VAT input is EUR36,800, the retained ordinary services base/entry ceiling. It is the minimum ordinary activity-category ceiling, not the ceiling for every sector, a tolerance threshold or a firm-weighted average. The reference denominator is EUR1 million.

Employer relief is binary availability of a retained size-conditioned employer-charge rule, including employer overtime deductions. A value of one is not a 100% payroll subsidy and does not imply that every firm qualifies.

The audit limits are EUR8 million turnover, EUR4 million assets and 50 employees under the recorded two-of-three rule. Dividing by the common EUR1 million / EUR0.5 million / 10-worker profile gives (8, 8, 5). The median boundary is 8, so audit targeting is 1/(1+8). Abridged accounts, reduced filing and the retained cash-bookkeeping route are each coded one. The latter permits within-year cash records with year-end adjustment, not purely cash-basis taxable profit.

| Component | Calculation | Score | Contribution (score / 6) |
|---|---|---:|---:|
| Corporate rate preference | clip(10 / 20, 0, 1) = 0.5000 | 0.50000000 | 0.08333333 |
| Micro-regime targeting | Source-coded absence: score = 0; no ceiling is imputed. | 0.00000000 | 0.00000000 |
| Micro-regime availability | Availability indicator = 0 | 0.00000000 | 0.00000000 |
| VAT targeting | 36800 EUR / 1 = EUR 36800; 1 / (1 + 36800 / 1000000) = 0.9645 | 0.96450617 | 0.16075103 |
| Employer-charge relief | Qualifying employer-charge provision available = 1; no amount weighting. | 1.00000000 | 0.16666667 |
| Administrative and audit relief | Audit rule two_of_three; EUR turnover / EUR assets / employees = 8000000 / 4000000 / 50; normalized by 1000000 / 500000 / 10; audit subscore = 0.1111. (0.60*0.11111111 + 0.20*1 + 0.10*1 + 0.05*1) / 0.95 = 0.4386 | 0.43859649 | 0.07309942 |

**SBII = 0.48385044**, the sum of the six contributions. Zeros remain in the denominator. The 20-percentage-point corporate-rate scale and administrative subweights are explicit construction conventions, not estimated behavioural parameters.

Group, ownership, transition and multi-year audit conditions remain in the underlying notes. Scoring the common reference profile does not erase those qualifications. Some annual inputs use inferred continuity; see the [France dossier](documentation/countries/FRA.md).

## 2. Italy, 2023: why the broader index differs

In the corporate-compatible scope, the retained micro-replacement and small-business VAT components are zero. The broader companion additionally admits eligible natural persons. Its micro-regime ceiling is the EUR85,000 forfettario entry limit; the EUR100,000 immediate-exit threshold is not substituted for entry eligibility.

The broader VAT selector uses EUR30,000 for surviving eligible vantaggio incumbents. This regime is closed to new entrants; continuation is conditional. Its actual-cost cash-profit treatment does not qualify as the retained micro-income replacement. Thus the micro and VAT scores need not refer to the same regime or a jointly claimable package.

| Component | Corporate-compatible | Broader | Reason |
|---|---:|---:|---|
| Corporate rate preference | 0.00000000 | 0.00000000 | Unchanged across scopes |
| Micro-regime targeting | 0.00000000 | 0.92165899 | 1 / (1 + 85000 / 1000000), additional natural-person regime |
| Micro-regime availability | 0.00000000 | 1.00000000 | Union availability: max(0, 1) |
| VAT targeting | 0.00000000 | 0.97087379 | 1 / (1 + 30000 / 1000000), qualifying incumbent VAT menu |
| Employer-charge relief | 1.00000000 | 1.00000000 | Unchanged across scopes |
| Administrative and audit relief | 0.47368421 | 0.47368421 | Unchanged across scopes |

Corporate-compatible SBII: **0.24561404**. Broader SBII: **0.72770283**. Difference: **0.48208880**.

This difference measures the expanded legal-form menu. It is not evidence of a larger realized tax subsidy, and it does not imply that CompNet firms qualify for natural-person regimes. Source-backed continuity remains qualified in the [Italy dossier](documentation/countries/ITA.md).

## Source bundles and saved locators

The following are the sources attached to these annual records. Titles and locators are copied from saved metadata; they are not newly checked citations. Each country dossier retains the parameter-specific mapping.

- **S05f95d43d14e**: [Italian Parliament Finance Committee13April2010](https://documenti.camera.it/leg16/resoconti/commissioni/bollettini/pdf/2010/04/13/leg.16.bol0308.data20100413.pdf). Saved locator: Description of minimi tax base.
- **S062e7d185c84**: [Law55/2019 conversion of DL32/2019](https://def.giustiziatributaria.gov.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getArticolo&articolo=Allegato&codiceOrdinamento=600000000000000&id=%7BE5316E0D-A41A-413D-B08A-7A22164AD1DD%7D). Saved locator: Article2-bis; Civil Code2477.
- **S1487bd63eddf**: [Explanatory note on self-certified exemption](https://www.lavoro.gov.it/temi-e-priorita-disabilita-e-non-autosufficienza/focus/nota-esplicativa-esonero-autocertificato). Saved locator: Distinction between article5(3) partial and5(3bis) high-risk exemptions.
- **S152f71e0891c**: [Budget2026 dossier, existing-law description dated2025-11-03](https://documenti.camera.it/leg19/dossier/pdf/ID0014vol2.pdf). Saved locator: Printed page47 / PDFpage54, existing article4(3)-(4) description, not proposed2026 extension.
- **S17169a1d6c7d**: [Italian Ministry of Finance analysis of2015PITreturns](https://www1.finanze.gov.it/finanze/analisi_stat/public/v_4_0_0/contenuti/analisi_dati_2015_irpef.pdf?d=1615465800). Saved locator: Section6 Regime fiscale di vantaggio.
- **S18bcc720e69f**: [Circular136/2001](https://servizi2.inps.it/servizi/Bussola/VisualizzaDoc.aspx?Accessibile=yes&sVirtualURL=%2FCircolari%2FCircolare+numero+136+del+10-7-2001.htm). Saved locator: Section4 and annex D.Lgs151/2001article4(3)-(4).
- **S19b1c78c830a**: [DGFiP official examination source documents 2025](https://www.economie.gouv.fr/files/files/directions_services/rejoignez-nous/DGFiP/recrutement-par-concours/categorie-B_bac/controleur-finances-publiques/2025_03_Fisca_professionnelle.pdf?v=1743754190). Saved locator: Document 4, BOI-BAREME-000036, printed p.9.
- **S1b9355b36b24**: [BOFiP micro exclusions and EURL exception](https://bofip.impots.gouv.fr/bofip/1788-PGP.html/identifiant=BOI-BIC-DECLA-10-20-20180601). Saved locator: Paragraph10.
- **S2a307a6b3e17**: [Historical L123-25](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000024039855/2011-09-01). Saved locator: Version effective 19 May 2011.
- **S34c5086d250b**: [OECD Taxation of SMEs 2015 / OECD Taxation of SMEs in OECD and G20 Countries (2015) / OECD Taxation of SMEs2015 / Taxation of SMEs in OECD and G20 Countries2015](https://www.oecd.org/content/dam/oecd/en/publications/reports/2015/09/taxation-of-smes-in-oecd-and-g20-countries_g1g59f77/9789264243507-en.pdf). Saved locator: Chapter4 tables4.2 and4.8, printed97 and126; PDF pages98 and127 zero-based | Chapter4, tables4.2,4.6,4.7,4.8 | Tables 4.2 pp97-98, 4.8 p126; table4.8 rendered and visually inspected | tables4.2,4.6,4.7 pp97-113.
- **S385805c8cfa6**: [Labour Ministry disability employment obligation](https://travail-emploi.gouv.fr/lobligation-demploi-des-travailleurs-handicapes-oeth). Saved locator: 2018law effective2020; scope and contribution.
- **S412966eb6373**: [BOFiP historical reduced SME rate eligibility](https://bofip.impots.gouv.fr/bofip/2062-PGP.html/identifiant=BOI-IS-LIQ-20-10-20120912). Saved locator: Paragraphs 1-30.
- **S69b2a6724cd0**: [BOFiP simplified VAT annual declaration](https://bofip.impots.gouv.fr/bofip/2421-PGP.html/identifiant=BOI-TVA-DECLA-20-20-30-20-20120912). Saved locator: Paragraph20; annual CA12/CA12E.
- **S6b96e931edb9**: [BOFiP normal corporate rate and legislative path](https://bofip.impots.gouv.fr/bofip/2066-PGP.html/identifiant=BOI-IS-LIQ-10-20180801). Saved locator: Paragraph1; trajectory announced in2018, later amended.
- **S725f0d1c8851**: [BOFiP all-legal-form VAT franchise scope, 2012 version](https://bofip.impots.gouv.fr/bofip/849-PGP.html/identifiant=BOI-TVA-DECLA-40-10-10-20120912). Saved locator: Paragraphs1,10,30.
- **S72b2d8690e9c**: [European Commission Italy SME VAT rules2025 / Italy SME VAT rules](https://sme-vat-rules.ec.europa.eu/national-vat-rules/italy-sme-rules_en). Saved locator: Domestic natural-person regime | Domestic scheme legal forms.
- **S732dc79b0875**: [Circular44/E2012](https://def.giustiziatributaria.gov.it/DocTribFrontend/getPrassiDetail.do?id=%7B4D14F5FE-4973-477D-887A-7542219C6D1F%7D). Saved locator: New cash VAT and predecessor.
- **S73d30bf132f3**: [Circular1/2018 VolumeIII](https://www.gdf.gov.it/it/gdf-comunica/documenti-e-pubblicazioni/circolari/357600-del-27-novembre-2017/volume-iii/%40%40download/file_principale). Saved locator: Chapter2, p47; DPR600/1973 articles13,14,18.
- **S73eb5053bf72**: [Decree 2019-514 Article 1](https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000038505944). Saved locator: May 2019 thresholds.
- **S751a68311380**: [DGFiP VAT thresholds2023 table / DGFiP franchise threshold table, 24May2023](https://bofip.impots.gouv.fr/bofip/9368-PGP.html/identifiant=BOI-BAREME-000036-20230524). Saved locator: I franchise table | I, ordinary goods/services rows.
- **S7ffa32f00944**: [DL16/2012 dossier](https://documenti.camera.it/leg16/dossier/Testi/D12016d.htm). Saved locator: Quarterly VAT settlement thresholds.
- **S84b354f85600**: [Legislative Decree139/2015 Article12](https://www.normattiva.it/atto/caricaDettaglioAtto?atto.articolo.numero=12&atto.articolo.sottoArticolo=1&atto.articolo.tipoArticolo=0&atto.codiceRedazionale=15G00153&atto.dataPubblicazioneGazzetta=2015-09-04). Saved locator: Article12(1).
- **S8c54191b1e7f**: [DGFiP VAT thresholds2013-2022 historical table / DGFiP historical franchise threshold table, 2020 version](https://bofip.impots.gouv.fr/bofip/9368-PGP.html/identifiant=BOI-BAREME-000036-20200129). Saved locator: I franchise table | I, columns2013,2014-2016,2017-2019,2020-2022.
- **S956d44ee0fb1**: [DGFiP business-income regime inventory / DGFiP corporate and personal taxable results: complete regime options](https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes). Saved locator: Corporate obligations and RSI/RN sections | Micro-BIC/micro-BNC versus reel regimes.
- **S99e156e9b40d**: [Code de commerce general business accounting duties](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000005634379/LEGISCTA000006146025/). Saved locator: Articles L123-16 and L123-25.
- **S9b521e9ef43e**: [Civil Code2435-ter version from2024-09-25](https://def.finanze.it/DocTribFrontend/getAttoNormativoDetail.do?ACTION=getArticolo&codiceOrdinamento=0000000000024359999900003000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&id=%7B9E93F1BE-06AE-4F24-8E9D-B838F7E0C2E6%7D). Saved locator: Article2435-ter; amendment D.Lgs125/2024 art16.
- **S9b7d5abcca7d**: [Revenue Agency Circular32/E5December2023](https://def.finanze.it/DocTribFrontend/getPrassiDetail.do?id=%7B93911C48-035E-4FE4-B79D-4E5E2D1B1E43%7D). Saved locator: Law197/2022article1(54), access/permanence.
- **Sb0ee455b3a1a**: [Law68of12March1999 original published statute](https://www.lavoro.gov.it/sites/default/files/documenti-e-norme/normative/Documents/1999/19990312_L_68.pdf). Saved locator: Articles3and5(3), PDFpp2and4.
- **Sb52350ddad3f**: [Decree 2012-1074](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000026395466). Saved locator: Notice and articles 2-3.
- **Sb7a61be670cd**: [Italian Parliament direct-tax special-regime inventory2008](https://documenti.camera.it/leg16/dossier/Testi/FI0001a.htm). Saved locator: Contribuenti minimi and other direct-tax regimes.
- **Sbe12a4f7f6ed**: [CGI historical simplified-regime chapter, 25 December 2010](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006147046/2010-12-25/). Saved locator: Articles 302 septies A and A bis.
- **Sc472a069d095**: [Civil Code2435-ter in official Gazette2017-07-19](https://www.gazzettaufficiale.it/eli/gu/2017/07/19/167/sg/pdf). Saved locator: Article2435-ter reproduced in statutory notes.
- **Scaf1ad6f55b0**: [DGFiP2025 BNC return instructions](https://www.impots.gouv.fr/sites/default/files/formulaires/2035-sd/2025/2035-sd_4984.pdf). Saved locator: Micro-BNC eligibility,2023-2025.
- **Scb7c8c85d64a**: [Historical Labour Code disability contribution](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072050/LEGISCTA000006195884/2010-07-07). Saved locator: L5212-9 to11; July2010 version.
- **Scba9b960e417**: [Italian Parliament tax-regime inventory2013](https://documenti.camera.it/leg17/dossier/Testi/FI0063b.htm). Saved locator: Article11; minimi/vantaggio, ex-minimi and new initiatives.
- **Sd59254d16d4c**: [cit_ordinary_resident_company_size_based_headline_schedule](https://def.giustiziatributaria.gov.it/DocTribFrontend/executePrintArticolo.do?codiceOrdinamento=0000000000000770000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&id=%7B6B86BBC9-12EB-416A-8FDF-518AECEE0A53%7D&idAttoNormativo=%7B31D694E8-4398-4030-873B-FEAF5A6647F9%7D). Saved locator: See preserved scope_decisions.csv.
- **Sd6994c927ea1**: [Urssaf employer overtime deduction](https://www.urssaf.fr/accueil/employeur/beneficier-exonerations/exonerations-heures/deduction-forfaitaire-patronale.html). Saved locator: Amounts and threshold crossing.
- **Sd93934dd8362**: [Business accounting obligations](https://www.to.camcom.it/book/export/html/6122). Saved locator: Who must keep ordinary accounts.
- **Sdfc10d0a73a6**: [CNSA local-data guide2015](https://www.cnsa.fr/sites/default/files/2024-04/PUB-guide_donnees_locales.pdf). Saved locator: Disability employment obligation, historical1987 law.
- **Se6a6937a007b**: [cit_ordinary_resident_company_size_based_headline_schedule](https://www.normattiva.it/eli/id/2015/12/30/15G00222/CONSOLIDATED/20201231). Saved locator: See preserved scope_decisions.csv.
- **Secd7cdd7d83c**: [Annual VAT2011 instructions for2010](https://def.finanze.it/DocTribFrontend/getContent.do?id=%7B6A874FD2-B899-4128-A3B6-44B46D38AB6E%7D). Saved locator: General filing obligations/exemptions.
- **Sf497fd03c2b3**: [DGFiP archived SME corporate tax instruction](https://bofip-archives.impots.gouv.fr/bofip/24474-AIDA.html/identifiant=-20021011). Saved locator: 2002 instruction, reduced rate and euro conversion.
- **Sfbe021f561af**: [DGFiP taxation of business results](https://www.impots.gouv.fr/professionnel/imposition-des-resultats). Saved locator: Taux de IS, historical calendar and reduced rate.
- **Sfc46df7c7834**: [Message4152/2014](https://servizi2.inps.it/servizi/Bussola/VisualizzaDOC.aspx?iIDDalPortale=&sAltriParametri=iIDNews%3DTUTTI&sVirtualURL=%2Fmessaggi%2Fmessaggio+numero+4152+del+17-04-2014.htm). Saved locator: Section1: unchanged maternity-replacement incentive.
- **Sfdf5d4b52be3**: [Quarter4 2025 VAT communication deadline](https://www1.agenziaentrate.gov.it/servizi/scadenzario/main.php?chi=1595&come=518&cosa=11479&entroil=02-03-2026&op=4). Saved locator: Obligation concerning fourthquarter2025;27March2017 provision.
- **Sfea8a2c97a0d**: [Revenue Agency prefilled individual-return guidance](https://infoprecompilata.agenziaentrate.gov.it/portale/redditi-che-vanno-dichiarati-nel-modello-redditi-pf). Saved locator: Business individuals included in PF fromincome2023/2024.

Rebuild with `python build_user_guides.py`; verify committed guide contents with `python build_user_guides.py --check`.

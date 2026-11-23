"""Build worked examples and non-ordinal evidence summaries from released inputs."""
from pathlib import Path
import argparse
import io
import json
import re
import numpy as np
import pandas as pd
from build_documentation import PARAMS, SCORES, LABELS

ROOT = Path(__file__).resolve().parent


def evidence_flags(status, notes=''):
    """Describe recorded evidence; do not award a legal-validity score."""
    status = str(status).lower()
    text = status + ' ' + str(notes).lower()
    return {
        'continuity_or_inference': bool(re.search(r'continuity|inferred|inference|inherited|continuation', text)),
        'observed_verified_or_dated_label': bool(re.search(r'observed|verified|primary|official|dated|anchor', status)),
        'scoped_absence_or_exclusion_label': bool(re.search(r'absence|exclusion|excluded|scoped_.*zero|regime_unavailable', status)),
        'structural_inapplicability_label': 'not_applicable' in status,
    }


def build():
    trace = pd.read_csv(ROOT/'documentation/annual_score_trace.csv', keep_default_na=False)
    policy = pd.read_csv(ROOT/'inputs_policy.csv', keep_default_na=False)
    extension = pd.read_csv(ROOT/'inputs_broader.csv', keep_default_na=False)
    sources = json.loads((ROOT/'documentation/source_catalogue.json').read_text())
    src = {r['source_key']:r for r in sources}
    pmap = {(r.iso3,int(r.year),r.parameter):r for r in policy.itertuples()}
    emap = {(r.iso3,int(r.year)):r for r in extension.itertuples()}
    records = []
    for r in trace.itertuples():
        base = [pmap[(r.iso3,int(r.year),p)] for p in PARAMS[r.component]]
        status = ' | '.join(x.value_status for x in base)
        notes = ' | '.join(x.notes for x in base)
        if r.scope == 'broader' and r.component in ['micro_score','simplified_score','vat_score']:
            e = emap[(r.iso3,int(r.year))]
            margin = 'vat' if r.component=='vat_score' else 'micro'
            status += ' | '+getattr(e,margin+'_evidence_status')
            notes += ' | '+getattr(e,margin+'_notes')
        flags = evidence_flags(status, notes)
        keys = set(r.source_keys.split('|'))
        # Broader maxima depend on both corporate and added menus.
        if r.scope == 'broader':
            original = trace[(trace.iso3==r.iso3)&(trace.year==r.year)&
                             (trace.scope=='corporate')&(trace.component==r.component)].iloc[0]
            keys.update(original.source_keys.split('|'))
        keys.discard('')
        missing_meta = [k for k in keys if not all(src[k][f] for f in ['titles','locators','recorded_access_dates'])]
        unresolved = not np.isfinite(pd.to_numeric(r.score, errors='coerce'))
        records.append(dict(iso3=r.iso3,country=r.country,year=r.year,scope=r.scope,component=r.component,
                            score=r.score,point_unresolved=unresolved,**flags,
                            source_count=len(keys),sources_with_metadata_gap=len(missing_meta),
                            source_keys='|'.join(sorted(keys)),recorded_evidence_status=status))
    annual = pd.DataFrame(records)
    flag_cols = ['continuity_or_inference','observed_verified_or_dated_label',
                 'scoped_absence_or_exclusion_label','structural_inapplicability_label','point_unresolved']
    grouped = annual.groupby(['iso3','country','scope','component'],sort=True)
    summary = grouped[flag_cols].sum().astype(int).reset_index()
    summary['annual_records'] = grouped.size().to_numpy()
    summary['years_with_metadata_gaps'] = grouped.sources_with_metadata_gap.apply(lambda s:int((s>0).sum())).to_numpy()
    guide = ['# Evidence status by country and component','',
        'These are descriptive flags from saved coding records, not a new legal audit, confidence score or country-quality ranking. They do not alter the SBII.', '',
        '**O**: an observed/verified/primary/official/dated/anchor label is present. **I**: an input label or coding note mentions continuity, inference, inheritance or continuation. **A**: a scoped absence/exclusion label is present. **U**: the component point is unresolved. Counts are years out of 16.', '',
        'Flags overlap: O16 I16 means dated evidence supports coding that also relies on temporal or interpretive inference. O does not establish independently observed law in all 16 years. Labels of absence concern the retained policy scope, not all business support. Structural inapplicability is reported separately in the CSV.', '',
        'For broader-menu components, both corporate and added-menu evidence is considered. A rule-based text flag is a navigation aid, not an interpretation of the underlying legal document. The original labels remain available for review.', '',
        '**Bibliographic metadata is a separate dimension.** A missing source title, locator or recorded access date does not automatically imply a missing policy value, and a complete citation does not prove legal coding. See [metadata gaps](documentation/metadata_gaps.csv).', '',
        'Download [annual evidence records](documentation/evidence_annual.csv) and [country-component counts](documentation/evidence_summary.csv). The annual file preserves the source keys and original status strings.', '']
    for scope in ['corporate','broader']:
        guide += ['## '+('Corporate-compatible baseline' if scope=='corporate' else 'Broader legal-form companion'),'',
                  '| Country | CIT | Micro targeting | Micro availability | VAT | Employer charges | Administration |',
                  '|---|---|---|---|---|---|---|']
        s = summary[summary.scope.eq(scope)]
        for country,g in s.groupby('country',sort=True):
            lookup = g.set_index('component'); cells=[]
            for component in SCORES:
                row = lookup.loc[component]
                cells.append(' '.join(f'{tag}{int(row[col])}' for tag,col in
                    [('O',flag_cols[1]),('I',flag_cols[0]),('A',flag_cols[2]),('U',flag_cols[4])]))
            guide.append('| '+country+' | '+' | '.join(cells)+' |')
        guide.append('')
    guide += ['## Unresolved broader totals','',
              'A complete total requires all six components. Multiple unresolved components in one year count as one unresolved country-year, not several.', '',
              '| Country | Years with unresolved total |','|---|---|']
    broad = pd.read_csv(ROOT/'data_broader.csv')
    for country,g in broad[broad.sbii.isna()].groupby('country'):
        guide.append('| '+country+' | '+', '.join(map(str,g.year.tolist()))+' |')
    guide += ['', 'Numerical coverage: 496 complete corporate-compatible scores; 471 complete broader scores and 25 unresolved broader country-years. The research extension before 2010 is outside this release.','']

    examples = ['# Two worked SBII examples','',
        'These examples reconstruct released policy-index values, not empirical estimates or simulated firm data. Values are rounded here; calculations use full precision. No legal rules were newly verified for this guide.', '',
        '## 1. France, 2023: from legal rules to the corporate-compatible SBII','',
        'The corporate-rate input is the 25% ordinary headline rate minus the 15% SME rate on the first EUR42,500 of qualifying profit: a 10-percentage-point differential. The saved scope includes the EUR10 million turnover and paid-up-capital/ownership conditions. This is not a whole-base notch or a tax saving for every company.', '',
        'The micro-regime flags are zero for the retained entity-level corporate-tax scope. Personal-business and owner-taxed regimes are not silently treated as corporate-profit replacements.', '',
        'The VAT input is EUR36,800, the retained ordinary services base/entry ceiling. It is the minimum ordinary activity-category ceiling, not the ceiling for every sector, a tolerance threshold or a firm-weighted average. The reference denominator is EUR1 million.', '',
        'Employer relief is binary availability of a retained size-conditioned employer-charge rule, including employer overtime deductions. A value of one is not a 100% payroll subsidy and does not imply that every firm qualifies.', '',
        'The audit limits are EUR8 million turnover, EUR4 million assets and 50 employees under the recorded two-of-three rule. Dividing by the common EUR1 million / EUR0.5 million / 10-worker profile gives (8, 8, 5). The median boundary is 8, so audit targeting is 1/(1+8). Abridged accounts, reduced filing and the retained cash-bookkeeping route are each coded one. The latter permits within-year cash records with year-end adjustment, not purely cash-basis taxable profit.', '',
        '| Component | Calculation | Score | Contribution (score / 6) |','|---|---|---:|---:|']
    fr = trace[(trace.iso3=='FRA')&(trace.year==2023)&(trace.scope=='corporate')].set_index('component')
    for c,label in zip(SCORES,LABELS):
        r=fr.loc[c]
        examples.append(f'| {label} | {r.arithmetic} | {float(r.score):.8f} | {float(r.contribution):.8f} |')
    examples += ['',f'**SBII = {float(fr.iloc[0]["index"]):.8f}**, the sum of the six contributions. Zeros remain in the denominator. The 20-percentage-point corporate-rate scale and administrative subweights are explicit construction conventions, not estimated behavioural parameters.', '',
        'Group, ownership, transition and multi-year audit conditions remain in the underlying notes. Scoring the common reference profile does not erase those qualifications. Some annual inputs use inferred continuity; see the [France dossier](documentation/countries/FRA.md).','',
        '## 2. Italy, 2023: why the broader index differs','',
        'In the corporate-compatible scope, the retained micro-replacement and small-business VAT components are zero. The broader companion additionally admits eligible natural persons. Its micro-regime ceiling is the EUR85,000 forfettario entry limit; the EUR100,000 immediate-exit threshold is not substituted for entry eligibility.', '',
        'The broader VAT selector uses EUR30,000 for surviving eligible vantaggio incumbents. This regime is closed to new entrants; continuation is conditional. Its actual-cost cash-profit treatment does not qualify as the retained micro-income replacement. Thus the micro and VAT scores need not refer to the same regime or a jointly claimable package.', '',
        '| Component | Corporate-compatible | Broader | Reason |','|---|---:|---:|---|']
    it = trace[(trace.iso3=='ITA')&(trace.year==2023)].set_index(['scope','component'])
    reasons = {'micro_score':'1 / (1 + 85000 / 1000000), additional natural-person regime',
               'simplified_score':'Union availability: max(0, 1)',
               'vat_score':'1 / (1 + 30000 / 1000000), qualifying incumbent VAT menu'}
    for c,label in zip(SCORES,LABELS):
        examples.append(f'| {label} | {float(it.loc[("corporate",c),"score"]):.8f} | {float(it.loc[("broader",c),"score"]):.8f} | {reasons.get(c,"Unchanged across scopes")} |')
    corp=float(it.loc[('corporate','cit_score'),'index']); broadval=float(it.loc[('broader','cit_score'),'index'])
    examples += ['',f'Corporate-compatible SBII: **{corp:.8f}**. Broader SBII: **{broadval:.8f}**. Difference: **{broadval-corp:.8f}**.', '',
        'This difference measures the expanded legal-form menu. It is not evidence of a larger realized tax subsidy, and it does not imply that CompNet firms qualify for natural-person regimes. Source-backed continuity remains qualified in the [Italy dossier](documentation/countries/ITA.md).','',
        '## Source bundles and saved locators','',
        'The following are the sources attached to these annual records. Titles and locators are copied from saved metadata; they are not newly checked citations. Each country dossier retains the parameter-specific mapping.','']
    used=set()
    for iso in ['FRA','ITA']:
        selected=trace[(trace.iso3==iso)&(trace.year==2023)]
        for row in selected.itertuples():used.update(row.source_keys.split('|'))
    for key in sorted(used):
        r=src[key]; title=' / '.join(r['titles']) or r['host']+' (saved title missing)'
        examples += [f'- **{key}**: [{title}]({r["url"]}). Saved locator: '+(' | '.join(r['locators']) or 'not recorded')+'.']
    examples += ['', 'Rebuild with `python build_user_guides.py`; verify committed guide contents with `python build_user_guides.py --check`.','']
    return {'EVIDENCE_STATUS.md':'\n'.join(guide),'WORKED_EXAMPLES.md':'\n'.join(examples),
            'documentation/evidence_annual.csv':annual.to_csv(index=False),
            'documentation/evidence_summary.csv':summary.to_csv(index=False)}


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
    for name,content in build().items():
        path=ROOT/name
        if args.check:
            if not path.exists() or path.read_text()!=content:raise SystemExit('Generated guide differs: '+name)
        else:path.write_text(content)
    print('Four user-guide files '+('verified.' if args.check else 'generated.'))

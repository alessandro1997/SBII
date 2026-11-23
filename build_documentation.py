"""Create complete source lineage, annual arithmetic and readable country dossiers.

Reads saved evidence only; never retrieves sources or alters released scores.
"""
from pathlib import Path
from collections import defaultdict
import csv
import hashlib
import html
import json
import re
from urllib.parse import urlsplit
import numpy as np
import pandas as pd
from audit_profiles import audit_profile_score

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'documentation'
META=ROOT/'documentation_inputs'
SCORES=['cit_score','micro_score','simplified_score','vat_score','payroll_score','admin_score']
LABELS=['Corporate rate preference','Micro-regime targeting','Micro-regime availability','VAT targeting','Employer-charge relief','Administrative and audit relief']
PARAMS={
 'cit_score':['cit_gap_pp'],
 'micro_score':['micro_available','micro_threshold','micro_currency'],
 'simplified_score':['micro_available'],
 'vat_score':['vat_available','vat_threshold','vat_currency'],
 'payroll_score':['payroll_available'],
 'admin_score':['audit_available','audit_threshold','audit_assets','audit_headcount','audit_currency','audit_logic','abridged_available','filing_available','cash_available']}
PARAM_LABELS={'cit_gap_pp':'Corporate tax-rate gap (percentage points)','micro_available':'Micro regime available',
 'micro_threshold':'Micro-regime ceiling','micro_currency':'Micro-regime statutory currency',
 'vat_available':'VAT exemption available','vat_threshold':'VAT exemption ceiling','vat_currency':'VAT statutory currency',
 'payroll_available':'Employer-charge provision available','audit_available':'Audit exemption available',
 'audit_threshold':'Audit turnover limit','audit_assets':'Audit asset limit','audit_headcount':'Audit employee limit',
 'audit_currency':'Audit statutory currency','audit_logic':'Saved audit-logic description',
 'abridged_available':'Abridged accounts available','filing_available':'Reduced filing frequency available',
 'cash_available':'Size-conditioned cash recognition available','other_admin_available':'Other administrative relief (not scored)'}

def read(name): return pd.read_csv(ROOT/name,keep_default_na=False)
def clean(v):
    if isinstance(v,dict): return {str(k):clean(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [clean(x) for x in v]
    if isinstance(v,np.generic): v=v.item()
    if isinstance(v,float) and not np.isfinite(v): return None
    return v
def savejson(p,v): p.write_text(json.dumps(clean(v),ensure_ascii=False,indent=2,allow_nan=False)+'\n')
def num(x):
    try: return float(x)
    except (ValueError,TypeError): return np.nan
def fmt(x): return f'{num(x):.8g}' if np.isfinite(num(x)) else 'unresolved / inapplicable'
def scorefmt(x): return f'{num(x):.4f}' if np.isfinite(num(x)) else 'NA'
def urls(text):
    # Only split delimiters preceding another URL; semicolons can occur in queries.
    parts=re.split(r'\s*(?:\||;(?=\s*https?://))\s*',str(text or ''))
    return sorted({p.strip() for p in parts if p.strip().startswith(('http://','https://'))})
def sid(url): return 'S'+hashlib.sha256(url.encode()).hexdigest()[:12]
def ranges(years):
    years=sorted(set(map(int,years))); out=[]
    if not years:return ''
    start=last=years[0]
    for y in years[1:]+[None]:
        if y is not None and y==last+1:last=y;continue
        out.append(str(start) if start==last else f'{start}-{last}')
        start=last=y
    return ', '.join(out)
def grouped(frame,ignore):
    ignore=set(ignore)|{'year'}
    bundles={}
    for row in frame.to_dict('records'):
        data={k:v for k,v in row.items() if k not in ignore}
        key=json.dumps(clean(data),sort_keys=True,ensure_ascii=False)
        if key not in bundles:bundles[key]=dict(data=data,years=[])
        if 'year' in row:bundles[key]['years'].append(row['year'])
    return [{'years':ranges(v['years']),**v['data']} for v in bundles.values()]
def section(title,paras=None,tables=None,cards=None):
    return dict(title=title,paragraphs=paras or [],tables=tables or [],cards=cards or [])
def table(headers,rows):return dict(headers=headers,rows=clean(rows))

def main():
    OUT.mkdir(exist_ok=True); (OUT/'countries').mkdir(exist_ok=True)
    frozen={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in
        ['data_corporate.csv','data_broader.csv','inputs_policy.csv','inputs_broader.csv','manifest.json']}
    corporate=read('data_corporate.csv'); broad=read('data_broader.csv')
    policy=read('inputs_policy.csv'); audit=read('inputs_audit_rules.csv'); micro=read('inputs_micro_rules.csv')
    extension=read('inputs_broader.csv'); context=read('documentation_inputs/broader_annual_context.csv')
    fx=read('inputs_exchange_rates.csv').set_index('currency').lcu_per_eur.astype(float).to_dict()
    metadata=json.loads((META/'source_metadata.json').read_text())
    reviews=json.loads((META/'supporting_reviews.json').read_text())
    spells=json.loads((META/'broader_regime_spells.json').read_text())
    pmap={(r['iso3'],int(r['year']),r['parameter']):r for r in policy.to_dict('records')}
    amap={(r['iso3'],int(r['year'])):r for r in audit.to_dict('records')}
    mmap={(r['iso3'],int(r['year'])):r for r in micro.to_dict('records')}
    emap={(r['iso3'],int(r['year'])):r for r in extension.to_dict('records')}
    ctx={(r['iso3'],int(r['year']),r['margin']):r for r in context.to_dict('records')}
    bmap={(r['iso3'],int(r['year'])):r for r in broad.to_dict('records')}
    source_meta=defaultdict(list)
    for r in metadata:
        for url in urls(r.get('url') or r.get('source_url') or r.get('source_urls')):source_meta[url].append(r)
    uses=[]; source_countries=defaultdict(set); catalog_urls=set()
    def references(record,iso,year,role,record_id):
        collected=set()
        for key,value in record.items():
            if ('url' in key.lower()):collected.update(urls(value))
        for url in collected:
            catalog_urls.add(url);source_countries[url].add(iso)
            uses.append(dict(iso3=iso,year=year,role=role,record_id=record_id,source_key=sid(url),url=url))
        return sorted(sid(u) for u in collected)
    parameters=[]
    for r in policy.to_dict('records'):
        key=f"{r['iso3']}-{r['year']}-{r['parameter']}"
        refs=references(r,r['iso3'],r['year'],'corporate_parameter',key)
        parameters.append({**r,'record_id':key,'source_keys':'|'.join(refs),'scoring_role':
            'not_in_baseline' if r['parameter']=='other_admin_available' else
            ('context_machine_rule_takes_precedence' if r['parameter']=='audit_logic' else 'baseline_input')})
    for kind,frame in [('audit_rule',audit),('micro_exception',micro),('broader_context',context)]:
        for r in frame.to_dict('records'):
            references(r,r['iso3'],r['year'],kind,f"{kind}-{r['iso3']}-{r['year']}-{r.get('margin','')}")
    for r in extension.to_dict('records'):references(r,r['iso3'],r['year'],'broader_scoring_record',f"broader-{r['iso3']}-{r['year']}")
    for kind,records in [('supporting_review',reviews),('broader_candidate_spell',spells)]:
        for i,r in enumerate(records):
            references(r,r.get('iso3','ALL'),r.get('year',r.get('start_year',r.get('start_date',''))),kind,f'{kind}-{i}')

    trace=[]; enriched={}
    for row in corporate.to_dict('records'):
        iso,year=row['iso3'],int(row['year']);key=(iso,year)
        def value(p):return pmap[(iso,year,p)]['value']
        def n(p):return num(value(p))
        arithmetic={}; calculated={}; details={}
        gap=n('cit_gap_pp');calculated['cit_score']=np.clip(gap/20,0,1)
        arithmetic['cit_score']=f'clip({fmt(gap)} / 20, 0, 1) = {scorefmt(calculated["cit_score"])}'
        calculated['simplified_score']=n('micro_available')
        arithmetic['simplified_score']=f'Availability indicator = {fmt(n("micro_available"))}'
        calculated['payroll_score']=n('payroll_available')
        arithmetic['payroll_score']=f'Qualifying employer-charge provision available = {fmt(n("payroll_available"))}; no amount weighting.'
        for margin,score in [('micro','micro_score'),('vat','vat_score')]:
            av=n(margin+'_available');amount=n(margin+'_threshold');currency=str(value(margin+'_currency')).strip().upper()
            if av==0:
                calc=0.;formula='Source-coded absence: score = 0; no ceiling is imputed.'
            elif margin=='micro' and key in mmap and mmap[key]['rule']=='uncapped_continuation':
                calc=0.;formula='Documented uncapped continuation: targeting = 0 (infinite-ceiling limit); availability remains 1.'
            else:
                rate=fx[currency];eur=amount/rate;calc=1/(1+eur/1e6)
                formula=f'{fmt(amount)} {currency} / {fmt(rate)} = EUR {fmt(eur)}; 1 / (1 + {fmt(eur)} / 1000000) = {scorefmt(calc)}'
            calculated[score]=calc;arithmetic[score]=formula
        if n('audit_available')==0:
            a=0.;desc='No retained audit exemption: audit subscore = 0.'
        else:
            rule=amap[key];rate=fx.get(str(value('audit_currency')).strip().upper(),np.nan)
            limits=[n('audit_threshold')/rate,n('audit_assets')/rate,n('audit_headcount')]
            orate=fx.get(str(rule['override_currency']).strip().upper(),np.nan)
            overrides=[num(rule['override_turnover'])/orate,num(rule['override_assets'])/orate,num(rule['override_headcount'])]
            a=audit_profile_score(limits,rule['rule'],overrides)
            desc=f"Audit rule {rule['rule']}; EUR turnover / EUR assets / employees = "+' / '.join(fmt(v) for v in limits)
            desc+='; normalized by 1000000 / 500000 / 10; audit subscore = '+scorefmt(a)+'.'
            if any(np.isfinite(overrides)):desc+=' Additional override limits = '+' / '.join(fmt(v) for v in overrides)+'.'
        parts=[a,n('abridged_available'),n('filing_available'),n('cash_available')]
        calculated['admin_score']=float(np.dot(parts,[.6,.2,.1,.05])/.95)
        arithmetic['admin_score']=desc+' (0.60*'+fmt(a)+' + 0.20*'+fmt(parts[1])+' + 0.10*'+fmt(parts[2])+' + 0.05*'+fmt(parts[3])+') / 0.95 = '+scorefmt(calculated['admin_score'])
        for score in SCORES:
            np.testing.assert_allclose(calculated[score],num(row[score]),rtol=0,atol=1e-12,err_msg=str((iso,year,score)))
            records=[pmap[(iso,year,p)] for p in PARAMS[score]]
            extra=([amap[key]] if score=='admin_score' and key in amap else [])+([mmap[key]] if score=='micro_score' and key in mmap else [])
            refs=sorted({sid(url) for r in records+extra for k,v in r.items() if 'url' in k for url in urls(v)})
            tr=dict(iso3=iso,country=row['country'],year=year,scope='corporate',component=score,score=num(row[score]),
                contribution=num(row[score])/6,index=num(row['sbii']),arithmetic=arithmetic[score],
                parameter_records='|'.join(f'{iso}-{year}-{p}' for p in PARAMS[score]),source_keys='|'.join(refs),
                evidence_status=' | '.join(sorted({r['value_status'] for r in records})),
                computation_check='reproduced_from_parameters')
            trace.append(tr)
        np.testing.assert_allclose(sum(calculated.values())/6,num(row['sbii']),atol=1e-12,rtol=0)
        er=emap[key];br=bmap[key]
        for score in SCORES:
            observed=num(br[score]);base=calculated[score]
            if score in ['cit_score','payroll_score','admin_score']:
                calc=base;formula='Identical to corporate-compatible component; see its annual parameter records.'
                refs=next(t['source_keys'] for t in trace[-6:] if t['scope']=='corporate' and t['component']==score)
                status='inherited corporate evidence';check='reproduced_shared_component'
            else:
                margin='vat' if score=='vat_score' else 'micro';annual=ctx[(iso,year,margin)]
                av=num(annual['available']);kind=annual['threshold_kind'];add=num(er[margin+'_additional_threshold_eur'])
                if not np.isfinite(observed):
                    calc=np.nan;formula='Unresolved broader point score; legal menu/ceiling evidence does not establish a complete comparable value.'
                elif score=='simplified_score':
                    calc=max(base,av);formula=f'max(corporate availability {fmt(base)}, additional-regime availability {fmt(av)}) = {scorefmt(calc)}'
                else:
                    added=0. if av==0 or kind in ['absent','uncapped'] else 1/(1+add/1e6)
                    calc=max(base,added)
                    formula=f'max(corporate targeting {fmt(base)}, additional targeting {fmt(added)}) = {scorefmt(calc)}; additional ceiling EUR {fmt(add)}, rule {kind}.'
                refs='|'.join(sorted({sid(u) for name,v in er.items() if name.startswith(margin+'_') and 'url' in name for u in urls(v)}))
                status=er[margin+'_evidence_status'];check='documented_unresolved' if not np.isfinite(observed) else 'reproduced_from_selected_additional_ceiling_or_availability'
            np.testing.assert_allclose(calc,observed,atol=1e-12,rtol=0,equal_nan=True,err_msg=str(('broader',iso,year,score)))
            trace.append(dict(iso3=iso,country=row['country'],year=year,scope='broader',component=score,score=observed,
                contribution=observed/6,index=num(br['sbii']),arithmetic=formula,
                parameter_records=f'broader-{iso}-{year}' if score in ['micro_score','simplified_score','vat_score'] else '|'.join(f'{iso}-{year}-{p}' for p in PARAMS[score]),
                source_keys=refs,evidence_status=status,computation_check=check))
        enriched[key]=dict(corporate=row,broader=br,arithmetic=arithmetic)

    catalog=[]; gaps=[]
    for url in sorted(catalog_urls):
        matches=source_meta.get(url,[])
        def collected(*fields):return sorted({str(r.get(f,'')).strip() for r in matches for f in fields if str(r.get(f,'')).strip()})
        record=dict(source_key=sid(url),url=url,host=urlsplit(url).netloc,countries='|'.join(sorted(source_countries[url])),
            titles=collected('title'),locators=collected('locator'),original_source_ids=collected('source_id'),
            recorded_access_dates=collected('accessed_on','checked_on'),access_descriptions=collected('access_status','access_method'),
            source_types=collected('source_type'),evidence_summaries=collected('evidence_summary','evidence'),
            authorities=collected('authority'),registry_files=collected('registry_file'),
            metadata_status='saved_registry_match' if matches else 'URL retained; no matching structured source-register record',
            fresh_link_or_legal_verification=False)
        catalog.append(record)
        missing=[f for f in ['titles','locators','recorded_access_dates'] if not record[f]]
        if missing:gaps.append(dict(source_key=record['source_key'],url=url,missing_fields='|'.join(missing),countries=record['countries']))
    cdict={r['source_key']:r for r in catalog}
    pd.DataFrame(parameters).to_csv(OUT/'parameter_audit.csv',index=False)
    pd.DataFrame(trace).to_csv(OUT/'annual_score_trace.csv',index=False)
    pd.DataFrame(uses).drop_duplicates().to_csv(OUT/'source_uses.csv',index=False)
    pd.DataFrame(gaps).to_csv(OUT/'metadata_gaps.csv',index=False)
    pd.DataFrame([{k:' | '.join(v) if isinstance(v,list) else v for k,v in r.items()} for r in catalog]).to_csv(OUT/'source_catalogue.csv',index=False)
    savejson(OUT/'source_catalogue.json',catalog)
    tframe=pd.DataFrame(trace)
    assert len(trace)==5952 and len(parameters)==8928
    assert not tframe.duplicated(['iso3','year','scope','component']).any()
    assert all(k in cdict for t in trace for k in t['source_keys'].split('|') if k)
    summary=dict(countries=31,years=[2010,2025],corporate_country_years=496,broader_complete_country_years=471,
        annual_component_records=len(trace),annual_parameter_records=len(parameters),distinct_cited_urls=len(catalog),
        sources_with_saved_titles=sum(bool(r['titles']) for r in catalog),sources_with_saved_locators=sum(bool(r['locators']) for r in catalog),
        sources_with_recorded_access_dates=sum(bool(r['recorded_access_dates']) for r in catalog),sources_with_metadata_gaps=len(gaps),
        arithmetic_checks='All finite corporate and broader component scores reproduced within 1e-12; missing point scores retained.',
        source_audit='Compilation of saved sources and coding interpretations, not fresh independent legal validation.',
        index_files_unchanged=True)
    savejson(OUT/'coverage_and_checks.json',summary)

    common=[section('Purpose and scope',[
        'This companion documents the current 2010-2025 SBII for 31 countries, both corporate-compatible and broader legal-form scopes. It traces each annual score to inputs, cited legal sources, coding decisions and common normalization. It does not revise the index, paper or presentation.',
        f"The audit contains {len(parameters):,} annual parameter records, {len(trace):,} annual component records across both scopes and {len(catalog):,} distinct cited URLs. Corporate coverage is 496 complete country-years. Broader coverage is 471 complete and 25 unresolved country-years. The incomplete 2007-2009 extension is not presented as a balanced series here.",
        'Source evidence, titles, locators and retrieval dates are copied from saved research records. No new internet retrieval or independent legal re-audit was undertaken for this documentation. A missing locator or title is labelled as such, not invented. A recorded access date is historical, not the date of this document.',
        'Country dossiers contain annual scores, annual calculation traces, grouped source/input histories and legal-form additions. Consecutive years are grouped only when every displayed input/evidence field is identical. A grouped interval documents repeated coding, not independent annual confirmation.',
        'Notes and evidence summaries are saved coding interpretations, not purported verbatim legal quotations. Sources listed together in a parameter record form a source bundle: this documentation does not assume that every document independently establishes every element of that record. Original source IDs are retained separately; new S-prefixed keys identify exact URLs without claiming a canonical document edition.'
    ]),section('Common construction and economic interpretation',[
        'The preferred SBII is the fixed arithmetic mean of six bounded scores. All six weights are 1/6, including zero scores. Missing required components do not trigger reweighting. Micro-regime availability and targeting jointly receive 1/3, a declared feature-based choice rather than an estimate of fiscal importance.',
        'Higher scores combine larger profit-tax rate differentials, provision availability and narrower size targeting. A lower ceiling increases targeting while potentially reducing the number of beneficiaries. The measure is not tax expenditure, effective taxation, a share of eligible firms, a marginal growth tax wedge or a causal effect.',
        'Comparability is procedural: the same scope definitions, units, reference profiles, dates and formulas are applied to different legal systems. It does not mean that equal scores imply equal fiscal costs, enforcement, take-up or behavioural effects.'
    ],[table(['Score','Formula and input','Interpretation'],[
        ['Corporate rate','clip(cit_gap_pp / 20, 0, 1)','Same central profit-tax base; gap in percentage points, not a turnover-tax rate.'],
        ['Micro targeting','I_micro / (1 + T_micro_EUR / 1000000)','Narrower ordinary ceiling scores higher; uncapped continuation targets at zero.'],
        ['Micro availability','I_micro (0 or 1)','Whether a qualifying ordinary business-income replacement is retained.'],
        ['VAT targeting','I_VAT / (1 + T_VAT_EUR / 1000000)','Domestic small-business exemption, not a cash-payment or filing threshold.'],
        ['Employer relief','I_payroll (0 or 1)','Retained employer-size condition; no monetary or take-up weighting.'],
        ['Administration','(0.60*a + 0.20*b + 0.10*f + 0.05*c) / 0.95','Audit targeting; abridged accounts; filing frequency; size-conditioned cash recognition.']
    ])]),section('Cross-country comparability decisions',[],[table(['Dimension','Common rule','Remaining distinction'],[
        ['Legal form','Corporate-compatible baseline; broader additions separately recorded','Not every firm is eligible for every regime; personal-only income regimes are not corporate relief.'],
        ['Time','Rule operative at calendar year end, with transition notes','Year-end exposure is not a day-weighted annual average or a business financial-year simulation.'],
        ['Currency','Divide local amount by fixed local-currency units per euro','2015 rates or irrevocable parity; not inflation or purchasing-power adjustment.'],
        ['Turnover scale','EUR1 million in every country and year','A reference for statutory targeting, not national mean turnover or actual firms covered.'],
        ['Corporate rates','Rate differential on a comparable central profit-tax base','Initial brackets and conditional rates do not necessarily create whole-base tax notches.'],
        ['Activity-specific ceilings','Smallest retained ordinary activity ceiling; conditions retained','This is not an activity-weighted average or universal threshold.'],
        ['Audit limits','Scale turnover/assets/employment by EUR1m/EUR0.5m/10','Joint tests and override triggers differ; multi-year and non-size qualifications remain in notes.'],
        ['Employer charges','Binary availability of qualifying size-dependent relief','First-employer and joint age/size provisions can differ from support for all small incumbents.'],
        ['Aggregation','Six fixed equal weights; explicit administrative subweights','Equal index influence is not equal welfare/fiscal impact; alternative weights are distinct conventions.'],
        ['Zero vs missing','Source-supported scoped absence can be zero; unknown evidence remains missing','Numerical completeness does not certify every year independently.']
    ])]),section('Audit-rule normalization and exceptional cases',[
        'Let normalized limits be (turnover_EUR/1000000, assets_EUR/500000, employees/10). For two-of-three eligibility, q* is their median; for all-three eligibility, q* is their minimum. Audit targeting equals 1/(1+q*) if an exemption is available. all_available uses only legally present limbs and requires structural inapplicability rather than an unexplained missing threshold.',
        'headcount_and_ordinary_override uses the smaller of the headcount boundary and the median ordinary-audit override boundary. two_of_three_with_single_limb_override uses the smaller of the median base boundary and the active override limits. The machine mapping, not an ambiguous raw audit_logic string, is the operative scoring instruction.',
        'A full opt-out can differ from a limited-audit exemption. Ownership consent, group/sector conditions, accounting bases and multi-year look-back rules are not numerically equalized. The source notes retain those qualifications; the reference profile holds non-size conditions satisfied. other_admin_available is retained as documentation but contributes no separate term to the baseline. It is not silently counted twice.',
        'Latvia 2021 provides an explicit uncapped continuation exception: availability remains one while turnover targeting becomes zero. A rate breakpoint is not substituted for the legally removed ceiling. Denmark and Netherlands employer-charge corrections are applied consistently to both scopes. The latter is limited to 2011-2013; equal starter rates in 2010 do not imply positive relief, and the old formula is not carried past its operational replacement.'
    ]),section('Broader legal-form construction and uncertainty',[
        'The broader menu is the union of retained corporate-compatible and additional natural-person/unincorporated regimes. Micro and VAT targeting take the maximum score across retained menus; micro availability is the union indicator. Corporate-rate, employer-charge and administrative scores are unchanged. The union is not a package jointly claimable by an individual firm.',
        'Additional annual records state the selected ceiling, its kind, currency, eligible forms and review status. Dated candidate spells document exclusions and alternatives but are not automatically operative after later adjudication. The current reviewed annual inputs and released scores take precedence over older notes when they disagree.',
        'An unresolved broader menu or comparable ceiling prevents releasing the relevant point score; it does not automatically become absence. Reviewed bounds can retain partially known legal information not visible in masked component points. Bounds are not confidence intervals. This companion preserves rather than retrospectively resolves those cases.'
    ]),section('Currency and national-benchmark provenance',[
        'The preferred denominator is EUR1 million, independent of country. Fixed FX values below are local-currency units per euro. Source: saved Eurostat annual exchange-rate extraction (ert_bil_eur_a), 2015 average for continuing non-euro currencies; fixed euro conversion parity for predecessor/pegged entries as classified in the saved build.',
        'The optional national-denominator sensitivity uses 2015 paired Eurostat turnover and enterprise counts on the ten common sectors B, F-J, L-N and S95: benchmark = 1000000 * sum(turnover in EUR millions) / sum(enterprises). The archived source cells and provenance are included in documentation_inputs. 2015 is a common-coverage reference, not a pre-treatment year. Swiss minimum-size/legal-unit differences prevent interpreting these denominators as fully harmonized population means.'
    ],[table(['Currency','Fixed units per EUR','Saved basis'],[[r.currency,fmt(r.lcu_per_eur),r.basis] for r in read('inputs_exchange_rates.csv').itertuples()])]),section('How to audit a point',[
        'Select country, year and scope in annual_score_trace.csv. The arithmetic field shows the raw-to-normalized calculation; parameter_records and source_keys identify the input rows and exact URLs. The contribution field is the component divided by six; all six contributions sum to the complete index.',
        'Read parameter_audit.csv for the original value/unit, legal scope, evidence status and coding note. Follow source_uses.csv to source_catalogue.csv or the linked source catalogue. Read the recorded locator and access description before interpreting a source as historical proof. Documents and legal translations are not reproduced here.',
        'For administrative scoring, inspect the machine audit rule and override limbs, not only the turnover ceiling. For broader scope, inspect the selected additional regime and its eligible legal forms. Older supporting reviews and candidate spells are context, not independent proof or superseding instructions.',
        'Corrections should update the source record, eligibility decision and dated input before rebuilding, rather than overwrite the final index. Numerical reproducibility and source completeness are separate checks. Fresh legal checks, missing locators, archived source capture and independent review remain separately identifiable tasks.'
    ])]
    dossiers=[]
    for iso,country in corporate[['iso3','country']].drop_duplicates().sort_values('country').itertuples(index=False,name=None):
        sections=[]; own=corporate[corporate.iso3.eq(iso)].sort_values('year'); pown=policy[policy.iso3.eq(iso)]
        country_sources=sorted({sid(u) for u in catalog_urls if iso in source_countries[u]})
        sections.append(section('Coverage and annual scores',[
            f'{country} ({iso}). Corporate-compatible: 16 complete annual scores. Broader scope: '+str(sum(np.isfinite(num(bmap[(iso,int(y))]['sbii'])) for y in own.year))+' complete scores out of 16. Source records describe the retained legal scope, not all conceivable business incentives.',
            'Scores below are rounded to four decimals for reading; CSVs retain precision. The six component columns describe the corporate-compatible baseline. The broader total is shown separately; its components and calculations follow in the legal-form section.'
        ],[table(['Year','CIT','Micro T','Micro I','VAT','Payroll','Admin','Corporate','Broader'],[[int(r['year'])]+[scorefmt(r[s]) for s in SCORES]+[scorefmt(r['sbii']),scorefmt(bmap[(iso,int(r['year']))]['sbii'])] for r in own.to_dict('records')])]))
        if iso in ['DNK','NLD']:
            sections.append(section('Reconciled employer-charge coding',[
                ('Denmark 2010-2025 is coded one for the retained AER/AUB first-FTE levy exemption. Eight official consolidation anchors support the rule; intervening annual continuity remains explicitly qualified. This is a correction of the prior inventory, not a 2010 policy adoption.' if iso=='DNK' else
                 'Netherlands 2011-2013 is coded one for positive size-plus-new-employer WGA contribution relief. The saved annual schedules show small/large starter rates 0.56/0.62, 0.48/0.55 and 0.47/0.54 percent. The 2010 equal-rate boundary and 2014 operational replacement prevent automatic continuation. Later Aof positives concern a different rule.'),
                'Earlier supporting review files may describe the superseded zero. They are retained as audit history; current annual parameter values and the dated reconciliation sources govern this dossier.'
            ]))
        for score,label in zip(SCORES,LABELS):
            df=tframe[(tframe.iso3==iso)&(tframe.scope=='corporate')&(tframe.component==score)]
            calcgroups=grouped(df[['year','score','contribution','arithmetic']],[])
            cards=[]
            for param in PARAMS[score]:
                if score=='simplified_score':continue
                for b in grouped(pown[pown.parameter.eq(param)],['year','collector','usable']):
                    refs=sorted({sid(u) for u in urls(b['source_urls'])})
                    cards.append(dict(title=f"{PARAM_LABELS.get(param,param)} | {b['years']}",paragraphs=[
                        f"Recorded value: {b['value'] or '[blank]'}; unit: {b['unit'] or '[not recorded]'}. Evidence status: {b['value_status']}.",
                        'Legal scope: '+(b['legal_scope'] or '[not recorded]'),
                        'Coding interpretation: '+(b['notes'] or '[not recorded]'),
                        'Original source IDs: '+(b.get('source_ids','') or '[not recorded]')],sources=refs))
            if score=='admin_score':
                for b in grouped(audit[audit.iso3.eq(iso)],['year']):
                    cards.append(dict(title='Operative audit mapping | '+b['years'],paragraphs=[
                        'Rule: '+b['rule']+'. Override turnover/assets/headcount/currency: '+' / '.join(str(b[x]) or '[not applicable]' for x in ['override_turnover','override_assets','override_headcount','override_currency']),
                        'Mapping interpretation: '+b['notes']],sources=[sid(u) for u in urls(b['source_urls'])]))
            if score=='micro_score':
                for b in grouped(micro[micro.iso3.eq(iso)],['year']):
                    cards.append(dict(title='Exceptional micro rule | '+b['years'],paragraphs=[b['rule'],b['notes']],sources=[sid(u) for u in urls(b['source_urls'])]))
            sections.append(section(label,
                ['The availability source records are shown under Micro-regime targeting; the same flag supplies this separate component.'] if score=='simplified_score' else [],
                [table(['Years','Calculation','Score','Contribution'],[[b['years'],b['arithmetic'],scorefmt(b['score']),scorefmt(b['contribution'])] for b in calcgroups])],cards))
        bcards=[]
        for margin in ['micro','vat']:
            erows=extension[extension.iso3.eq(iso)]
            cols=['iso3','year']+[c for c in erows if c.startswith(margin+'_')]
            for b in grouped(erows[cols],['year']):
                refs=sorted({sid(u) for k,v in b.items() if 'url' in k for u in urls(v)})
                bcards.append(dict(title=f"{margin.upper()} additional legal forms | {b['years']}",paragraphs=[
                    'Regime IDs: '+str(b[margin+'_regime_ids']),
                    'Review / evidence: '+str(b[margin+'_review_status'])+' / '+str(b[margin+'_evidence_status']),
                    'Selected additional ceiling EUR: '+fmt(b[margin+'_additional_threshold_eur'])+'; selector: '+str(b[margin+'_targeting_source']),
                    'Coding interpretation: '+str(b[margin+'_notes']),
                    'Corporate-menu conditions: '+str(b[margin+'_corporate_conditions'])],sources=refs))
            for b in grouped(context[(context.iso3.eq(iso))&(context.margin.eq(margin))],['year','group','source_urls','notes']):
                bcards.append(dict(title=f"{margin.upper()} annual eligibility context | {b['years']}",paragraphs=[
                    'Eligible forms: '+str(b['eligible_forms']),
                    'Availability / ceiling / currency / ceiling type: '+' / '.join(str(b.get(k,'')) or '[blank]' for k in ['available','threshold','threshold_currency','threshold_kind']),
                    'Status: '+str(b['review_status'])+' / '+str(b['evidence_status'])],sources=[]))
        btrace=tframe[(tframe.iso3==iso)&(tframe.scope=='broader')&tframe.component.isin(['micro_score','simplified_score','vat_score'])]
        btables=[]
        for score,label in zip(SCORES,LABELS):
            if score not in ['micro_score','simplified_score','vat_score']:continue
            g=grouped(btrace[btrace.component.eq(score)][['year','arithmetic','score']],[])
            btables.append(table(['Years',label+' calculation','Score'],[[v['years'],v['arithmetic'],scorefmt(v['score'])] for v in g]))
        sections.append(section('Broader legal-form additions',[
            'Only micro targeting, micro availability and VAT targeting can change. Corporate-rate, employer-charge and administrative components remain identical. Additional regimes are a menu across taxpayer types, not benefits cumulatively available to a firm.',
            'Eligibility context comes from the saved clarified annual extension. The released broader input is the scoring record. Any unresolved selector remains missing rather than being resolved by an old candidate spell.'
        ],btables,bcards))
        extra=[]
        for b in grouped(pown[pown.parameter.eq('other_admin_available')],['year','collector','usable']):
            extra.append(dict(title='Unscored other administrative relief | '+b['years'],paragraphs=[
                'Value: '+str(b['value'])+'; status: '+b['value_status'],
                'This stored flag is not a seventh baseline component and carries zero additional weight.',b['notes']],sources=[sid(u) for u in urls(b['source_urls'])]))
        sections.append(section('Unscored inputs and supplementary review history',[
            'The dossier retains the unscored residual administrative flag below. Detailed payroll classification, cash-accounting and candidate-regime reviews are available in the companion JSON/CSV inputs. They are historical supporting material and must not override later accepted annual inputs.'] ,cards=extra))
        ownsp=[r for r in spells if r.get('iso3')==iso]
        candidate_rows=[]
        for r in ownsp:
            candidate_rows.append([r.get('regime_id',''),r.get('margin',''),str(r.get('start_date',''))+' to '+str(r.get('end_date','')),r.get('disposition',''),r.get('eligible_forms',''),r.get('conditions','') or r.get('notes','')])
        sections.append(section('Additional-regime candidate inventory',[
            'These saved dated spells include retained and excluded candidates. A screening interval can delimit review scope without asserting constant law. Current annual adjudication governs the scores. Full source URLs and notes are in documentation_inputs/broader_regime_spells.json.'
        ],[table(['Regime','Margin','Saved interval','Decision','Eligible forms','Conditions / coding reason'],candidate_rows)] if candidate_rows else []))
        doc=dict(iso3=iso,country=country,title=f'{country}: sources and construction, 2010-2025',sections=sections,source_keys=country_sources)
        dossiers.append(doc)
        savejson(OUT/'countries'/f'{iso}.json',doc)
    savejson(OUT/'handbook.json',dict(title='SBII Source and Construction Handbook',author='Alessandro Chiari | Czech National Bank',version='23 November 2026 | documentation of version 0.1.0',summary=summary,common=common,countries=dossiers))
    # Every source is listed once in the global catalogue and linked by URL key.
    esc=html.escape
    css='body{font-family:Georgia,serif;color:#203243;max-width:1120px;margin:32px auto;padding:0 22px;line-height:1.55}h1,h2,h3,h4{line-height:1.2}h1{font-size:34px}h2{margin-top:32px}a{color:#174f7e}table{border-collapse:collapse;width:100%;font-family:Arial,sans-serif;font-size:13px;margin:16px 0}th,td{border-bottom:1px solid #d2dbe1;padding:7px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#eef3f6}details{border:1px solid #d2dbe1;padding:16px;margin:18px 0}summary{cursor:pointer;font-size:24px;font-weight:bold}.card{border-left:3px solid #748fa4;padding:6px 16px;margin:20px 0;background:#fafbfc}.source{overflow-wrap:anywhere;border-top:1px solid #cbd5dd;padding:12px 0}nav{background:#eef3f6;padding:14px}.notice{padding:14px;background:#fbf2db}input{font:inherit;padding:10px;width:90%;margin:12px 0}.meta{font:13px Arial,sans-serif;color:#536574}@media print{details{border:0}summary{font-size:24px}nav,input{display:none}}'
    def refhtml(keys):return ' '.join(f'<a href="sources.html#{esc(k)}">{esc(k)}</a>' for k in keys)
    def sectionhtml(sec):
        result=f'<section><h3>{esc(sec["title"])}</h3>'
        result+=''.join('<p>'+esc(str(p))+'</p>' for p in sec['paragraphs'])
        for t in sec['tables']:
            result+='<table><thead><tr>'+''.join('<th>'+esc(str(x))+'</th>' for x in t['headers'])+'</tr></thead><tbody>'
            result+=''.join('<tr>'+''.join('<td>'+esc(str(x))+'</td>' for x in row)+'</tr>' for row in t['rows'])+'</tbody></table>'
        for card in sec['cards']:
            result+='<div class="card"><h4>'+esc(card['title'])+'</h4>'+''.join('<p>'+esc(str(p))+'</p>' for p in card['paragraphs'])+'<p class="meta">Source bundle: '+refhtml(card['sources'])+'</p></div>'
        return result+'</section>'
    head=lambda title:'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><style>'+css+'</style><body>'
    sourcehtml=head('SBII source catalogue')+'<h1>Source catalogue</h1><p><a href="index.html">Return to handbook</a></p><p>Exact URLs with metadata from saved research. Neither live accessibility nor legal contents were reverified in this documentation pass. Multiple locators concern the same URL; they are not all necessarily relevant to every associated input.</p>'
    for r in catalog:
        sourcehtml+=f'<article class="source" id="{r["source_key"]}"><h2>{r["source_key"]}</h2><p><a href="{esc(r["url"],quote=True)}">{esc(r["url"])}</a></p>'
        for key,label in [('titles','Saved titles'),('authorities','Recorded authority'),('locators','Saved locators'),('recorded_access_dates','Recorded access/check dates'),('access_descriptions','Recorded access method'),('source_types','Saved source classification'),('original_source_ids','Original source IDs'),('evidence_summaries','Saved evidence summaries'),('registry_files','Metadata origin')]:
            sourcehtml+='<p><strong>'+label+':</strong> '+esc(' | '.join(r[key]) or 'Not recorded in a matched structured source entry')+'</p>'
        sourcehtml+='</article>'
    (OUT/'sources.html').write_text(sourcehtml+'</body></html>')
    page=head('SBII Source and Construction Handbook')+'<h1>SBII Source and Construction Handbook</h1><p>Alessandro Chiari | Czech National Bank<br>23 November 2026 | 31 countries, 2010-2025</p><p class="notice">Documentation of saved evidence, not a fresh legal audit. Both legal-form versions are covered. No score has been changed.</p><nav><a href="sources.html">Source catalogue</a> | <a href="annual_score_trace.csv">Annual score trace</a> | <a href="parameter_audit.csv">Parameter audit</a> | <a href="source_uses.csv">Source links</a> | <a href="metadata_gaps.csv">Metadata gaps</a> | <a href="SBII_Source_and_Construction_Handbook.pdf">PDF handbook</a></nav>'
    page+=''.join(sectionhtml(sec) for sec in common)
    page+='<h2>Country dossiers</h2><label for="country-filter">Find a country</label><input id="country-filter" placeholder="Country name or ISO3"><nav>'+ ' | '.join(f'<a href="#{d["iso3"]}">{esc(d["country"])}</a>' for d in dossiers)+'</nav>'
    for d in dossiers:
        page+=f'<details class="country" id="{d["iso3"]}" data-name="{esc(d["country"].lower()+" "+d["iso3"].lower())}"><summary>{esc(d["title"])}</summary>'
        page+=''.join(sectionhtml(sec) for sec in d['sections'])+'<h3>All cited sources for this country</h3><p>'+refhtml(d['source_keys'])+'</p></details>'
        md=['# '+d['title'],'','Saved-source documentation; no fresh legal verification and no score changes.','']
        for sec in d['sections']:
            md+=['## '+sec['title'],'']+sec['paragraphs']+['']
            for t in sec['tables']:
                md+=['| '+' | '.join(str(x).replace('|','/') for x in t['headers'])+' |','| '+' | '.join('---' for _ in t['headers'])+' |']
                md+=['| '+' | '.join(str(x).replace('|','/').replace('\n',' ') for x in row)+' |' for row in t['rows']]+['']
            for c in sec['cards']:
                md+=['### '+c['title'],'']+c['paragraphs']+['','Sources: '+', '.join(f'[{k}](../sources.html#{k})' for k in c['sources']),'']
        md+=['## Source catalogue','']
        for k in d['source_keys']:
            r=cdict[k]
            md+=['### '+k,'',f'[{r["url"]}]({r["url"]})','Saved title: '+(' | '.join(r['titles']) or 'Not recorded'), 'Saved locator: '+(' | '.join(r['locators']) or 'Not recorded'),'Recorded access date: '+(' | '.join(r['recorded_access_dates']) or 'Not recorded'),'']
        (OUT/'countries'/f'{d["iso3"]}.md').write_text('\n\n'.join(md))
    page+='<script>const ds=[...document.querySelectorAll("details.country")];document.querySelector("#country-filter").addEventListener("input",e=>{const q=e.target.value.toLowerCase();ds.forEach(d=>{d.hidden=!d.dataset.name.includes(q);if(q&&!d.hidden)d.open=true;});});function reveal(){let d=document.getElementById(location.hash.slice(1));if(d&&d.tagName==="DETAILS"){d.hidden=false;d.open=true;d.scrollIntoView();}}addEventListener("hashchange",reveal);reveal();</script></body></html>'
    (OUT/'index.html').write_text(page)
    for name,h in frozen.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()

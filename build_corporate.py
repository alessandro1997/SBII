"""Resolve reviewed annual inputs and score only complete policy observations.

This script deliberately fails the final-release check if any required component
is missing. A balanced collection grid is never advertised as a balanced index.
"""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
import pandas as pd
from scoring import threshold_score, fixed_weight_average, ignorance_bounds
from audit_profiles import audit_profile_score

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'build'
SCORES = ['cit_score', 'micro_score', 'simplified_score', 'vat_score',
          'payroll_score', 'admin_score']
ADMIN_FLAGS = ['abridged_available', 'filing_available', 'cash_available']
ADMIN_WEIGHTS = np.array([.6, .2, .1, .05]) / .95
REQUIRED = ['cit_gap_pp', 'micro_available', 'micro_threshold', 'micro_currency',
            'vat_available', 'vat_threshold', 'vat_currency', 'payroll_available',
            'audit_available'] + ADMIN_FLAGS


def number(value):
    return pd.to_numeric(pd.Series([value]), errors='coerce').iloc[0]


def known(row):
    return (str(row.get('value', '')).strip() not in ['', 'nan', 'None'] and
            not any(x in str(row.get('value_status', '')).lower()
                    for x in ['missing', 'unresolved', 'unknown', 'pending']))


def main(require_complete=False):
    OUT.mkdir(exist_ok=True)
    grid = pd.read_csv(ROOT / 'inputs_grid.csv')
    fx = pd.read_csv(ROOT / 'inputs_exchange_rates.csv').set_index('currency').lcu_per_eur.to_dict()
    inputs = [pd.read_csv(ROOT/'inputs_policy.csv', keep_default_na=False)]
    audit_maps = [pd.read_csv(ROOT/'inputs_audit_rules.csv', keep_default_na=False)]
    micro_maps = [pd.read_csv(ROOT/'inputs_micro_rules.csv', keep_default_na=False)]
    manifest = [dict(path=name, sha256=hashlib.sha256((ROOT/name).read_bytes()).hexdigest())
                for name in ['inputs_policy.csv','inputs_audit_rules.csv','inputs_micro_rules.csv',
                             'inputs_grid.csv','inputs_exchange_rates.csv']]
    if not inputs:
        raise RuntimeError('No annual reviewed inputs available yet; no scores produced.')
    raw = pd.concat(inputs, ignore_index=True).fillna('')
    assert not raw.duplicated(['iso3', 'year', 'parameter']).any(), 'Unresolved duplicate annual inputs'
    assert raw.year.between(2010, 2025).all()
    assert set(raw.iso3) <= set(grid.iso3)
    raw['usable'] = raw.apply(known, axis=1)
    assert raw.loc[raw.usable, 'source_urls'].str.len().gt(0).all(), 'Unsourced accepted policy value'
    raw.to_csv(OUT / 'annual_policy_inputs.csv', index=False)
    lookup = {(r.iso3, int(r.year), r.parameter): r for r in raw.itertuples()}
    amap = pd.concat(audit_maps, ignore_index=True) if audit_maps else pd.DataFrame()
    if len(amap):
        assert not amap.duplicated(['iso3','year']).any()
        amap.to_csv(OUT / 'audit_rule_mapping.csv', index=False)
    audit_lookup = {(r.iso3, int(r.year)): r for r in amap.itertuples()}
    mmap = pd.concat(micro_maps, ignore_index=True) if micro_maps else pd.DataFrame()
    if len(mmap):
        assert not mmap.duplicated(['iso3','year']).any()
        mmap.to_csv(OUT/'micro_rule_mapping.csv',index=False)
    micro_lookup = {(r.iso3,int(r.year)):r.rule for r in mmap.itertuples()}
    output, issues, component_evidence = [], [], []

    for g in grid.itertuples():
        def get(param):
            record = lookup.get((g.iso3, g.year, param))
            return record.value if record and record.usable else np.nan

        def num(param):
            return number(get(param))

        def binary(param):
            val = num(param)
            assert not np.isfinite(val) or val in [0, 1], (g.iso3, g.year, param, val)
            return val

        def threshold(margin, benchmark):
            available = binary(margin + '_available')
            if available == 0:
                return 0.
            if (margin == 'micro' and available == 1 and
                    micro_lookup.get((g.iso3,g.year)) == 'uncapped_continuation'):
                # Explicit law removes the operative ceiling for incumbents.
                # Availability remains one; targeting is the T -> infinity limit.
                return 0.
            amount = num(margin + '_threshold')
            currency = str(get(margin + '_currency')).strip().upper()
            rate = fx.get(currency, np.nan)
            if available != 1 or not np.isfinite(amount) or not np.isfinite(rate):
                return np.nan
            return threshold_score(1, amount / rate, benchmark)

        def audit_profile(scale=1.):
            available = binary('audit_available')
            if available == 0:
                return 0.
            rule = audit_lookup.get((g.iso3, g.year))
            if available != 1 or rule is None:
                return np.nan
            rate = fx.get(str(get('audit_currency')).strip().upper(), np.nan)
            base_params=['audit_threshold','audit_assets','audit_headcount']
            if rule.rule == 'all_available':
                for param in base_params:
                    r=lookup.get((g.iso3,g.year,param))
                    if not np.isfinite(num(param)):
                        assert r and str(r.value_status).startswith('not_applicable'), (
                            g.iso3,g.year,param,'Unknown limb cannot be treated as legally absent')
            if any(np.isfinite(num(p)) for p in base_params[:2]):
                assert np.isfinite(rate) and rate>0, (g.iso3,g.year,'Audit currency unresolved')
            limits = np.array([num('audit_threshold')/rate,
                               num('audit_assets')/rate, num('audit_headcount')])
            orate = fx.get(str(rule.override_currency).strip().upper(), np.nan)
            for name in ['override_turnover','override_assets','override_headcount']:
                val=str(getattr(rule,name)).strip()
                if val:
                    assert np.isfinite(number(val)) and number(val)>0, (g.iso3,g.year,name)
                    if name!='override_headcount':
                        assert np.isfinite(orate) and orate>0, (g.iso3,g.year,'Override FX unresolved')
            override = [number(rule.override_turnover)/orate,
                        number(rule.override_assets)/orate, number(rule.override_headcount)]
            return audit_profile_score(limits, rule.rule, override, scale)

        cit_gap = num('cit_gap_pp')
        cit = np.clip(cit_gap / 20, 0, 1)
        benchmark = 1_000_000.
        micro = threshold('micro', benchmark)
        simplified = binary('micro_available')
        vat = threshold('vat', benchmark)
        payroll = binary('payroll_available')
        audit = audit_profile()
        admin_parts = [audit] + [binary(p) for p in ADMIN_FLAGS]
        admin = fixed_weight_average(admin_parts, ADMIN_WEIGHTS)
        scores = np.array([cit, micro, simplified, vat, payroll, admin])
        # Bounds retain documented administrative subcomponents even when the
        # full administrative score is unavailable; they never imply a midpoint.
        amin, amax = ignorance_bounds(admin_parts, ADMIN_WEIGHTS)
        lo, hi = ignorance_bounds(scores)
        if not np.isfinite(admin):
            lo += amin / 6
            hi -= (1 - amax) / 6
        index = fixed_weight_average(scores)
        row = dict(iso3=g.iso3, country=g.country, year=g.year,
                   benchmark_eur=benchmark, national_sbs_benchmark_eur=g.benchmark_eur,
                   fixed_fx_year=g.reference_year,
                   **dict(zip(SCORES, scores)), sbii=index,
                   sbii_lower=lo, sbii_upper=hi,
                   complete_components=int(np.isfinite(scores).sum()),
                   release_status='complete_record' if np.isfinite(index) else 'incomplete_do_not_use_as_point_estimate')
        row['audit_profile_score'] = audit
        row['audit_turnover_only_score'] = threshold('audit', benchmark)
        for label, benchmark in [('national_sbs', g.benchmark_eur), ('half_benchmark', .5e6),
                                 ('double_benchmark', 2e6)]:
            row['sbii_' + label] = fixed_weight_average([
                cit, threshold('micro', benchmark), simplified,
                threshold('vat', benchmark), payroll, admin])
        for label, scale in [('audit_half_profile', .5), ('audit_double_profile', 2.)]:
            a = fixed_weight_average([audit_profile(scale)] + admin_parts[1:], ADMIN_WEIGHTS)
            row['sbii_' + label] = fixed_weight_average(list(scores[:5]) + [a])
        old_admin = fixed_weight_average([row['audit_turnover_only_score']] + admin_parts[1:], ADMIN_WEIGHTS)
        row['sbii_audit_turnover_only'] = fixed_weight_average(list(scores[:5]) + [old_admin])
        row['sbii_no_admin'] = fixed_weight_average(scores[:5])
        row['sbii_admin_equal'] = fixed_weight_average(list(scores[:5]) + [fixed_weight_average(admin_parts)])
        row['sbii_equal_families'] = fixed_weight_average(scores, [.2, .1, .1, .2, .2, .2])
        row['sbii_cit_scale_10'] = fixed_weight_average([np.clip(cit_gap/10, 0, 1)] + list(scores[1:]))
        row['sbii_cit_scale_30'] = fixed_weight_average([np.clip(cit_gap/30, 0, 1)] + list(scores[1:]))
        output.append(row)
        if not np.isfinite(audit):
            issues.append(dict(iso3=g.iso3, country=g.country, year=g.year,
                parameter='audit_joint_rule', reason='Joint-rule mapping or required legal size limit unresolved'))
        for param in REQUIRED:
            if param.startswith('micro_') and param != 'micro_available' and simplified == 0:
                continue
            if (param in ['micro_threshold','micro_currency'] and simplified == 1 and
                    micro_lookup.get((g.iso3,g.year)) == 'uncapped_continuation'):
                continue
            if param.startswith('vat_') and param != 'vat_available' and binary('vat_available') == 0:
                continue
            if param.startswith('audit_') and param != 'audit_available' and binary('audit_available') == 0:
                continue
            val = get(param)
            if pd.isna(val):
                record = lookup.get((g.iso3, g.year, param))
                issues.append(dict(iso3=g.iso3, country=g.country, year=g.year,
                    parameter=param, reason=record.notes if record else 'No reviewed annual mapping'))
        for j, score in zip(SCORES, scores):
            component_evidence.append(dict(iso3=g.iso3, year=g.year, component=j,
                                          score=score, complete=np.isfinite(score)))

    panel = pd.DataFrame(output)
    assert len(panel) == 496 and panel.iso3.nunique() == 31
    assert panel.groupby('iso3').year.nunique().eq(16).all()
    assert panel.sbii_lower.le(panel.sbii_upper + 1e-12).all()
    assert panel.sbii_lower.ge(-1e-12).all() and panel.sbii_upper.le(1 + 1e-12).all()
    complete = panel.sbii.notna()
    assert np.allclose(panel.loc[complete, 'sbii'], panel.loc[complete, 'sbii_lower'])
    assert np.allclose(panel.loc[complete, 'sbii'], panel.loc[complete, 'sbii_upper'])
    panel.to_csv(OUT / 'expanded_index_panel.csv', index=False)
    pd.DataFrame(issues, columns=['iso3', 'country', 'year', 'parameter', 'reason']).to_csv(
        OUT / 'unresolved_required_inputs.csv', index=False)
    pd.DataFrame(component_evidence).to_csv(OUT / 'component_completeness.csv', index=False)
    coverage = panel.groupby(['iso3', 'country']).agg(
        target_years=('year', 'size'), complete_index_years=('sbii', 'count'),
        complete_components=('complete_components', 'sum'),
        mean_bound_width=('sbii_upper', lambda s: 0.))
    coverage['mean_bound_width'] = panel.assign(width=panel.sbii_upper-panel.sbii_lower).groupby(['iso3', 'country']).width.mean()
    coverage.to_csv(OUT / 'expanded_country_readiness.csv')
    checks = dict(target_countries=31, target_years=[2010, 2025], target_country_years=496,
        complete_point_estimates=int(complete.sum()), complete_balanced_release=bool(complete.all()),
        required_input_gaps=len(issues), unknowns_filled_zero=False, bounds_not_point_estimates=True,
        index_definition='six_equal_components_common_EUR1m_fixed_2015_FX_joint_audit_four_admin_margins',
        input_manifest=manifest)
    (OUT / 'expanded_index_checks.json').write_text(json.dumps(checks, indent=2)+'\n')
    print(json.dumps({k: v for k, v in checks.items() if k != 'input_manifest'}, indent=2))
    if require_complete and not complete.all():
        raise RuntimeError('Final release blocked: unresolved component inputs. See unresolved_required_inputs.csv.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-complete', action='store_true')
    main(parser.parse_args().require_complete)

"""Validate released data contracts, missingness and documentation crosswalks."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from build_documentation import SCORES

ROOT=Path(__file__).resolve().parent


def validate_panel(frame, label, expected_keys=None, complete_required=False):
    assert not frame.duplicated(['iso3','year']).any(), label+': duplicate country-year'
    assert frame[['iso3','year','country']].notna().all().all(), label+': missing identifier'
    assert frame.groupby('iso3').country.nunique().eq(1).all(), label+': inconsistent country names'
    keys=set(zip(frame.iso3,frame.year))
    if expected_keys is not None:assert keys==expected_keys,label+': country-year grid mismatch'
    values=frame[SCORES+['sbii']].to_numpy(dtype=float)
    assert not np.isinf(values).any(),label+': infinite score'
    finite=values[np.isfinite(values)]
    assert ((finite>=0)&(finite<=1)).all(),label+': score outside [0,1]'
    complete=frame[SCORES].notna().all(axis=1)
    assert np.array_equal(complete,frame.sbii.notna()),label+': aggregate missingness differs from components'
    if complete_required:assert complete.all(),label+': missing required score'
    np.testing.assert_allclose(frame.loc[complete,SCORES].mean(axis=1),frame.loc[complete,'sbii'],atol=1e-12,rtol=0)
    if 'complete' in frame:
        assert frame.complete.dtype==bool,label+': complete must be Boolean'
        assert np.array_equal(frame.complete,complete),label+': incorrect completeness flag'
        assert frame[['lower_bound','upper_bound']].notna().all().all(),label+': missing bound'
        assert ((frame.lower_bound>=0)&(frame.lower_bound<=frame.upper_bound)&(frame.upper_bound<=1)).all(),label+': invalid bound'
        np.testing.assert_allclose(frame.loc[complete,'lower_bound'],frame.loc[complete,'sbii'],atol=1e-12,rtol=0)
        np.testing.assert_allclose(frame.loc[complete,'upper_bound'],frame.loc[complete,'sbii'],atol=1e-12,rtol=0)


def main():
    c=pd.read_csv(ROOT/'data_corporate.csv'); b=pd.read_csv(ROOT/'data_broader.csv')
    assert c.iso3.nunique()==31 and len(c)==496
    expected={(country,year) for country in c.iso3.unique() for year in range(2010,2026)}
    validate_panel(c,'corporate',expected,True);validate_panel(b,'broader',expected)
    p=pd.read_csv(ROOT/'documentation/parameter_audit.csv')
    t=pd.read_csv(ROOT/'documentation/annual_score_trace.csv')
    s=pd.read_csv(ROOT/'documentation/source_catalogue.csv')
    u=pd.read_csv(ROOT/'documentation/source_uses.csv')
    assert len(p)==8928 and not p.duplicated(['iso3','year','parameter']).any()
    assert len(t)==5952 and not t.duplicated(['iso3','year','scope','component']).any()
    assert p.source_keys.notna().all() and t.source_keys.notna().all()
    assert s.source_key.is_unique
    known=set(s.source_key)
    assert set(u.source_key).issubset(known)
    assert all(set(v.split('|')).issubset(known) for v in t.source_keys)
    assert all(set(v.split('|')).issubset(known) for v in p.source_keys)
    for scope,frame in [('corporate',c),('broader',b)]:
        expected_long=frame.melt(id_vars=['iso3','year'],value_vars=SCORES,var_name='component',value_name='expected')
        actual=t[t.scope.eq(scope)].merge(expected_long,on=['iso3','year','component'],validate='one_to_one')
        assert len(actual)==2976
        np.testing.assert_allclose(actual.score,actual.expected,equal_nan=True,atol=1e-12,rtol=0)
        np.testing.assert_allclose(actual.contribution,actual.score/6,equal_nan=True,atol=1e-12,rtol=0)
    print(json.dumps({'status':'passed','countries':31,'corporate_scores':int(c.sbii.notna().sum()),
                      'broader_scores':int(b.sbii.notna().sum()),'source_crosswalks':'resolved'},indent=2))


if __name__=='__main__':main()

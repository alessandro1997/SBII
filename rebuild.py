"""Rebuild approved policy data, compare distributed snapshots and test missingness."""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd
import build_corporate
import scoring
import audit_profiles
import comparison

ROOT=Path(__file__).resolve().parent
SCORES=build_corporate.SCORES
def ordered(frame): return frame.sort_values(['iso3','year']).reset_index(drop=True)

def main():
    manifest=json.loads((ROOT/'manifest.json').read_text())
    for name,expected in manifest['files'].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected, name
    scoring.run_unit_checks()
    audit_profiles.tests()
    build_corporate.main(require_complete=True)
    corporate=ordered(pd.read_csv(ROOT/'data_corporate.csv'))
    rebuilt=ordered(pd.read_csv(ROOT/'build/expanded_index_panel.csv'))
    pd.testing.assert_frame_equal(corporate[['iso3','year']],rebuilt[['iso3','year']])
    np.testing.assert_allclose(corporate[SCORES+['sbii']],rebuilt[SCORES+['sbii']],rtol=0,atol=1e-12)
    broader=ordered(pd.read_csv(ROOT/'data_broader.csv'))
    source=ordered(pd.read_csv(ROOT/'inputs_broader.csv'))
    pd.testing.assert_frame_equal(corporate[['iso3','year']],broader[['iso3','year']])
    pd.testing.assert_frame_equal(broader[['iso3','year']],source[['iso3','year']])
    components=source[['extended_'+s for s in SCORES]].to_numpy()
    scores=np.array([scoring.fixed_weight_average(row) for row in components])
    bounds=np.array([scoring.ignorance_bounds(row) for row in components])
    np.testing.assert_allclose(scores,broader.sbii,rtol=0,atol=1e-12,equal_nan=True)
    np.testing.assert_allclose(components,broader[SCORES],rtol=0,atol=1e-12,equal_nan=True)
    # Legal bounds can retain partial information masked in the point scores.
    legal_bounds=source[['known_policy_lower_bound','scope_upper_bound']].to_numpy()
    np.testing.assert_allclose(legal_bounds,broader[['lower_bound','upper_bound']],rtol=0,atol=1e-12)
    assert np.all(legal_bounds[:,0]>=bounds[:,0]-1e-12)
    assert np.all(legal_bounds[:,1]<=bounds[:,1]+1e-12)
    assert np.all(legal_bounds[:,0]<=legal_bounds[:,1]+1e-12)
    complete=np.isfinite(scores)
    np.testing.assert_allclose(legal_bounds[complete],np.column_stack([scores[complete]]*2),rtol=0,atol=1e-12)
    assert np.isfinite(scores).sum()==471 and broader.complete.sum()==471
    assert (broader.groupby('iso3').complete.all()).sum()==26
    for col in ['cit_score','payroll_score','admin_score']:
        np.testing.assert_allclose(broader[col],corporate[col],rtol=0,atol=1e-12)
    assert np.all(scores[np.isfinite(scores)]>=corporate.sbii.to_numpy()[np.isfinite(scores)]-1e-12)
    assert np.isnan(scoring.fixed_weight_average([0,0,0,0,0,np.nan]))
    result={'status':'passed','corporate_rows':496,'broader_complete_rows':471,'broader_missing_rows':25,
            'generosity_rows':496,'ranked_countries':31,'restricted_data_used':False,
            'scope':'Targeting from annual parameters; broader aggregation from reviewed inputs; generosity from statutory schedules and a fixed portfolio.'}
    comparison.rebuild()
    broader.assign(sbii=scores).to_csv(ROOT/'build/broader_rebuilt.csv',index=False)
    (ROOT/'build/verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()

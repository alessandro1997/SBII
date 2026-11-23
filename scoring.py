"""Measurement primitives with explicit missingness and fixed denominators.

These functions do not infer policy absence from a failed source search.
All tax-rate inputs are fractions, not percentage points.
"""
import numpy as np

def bounded(value,scale):
    if scale<=0:raise ValueError('Normalization scale must be positive')
    return np.clip(np.asarray(value,dtype=float)/scale,0,1)

def threshold_score(available,threshold,benchmark,direction='targeting'):
    if available is False or available==0:return 0.
    if available is None or not np.isfinite(available):return np.nan
    if available != 1:raise ValueError('Availability must be 0, 1 or missing')
    if not np.isfinite(threshold) or not np.isfinite(benchmark):return np.nan
    if threshold<=0 or benchmark<=0:raise ValueError('Positive threshold and benchmark required')
    if direction=='targeting':return benchmark/(threshold+benchmark)
    if direction=='reach':return threshold/(threshold+benchmark)
    raise ValueError('Direction must be targeting or reach')

def fixed_weight_average(values,weights=None):
    values=np.asarray(values,dtype=float)
    weights=np.ones(len(values))/len(values) if weights is None else np.asarray(weights,dtype=float)
    if weights.shape!=values.shape or (weights<0).any() or not np.isclose(weights.sum(),1):
        raise ValueError('Nonnegative weights summing to one required')
    active=weights>0
    if not np.isfinite(values[active]).all():return np.nan
    if ((values[active]<0)|(values[active]>1)).any():raise ValueError('Component outside [0,1]')
    return float(values[active]@weights[active])

def ignorance_bounds(values,weights=None):
    values=np.asarray(values,dtype=float)
    weights=np.ones(len(values))/len(values) if weights is None else np.asarray(weights,dtype=float)
    # Use the same checks as the point estimator; missing fields contribute [0,1].
    fixed_weight_average(np.nan_to_num(values,nan=0),weights)
    return float(np.nan_to_num(values,nan=0)@weights),float(np.nan_to_num(values,nan=1)@weights)

def relative_tax_saving(standard_liability,preferential_liability,base,cap=.20):
    if base<=0:raise ValueError('Positive reference base required')
    if not np.isfinite(standard_liability) or not np.isfinite(preferential_liability):return np.nan
    return float(bounded((standard_liability-preferential_liability)/base,cap))

def turnover_tax_profit_equivalent(turnover_rate,profit_margin):
    if profit_margin<=0:raise ValueError('Positive margin required; losses need a separate profile')
    return turnover_rate/profit_margin

def joint_audit_eligible(turnover,assets,workers,turnover_limit,assets_limit,worker_limit,
                         previous_period_eligible=None,requires_previous=False):
    """Illustrative two-of-three rule; callers must select the applicable legal test."""
    v=np.array([turnover,assets,workers,turnover_limit,assets_limit,worker_limit],dtype=float)
    if not np.isfinite(v).all():return np.nan
    now=int(np.sum(v[:3]<=v[3:]))>=2
    if requires_previous:
        if previous_period_eligible is None:return np.nan
        return bool(now and previous_period_eligible)
    return bool(now)

def run_unit_checks():
    assert threshold_score(0,np.nan,np.nan)==0
    assert np.isnan(threshold_score(None,100,100))
    assert np.isnan(threshold_score(1,np.nan,100))
    assert threshold_score(1,100,100)==.5
    assert threshold_score(1,200,100,'reach')>threshold_score(1,100,100,'reach')
    assert np.isnan(fixed_weight_average([.2,.3,np.nan]))
    assert np.allclose(ignorance_bounds([.2,.4,np.nan]),(.2,1.6/3))
    assert np.isclose(turnover_tax_profit_equivalent(.03,.10),.30)
    assert np.isclose(relative_tax_saving(25000,20750,100000),.2125)
    assert joint_audit_eligible(100,200,3,100,100,3)
    assert not joint_audit_eligible(101,101,3,100,100,3)
    assert np.isnan(joint_audit_eligible(100,100,3,100,100,3,requires_previous=True))
    try:
        threshold_score(2,100,100)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid availability accepted')
    return 13

if __name__=='__main__':print('Scoring unit checks passed:',run_unit_checks())

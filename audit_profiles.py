"""Audit targeting on a common, explicitly hypothetical firm-scale profile.

This is a legal-threshold normalization, not a simulated empirical result or an
estimated share of eligible firms. Non-size conditions are held satisfied.
"""
import numpy as np

REFERENCE = np.array([1_000_000., 500_000., 10.])


def audit_profile_score(limits, rule, override=None, scale=1.):
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError('Positive reference-profile scale required')
    limits = np.asarray(limits, dtype=float)
    if limits.shape != (3,):
        raise ValueError('Expected turnover EUR, assets EUR, headcount')
    ref = REFERENCE * scale
    ratios = limits / ref
    if np.any(limits[np.isfinite(limits)] <= 0):
        raise ValueError('Positive statutory limits required')
    if override is not None:
        override = np.asarray(override,dtype=float)
        if override.shape != (3,):
            raise ValueError('Expected three override limbs')
        if np.any(override[np.isfinite(override)] <= 0):
            raise ValueError('Positive active override limits required')
    if rule == 'two_of_three':
        boundary = np.median(ratios) if np.isfinite(ratios).all() else np.nan
    elif rule in ['all_three', 'any_one']:
        boundary = np.min(ratios) if np.isfinite(ratios).all() else np.nan
    elif rule == 'all_available':
        # Only use when reviewed law explicitly has no third size condition.
        boundary = np.min(ratios[np.isfinite(ratios)]) if np.isfinite(ratios).any() else np.nan
    elif rule == 'headcount_and_ordinary_override':
        if override is None or not np.isfinite(ratios[2]):
            return np.nan
        upper = np.asarray(override, dtype=float) / ref
        boundary = min(ratios[2], np.median(upper)) if np.isfinite(upper).all() else np.nan
    elif rule == 'two_of_three_with_single_limb_override':
        if override is None or not np.isfinite(ratios).all():
            return np.nan
        upper = np.asarray(override, dtype=float) / ref
        # The reviewed mapping leaves legally absent override limbs blank.
        active = upper[np.isfinite(upper)]
        boundary = min(np.median(ratios), np.min(active)) if len(active) else np.nan
    else:
        return np.nan
    return float(1 / (1 + boundary)) if np.isfinite(boundary) else np.nan


def tests():
    assert np.isclose(audit_profile_score([8e6,4e6,50], 'two_of_three'),1/9)
    assert np.isclose(audit_profile_score([8e6,4e6,50], 'all_three'),1/6)
    assert np.isclose(audit_profile_score([np.nan,np.nan,10],
        'headcount_and_ordinary_override',[40e6,20e6,250]),.5)
    assert np.isclose(audit_profile_score([200e3,500e3,np.nan], 'all_available'),1/1.2)
    assert np.isnan(audit_profile_score([8e6,np.nan,50], 'two_of_three'))
    assert np.isclose(audit_profile_score([8e6,4e6,50], 'two_of_three_with_single_limb_override',
                                         [10e6,5e6,60]),1/7)
    assert audit_profile_score([8e6,4e6,50], 'two_of_three',scale=2)>1/9
    assert np.isclose(audit_profile_score([8e6,4e6,50],
        'two_of_three_with_single_limb_override', [np.nan,np.nan,30]), .25)
    print('Eight audit-profile checks passed.')


if __name__ == '__main__':
    tests()

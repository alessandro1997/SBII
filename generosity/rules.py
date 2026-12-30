"""Policy translations. Audit, Hungary, Latvia and Romanian functions
adapted for the statutory portfolio. Non-size
conditions generally held satisfied for ordinary standalone firms.
"""

import numpy as np
import pandas as pd


def audit(r, x, n, fx, asset_ratio):
    c, y = r.iso3, r.year
    assets = x * asset_ratio
    if r.rule == "none" or (c == "MLT" and y < 2025):
        return np.zeros(len(x), bool)

    def test(bounds, currency, strict):
        lim = pd.to_numeric(pd.Series(bounds), errors="coerce").to_numpy(dtype=float)
        if np.isfinite(lim[:2]).any():
            lim[:2] /= fx[currency]
        v = np.column_stack((x, assets, n))
        return np.where(strict, v < lim, v <= lim)[:, np.isfinite(lim)]

    strict = np.repeat(c in ("POL", "CZE"), 3)
    if c == "NOR":
        strict[:2] = True
    if c == "NLD" or (c == "HRV" and y >= 2023):
        strict[2] = True
    t = test([r.audit_threshold, r.audit_assets, r.audit_headcount], r.audit_currency, strict)
    assert t.shape[1] > 0
    if r.rule in ("all_available", "all_three"):
        assert r.rule == "all_available" or t.shape[1] == 3
        return t.all(axis=1)
    if r.rule == "two_of_three":
        assert t.shape[1] == 3
        return t.sum(axis=1) >= 2
    o = test(
        [r.override_turnover, r.override_assets, r.override_headcount], r.override_currency, False
    )
    if r.rule == "headcount_and_ordinary_override":
        assert c == "CHE" and o.shape[1] == 3
        return t.all(axis=1) & (o.sum(axis=1) >= 2)
    assert r.rule == "two_of_three_with_single_limb_override" and t.shape[1] == 3 and o.shape[1]
    return (t.sum(axis=1) >= 2) & o.all(axis=1)


def hungary_rates(year):
    social = (
        0.27
        if year <= 2016
        else (
            0.22
            if year == 2017
            else (
                0.195
                if year == 2018
                else (0.175 if year == 2019 else (0.155 if year <= 2021 else 0.13))
            )
        )
    )
    training = 0.015 if year <= 2021 else 0.0
    kiva = (
        0.16
        if year <= 2016
        else (
            0.14
            if year == 2017
            else (
                0.13
                if year <= 2019
                else (0.12 if year == 2020 else (0.11 if year == 2021 else 0.10))
            )
        )
    )
    return social, training, kiva


def latvia_rates(year):
    social = 0.2409 if year <= 2013 or 2018 <= year <= 2020 else 0.2359
    return social


def latvia_micro_tax(year, revenue):
    if year <= 2016:
        return 0.09 * revenue
    if year == 2017:
        return 0.12 * np.minimum(revenue, 7000) + 0.15 * np.maximum(revenue - 7000, 0)
    if year <= 2020:
        return 0.15 * revenue
    return 0.25 * np.minimum(revenue, 25000) + 0.40 * np.maximum(revenue - 25000, 0)


def quarterly_romania(revenue, shares):
    q = revenue[:, None] * np.asarray(shares)[None, :]
    return (q * np.where(np.cumsum(q, axis=1) > 60000 + 1e-8, 0.03, 0.01)).sum(axis=1)


def direct(c, y, x, n, p, w, fx, tax, has_micro, history):
    # Size-specific-only. A general profit bracket available to larger firms
    # at the same profit is not a small-business concession.
    top, low = tax.standard_rate_pp / 100, tax.implied_lower_rate_pp / 100
    z = np.zeros_like(x, float)
    cit = z.copy()
    if tax.cit_gap_pp > 0 and not tax.general_profit_bracket_scope_flag:
        if c == "BEL":
            cit = np.where(
                w >= np.minimum(45000, p),
                0.05 * np.minimum(p, 1e5) if y >= 2020 else (top - 0.204) * np.minimum(p, 1e5),
                0,
            )
        elif c == "ESP":
            if y <= 2015:
                first = 120202.41 if y == 2010 else 300000
                stable = (x < 5e6) & (n - 1 >= 1) & (n - 1 < 25) & (y < 2015)
                cit = (top - 0.25) * np.minimum(p, first) + np.where(stable, 0.05 * p, 0)
            elif y < 2025:
                cit = (x < 1e6) * 0.02 * p
            else:
                cit = np.where(x < 1e6, 0.03 * p + 0.01 * np.minimum(50000, p), 0.01 * p)
        elif c == "FRA":
            # Small-firm tranche only, use the same-profit ordinary comparator.
            ordinary = top if y <= 2017 else 0.28 if y <= 2020 else 0.265 if y == 2021 else 0.25
            cit = (ordinary - 0.15) * np.minimum(p, 38120 if y < 2022 else 42500)
        elif c == "HRV":
            cap = (
                (3000000 if y < 2020 else 7500000) / fx.HRK
                if y < 2023
                else 995421.06 if y == 2023 else 1e6
            )
            cit = (x < cap) * (top - low) * p
        elif c == "LTU":
            cap = (500000 if y <= 2011 else 1000000) / fx.LTL if y <= 2014 else 300000
            cit = ((n <= 10) & (x <= cap)) * (top - low) * p
        elif c == "POL":
            prior = 1.2e6 if y < 2020 else 2e6
            current = 1.2e6 if y < 2021 else 2e6
            cit = ((x * 1.23 <= prior) & ((x <= current) | (y < 2019))) * (top - low) * p
        elif c == "PRT":
            cit = (top - low) * np.minimum(p, 15000 if y < 2020 else 25000 if y < 2023 else 50000)
        elif c == "SVK":
            cap = 100000 if y in [2020, 2025] else 60000 if y == 2024 else 49790
            cit = (x <= cap) * (0.21 - low) * p
        else:
            raise ValueError((c, y))
    micro = z.copy()
    if not has_micro:
        return cit, micro
    due = top * p - cit
    if c == "PRT":
        if y >= 2014:
            floor = {2014: 4122, 2015: 4242, 2016: 4452, 2017: 4678.8, 2018: 4872}.get(y, 0.0)
            alt = np.maximum(x * 0.1, floor)
            cap = 15000 if y < 2020 else 25000 if y < 2023 else 50000
            micro = (x <= 200000) * np.maximum(
                0, due - top * alt + (top - low) * np.minimum(alt, cap)
            )
    elif c == "SVN":
        cap = 50000 if y <= 2014 else 100000
        micro = (x <= cap) * np.maximum(0, due - top * (0.3 if y <= 2014 else 0.2) * x)
    elif c == "ROU":
        if y <= 2012:
            micro = ((n <= 9) & (x <= 1e5)) * np.maximum(0, due - 0.03 * x)
        elif y <= 2022:
            cap = 65000 if y < 2016 else 100000 if y == 2016 else 500000 if y == 2017 else 1e6
            rate = 0.03 if y < 2016 else np.where(n < 2, 0.02, 0.01) if y == 2016 else 0.01
            micro = (x <= cap) * (due - rate * x)
        else:
            alt = 0.01 * x if y == 2023 else quarterly_romania(x, [0.25] * 4)
            elect = (x <= (250000 if y == 2025 else 500000)) & (due > alt) & ~history["out"]
            history["out"] |= history["active"] & ~elect
            history["active"] = elect
            micro = elect * (due - alt)
    elif c == "HUN":
        if y >= 2013:
            soc, training, k = hungary_rates(y)
            charge = (soc + training) * w * n
            wage = w * n
            basis = p + charge + wage if y <= 2016 else wage
            limit = 5e8 if y <= 2018 else 1e9 if y <= 2020 else 3e9
            ok = (x * fx.HUF <= limit) & (n <= (25 if y <= 2016 else 50))
            micro = ok * np.maximum(0, due + charge - k * basis)
    elif c == "LVA":
        if y >= 2018:
            due = z
        cap = 70000 / fx.LVL if y <= 2013 else 1e5 if y <= 2017 else 40000
        ok = (n <= 5) & (x <= cap) & (w <= 12 * (500 / fx.LVL if y <= 2013 else 720))
        cost = latvia_rates(y) * w + 12 * (0.25 / fx.LVL if y <= 2013 else 0.36)
        micro = ok * np.maximum(0, due + cost * (1 if y == 2021 else n) - latvia_micro_tax(y, x))
    else:
        raise ValueError(c)
    return cit, micro


def payroll(c, y, n, w, schedule, fx):
    """Recurring relief only; omit contingent future hiring and training."""
    staff = n - 1
    if c == "AUT":
        bill = w * n / 12
        return 12 * (bill <= 1460) * np.minimum(bill, 1095) * schedule.AT_DB_pct / 100
    if c == "NLD" and y >= 2022:
        gap = (schedule.NL_high_pct - schedule.NL_low_pct) / 100
        return (staff * w <= schedule.NL_cut_EUR) * staff * w * gap
    if c == "GBR" and 2020 <= y <= 2024:
        liability = 0.138 * n * np.maximum(w * fx.GBP - 52 * schedule.UK_weekly_ST_GBP, 0)
        cap = 4000 if y <= 2021 else 5000
        return (n > 1) * (liability < 1e5) * np.minimum(liability, cap) / fx.GBP
    return np.zeros_like(w)

"""SBII-G: statutory savings on a fixed, synthetic portfolio."""

from pathlib import Path
import numpy as np
import pandas as pd
from .filing import filing, review
from .rules import audit, direct, payroll

INPUT = Path(__file__).resolve().parent / "inputs"
ROOT = INPUT.parent.parent
KEY = ["iso3", "year"]
FISCAL = ["CIT", "special", "payroll", "VAT"]
ADMIN = ["audit", "reporting", "incremental_filing"]


def read(name):
    return pd.read_csv(INPUT / (name + ".csv"))


def components():
    firms = read("profiles")
    weights = firms.mid.to_numpy()
    x, n, w, margin, ratio, q, b = [
        firms[k].to_numpy() for k in ["x", "n", "w", "margin", "ratio", "q", "consumer"]
    ]
    sectors = firms.nace_r2.to_numpy()
    assert len(firms) == 960 and np.isclose(weights.sum(), 1) and (weights >= 0).all()
    assert (x > 0).all() and (n >= 1).all()
    observed = firms.groupby(["nace_r2", "size_emp"]).mid.sum().sort_index()
    target = read("eu_cells").set_index(["nace_r2", "size_emp"]).freq.sort_index()
    assert observed.index.equals(target.index)
    np.testing.assert_allclose(observed, target, atol=1e-12, rtol=0)
    turnover = weights @ x
    fx = pd.read_csv(ROOT / "inputs_exchange_rates.csv").set_index("currency").lcu_per_eur
    fees = read("fees").sort_values("from_sek")
    assert fees.from_sek.iloc[0] == 0 and fees.from_sek.is_unique
    band = np.searchsorted(fees.from_sek, x * fx.SEK, side="right") - 1
    price = fees.annual_sek.to_numpy()[band] / fx.SEK

    rules = read("administration").set_index(KEY).sort_index()
    taxes = read("profit_tax").set_index(KEY).sort_index()
    vat = read("vat").set_index(KEY).sort_index()
    pay = read("payroll").set_index("year")
    policy = pd.read_csv(ROOT / "inputs_policy.csv")
    micro = (
        policy.loc[policy.parameter == "micro_available"]
        .set_index(KEY)
        .value.astype(int)
        .sort_index()
    )
    for table in (rules, taxes, vat, micro):
        assert table.index.is_unique and table.index.equals(rules.index) and len(table) == 496
    assert vat.model_status.isin(["ceiling_screen", "not_available_in_scope"]).all()
    assert vat.strict_limit.dtype == bool and taxes.general_profit_bracket_scope_flag.dtype == bool
    assert np.isfinite(vat.standard_pct).all()
    eligible_vat = vat.model_status.eq("ceiling_screen")
    for col in ["goods_limit", "receipts_limit"]:
        assert vat[col].notna().equals(eligible_vat)
    results = []
    for r in rules.reset_index().itertuples():
        c, y = r.iso3, r.year
        if y == 2010:
            history = {"active": np.zeros(len(x), bool), "out": np.zeros(len(x), bool)}
        v = vat.loc[c, y]
        t = v.standard_pct / 100
        exempt = np.zeros(len(x))
        if v.model_status == "ceiling_screen":
            limits = np.where(np.isin(sectors, ["C", "G47"]), v.goods_limit, v.receipts_limit)
            allowed = (x < limits) if v.strict_limit else (x <= limits)
            exempt = allowed * np.maximum(0, x * t * (b - q) / (1 + b * t))

        cit, special = direct(
            c, y, x, n, x * margin, w, fx, taxes.loc[c, y], micro.loc[c, y], history
        )
        if c == "HUN" and y >= 2013:
            limit = 5e8 if y <= 2018 else 1e9 if y <= 2020 else 3e9
            special = np.where(x * ratio * fx.HUF <= limit, special, 0.0)
        qualified = audit(r, x, n, fx, ratio)
        lighter = review(c, y, qualified, x, n, ratio)
        assert (lighter <= qualified).all()
        simplified = (r.abridged_available == 1) & (x <= 700000) & (n <= 10)
        saved = filing(c, y, x, sectors, t, q, fx, r.filing_available)[0]
        filing_value = 60.0 * saved if c != "CHE" or y >= 2025 else np.zeros_like(x)

        # Only the incremental filing benefit above VAT exemption is counted.
        euros = dict(
            CIT=cit,
            special=np.maximum(0, special),
            payroll=payroll(c, y, n, w, pay.loc[y], fx),
            VAT=exempt,
            audit=qualified * price - 0.5 * lighter * price,
            reporting=92.0 * simplified,
            incremental_filing=np.maximum(0, filing_value - exempt),
        )
        np.testing.assert_allclose(
            exempt + euros["incremental_filing"], np.maximum(exempt, filing_value), atol=1e-10
        )
        results.append(
            dict(
                iso3=c,
                year=y,
                **{k: 100 * (weights @ amount) / turnover for k, amount in euros.items()}
            )
        )
    d = pd.DataFrame(results)
    assert np.isfinite(d[FISCAL + ADMIN]).all().all() and (d[FISCAL + ADMIN] >= -1e-12).all().all()
    d["fiscal"] = d[FISCAL].sum(axis=1)
    d["administrative"] = d[ADMIN].sum(axis=1)
    d["sbii_g"] = d.fiscal + d.administrative
    return d

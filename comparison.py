"""Construct v0.2.0 tables locally. No network or firm-level data needed."""

from pathlib import Path
import numpy as np
import pandas as pd
from generosity.model import components, FISCAL, ADMIN, KEY

ROOT = Path(__file__).resolve().parent
SCORES = ["sbii_t", "sbii_g"]


def ranked(data, annual):
    d = data.copy()
    for score in SCORES:
        v = d[score].round(10)
        if annual:
            v = v.groupby(d.year)
        d[score + "_rank"] = v.rank(ascending=False, method="average")
    d["rank_gain_g"] = d.sbii_t_rank - d.sbii_g_rank
    return d.sort_values((["year"] if annual else []) + ["sbii_t_rank", "iso3"]).reset_index(
        drop=True
    )


def tables():
    t = pd.read_csv(ROOT / "data_corporate.csv").rename(columns={"sbii": "sbii_t"})
    d = (
        t[["iso3", "country", "year", "sbii_t"]]
        .merge(components(), on=KEY, how="outer", validate="1:1")
        .sort_values(KEY)
    )
    assert len(d) == 496 and not d.isna().any().any()
    assert d.iso3.nunique() == 31 and set(d.year) == set(range(2010, 2026))
    assert d.groupby("iso3").country.nunique().eq(1).all()
    fields = ["iso3", "country", "year"]
    g = d[fields + ["sbii_g", "fiscal", "administrative"] + FISCAL + ADMIN]
    annual = ranked(d[fields + SCORES], True).sort_values(KEY).reset_index(drop=True)
    means = d.groupby(fields[:2], as_index=False)[SCORES + ["fiscal", "administrative"]].mean()
    ranks = ranked(means, False)
    return {
        "data_generosity.csv": g.reset_index(drop=True),
        "data_sbii.csv": annual,
        "country_rankings.csv": ranks,
    }


def rebuild(check=True):
    target = ROOT / "build"
    target.mkdir(exist_ok=True)
    for name, df in tables().items():
        df.to_csv(target / name, index=False, float_format="%.15g")
        if check:
            supplied = pd.read_csv(ROOT / name)
            pd.testing.assert_frame_equal(
                df, supplied, check_dtype=False, check_exact=False, rtol=0, atol=1e-12
            )
    print(
        "Verified 496 T/G pairs and 31 country rankings." if check else "Tables written to build/."
    )


if __name__ == "__main__":
    rebuild()

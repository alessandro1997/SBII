"""Annual end-year scenario schedules, NOT newly verified annual statutes.
Domestic established compliant registrant, no cross-border/group transactions,
no new-registrant exclusions; optional relief elected. Common prices.
"""

import numpy as np


def swiss(y, gross, fx):
    cap, liability, maximum = (
        (5000000, 100000, 0.064)
        if y == 2010
        else (
            (5020000, 109000, 0.067)
            if y < 2018
            else (5005000, 103000, 0.065) if y < 2024 else (5024000, 108000, 0.068)
        )
    )
    possible = gross * fx.CHF <= cap
    clear = possible & (gross * fx.CHF * maximum <= liability)
    return clear, possible


def filing(c, y, r, b, rate, q, fx, present):
    gross = r * (1 + rate)
    due = rate * r * (1 - q)
    goods = np.isin(b, ["C", "G47"])

    def gate(ok, count=8):
        return np.asarray(ok, dtype=float) * count

    def tier(t, lo, hi, small=11):
        return np.where(t <= lo, small, gate(t <= hi))

    def out(v, scope, source=""):
        return np.broadcast_to(v, r.shape), scope, source

    if not present:
        return out(0, "scoped absence")
    if c == "AUT":
        return out(gate(r <= (30000 if y == 2010 else 100000)), "turnover")
    if c == "BEL":
        return out(
            gate(r <= (1e6 if y < 2014 else 2.5e6)),
            "ordinary goods; restricted goods excluded",
            "be_0 be14_1",
        )
    if c == "CHE":
        if y >= 2025:
            return out(gate(r * fx.CHF <= 5005000, 3), "annual permission")
        clear, _ = swiss(y, gross, fx)
        return out(
            gate(clear, 2),
            "net method; highest rate sufficient test only; exclude from total",
            "ch_2 ch2_0 ch2011_2 chhigh_0 chrate_0",
        )
    if c == "CZE":
        return out(gate(r * fx.CZK <= (15e6 if y >= 2025 else 10e6)), "turnover")
    if c == "DEU":
        return out(
            tier(due, 2000 if y == 2025 else 1000, 9000 if y == 2025 else 7500, 12),
            "prior liability; assume advance waiver, annual statement remains",
            "de_0",
        )
    if c == "DNK":
        return out(
            tier(r * fx.DKK, 1e6 if y < 2014 else 5e6, 15e6 if y < 2014 else 50e6, 10), "turnover"
        )
    if c == "ESP":
        return out(gate(r <= 6010121.04), "turnover")
    if c == "FIN":
        return out(
            tier(r, 25000 if y < 2017 else 30000, 50000 if y < 2017 else 100000), "turnover", "fi_3"
        )
    if c == "FRA":
        u, l = (
            (766000, 231000)
            if y == 2010
            else (
                (777000, 234000)
                if y <= 2013
                else (
                    (783000, 236000)
                    if y <= 2016
                    else (
                        (789000, 238000)
                        if y <= 2019
                        else (818000, 247000) if y <= 2022 else (840000, 254000)
                    )
                )
            )
        )
        eligible = (r <= np.where(goods | (b == "I"), u, l)) & ((due <= 15000) | (y < 2015))
        return out(
            gate(eligible, 11),
            "RSI; prior liability from 2015; no payment saving",
            "fr_0 fr2_0 fr15_0",
        )
    if c == "GBR":
        return out(gate(r * fx.GBP <= 1.35e6, 3), "turnover")
    if c == "HRV":
        ceiling = (
            (300000 if y <= 2012 else 800000) / fx.HRK
            if y < 2023
            else (106178.25 if y == 2023 else 110000)
        )
        return out(gate(gross < ceiling), "gross sales", "hr12_0 hr2_0 hr23_0 hr4_1")
    if c == "HUN":
        annual = (due * fx.HUF < 250000) & ((r * fx.HUF <= 50e6) | (y < 2015))
        return out(
            np.where(annual, 11, gate(due * fx.HUF < 1e6)),
            "stable prior liability and no EU VAT ID",
            "hu_0 hu2_1 hu15_1",
        )
    if c == "IRL":
        return out(
            np.where(due <= 3000, 4, gate(due <= 14400, 3)),
            "positive liability; four-monthly intermediate band; timing sensitivity",
            "ir_0 ir_1",
        )
    if c == "ISL":
        return out(
            gate(r * fx.ISK < (1.4e6 if y < 2012 else 3e6 if y < 2018 else 4e6), 5),
            "annual; preceding turnover",
        )
    if c == "LTU":
        return out(
            gate(
                r <= (200000 / fx.LTL if y < 2015 else 60000 if y < 2019 else 300000),
                10 if y < 2019 else 8,
            ),
            "half-year then quarter",
            "lt10_0 lt15_1 lt_0",
        )
    if c == "LUX":
        return out(np.where(r < 112000, 11, gate(r <= 620000)), "turnover")
    if c == "LVA":
        low, high = (10000 / fx.LVL, 35000 / fx.LVL) if y < 2014 else (14228.72, 50000)
        return out(
            tier(r, low, high, 10) if y < 2017 else gate(r <= high),
            "domestic; no new registration",
            "lv10_0 lv14_1 lv2_1 lv17_1 lv_0",
        )
    if c == "MLT":
        if y == 2025:
            return out(
                gate(r <= 35000, 3), "domestic threshold; no commissioner override", "mt2_1 mtnew_0"
            )
        limit = np.where(
            goods,
            28000,
            24000 if y >= 2021 else np.where(b == "I", 19000, 12000 if y < 2018 else 17000),
        )
        return out(
            gate(r <= limit, 3), "third column; services mix conditional", "mt3_0 mt5_0 mt7_0 mt6_0"
        )
    if c == "NOR":
        return out(gate(r * fx.NOK <= 1e6, 5), "turnover")
    if c == "POL":
        return out(
            gate(gross <= (1200000 if y < 2023 else 2000000)),
            "gross EUR gate, no PLN rounding; established ordinary payer",
            "pl_1",
        )
    if c == "PRT":
        return out(gate(r < 650000), "turnover")
    if c == "ROU":
        return out(gate(r <= 100000), "no intra-EU acquisitions")
    if c == "SVK":
        return out(
            gate(r < (331939.19 if y < 2012 else 100000)), "preceding turnover", "sk3_0 sk_0"
        )
    if c == "SVN":
        return out(gate(r < 210000), "turnover")
    if c == "SWE":
        return out(tier(r * fx.SEK, 1e6, 40e6), "turnover")
    raise ValueError((c, y))


def review(c, y, eligible, x, n, ratio=0.5):
    a = x * ratio
    if c == "EST" and y >= 2016:
        t = 1600000 if y < 2025 else 2000000
        lower = ((x > t).astype(int) + (a > t / 2) + (n > 24)) >= 2
        return eligible & (lower | (x > 3 * t) | (a > 1.5 * t) | (n > 72))
    if c in ["CYP", "ISL", "EST", "CHE"]:
        return eligible.copy()
    if c == "MLT" and y == 2025:
        return eligible & ~((x <= 93000) & (a <= 46600) & (n <= 2))
    if c == "LVA" and y >= 2016:
        t = 800000 if y < 2024 else 1000000
        return eligible & (((x > t).astype(int) + (a > t / 2) + (n > 25)) >= 2)
    return np.zeros(len(x), bool)

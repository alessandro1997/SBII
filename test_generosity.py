"""Policy-only validation for the matched annual panel."""

from types import SimpleNamespace
import unittest
import numpy as np
import pandas as pd

from comparison import ROOT, ranked, tables
from generosity.model import ADMIN, FISCAL, KEY
from generosity.rules import direct


class TestGenerosity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.outputs = tables()
        cls.annual = cls.outputs["data_sbii.csv"].set_index(KEY)
        cls.g = cls.outputs["data_generosity.csv"].set_index(KEY)
        cls.period = cls.outputs["country_rankings.csv"].set_index("iso3")

    def test_published_t_unchanged(self):
        old = pd.read_csv(ROOT / "data_corporate.csv").set_index(KEY).sort_index()
        pd.testing.assert_series_equal(self.annual.sbii_t, old.sbii, check_names=False)
        self.assertTrue(self.annual.groupby(level="iso3").size().eq(16).all())

    def test_snapshots_and_accounting(self):
        for name, output in self.outputs.items():
            pd.testing.assert_frame_equal(
                output,
                pd.read_csv(ROOT / name),
                check_dtype=False,
                check_exact=False,
                atol=1e-12,
                rtol=0,
            )
        g = self.g
        self.assertTrue((g[FISCAL + ADMIN] >= 0).all().all())
        np.testing.assert_allclose(g[FISCAL].sum(axis=1), g.fiscal)
        np.testing.assert_allclose(g[ADMIN].sum(axis=1), g.administrative)
        np.testing.assert_allclose(g.fiscal + g.administrative, self.annual.sbii_g)
        self.assertAlmostEqual(g.loc[("FRA", 2025), "sbii_g"], 0.954561371478944, places=11)

    def test_special_regime_net_of_reduced_rate(self):
        tax = SimpleNamespace(
            standard_rate_pp=21,
            implied_lower_rate_pp=17,
            cit_gap_pp=4,
            general_profit_bracket_scope_flag=False,
        )
        x = np.array([100000.0])
        cit, extra = direct("PRT", 2023, x, None, 0.2 * x, None, None, tax, True, {})
        # Ordinary 4200, reduced 3400, special 1700. Count the rate saving once.
        self.assertAlmostEqual(cit[0], 800)
        self.assertAlmostEqual(extra[0], 1700)
        self.assertAlmostEqual(cit[0] + extra[0], 2500)

    def test_period_ranks_from_mean_scores(self):
        for score in ["sbii_t", "sbii_g"]:
            means = self.annual.groupby(level="iso3")[score].mean()
            ranks = means.round(10).rank(ascending=False)
            pd.testing.assert_series_equal(
                self.period[score + "_rank"].sort_index(), ranks, check_names=False
            )
        self.assertAlmostEqual(
            self.period.sbii_t_rank.corr(self.period.sbii_g_rank), 0.5693548387096774, places=10
        )
        self.assertEqual(self.period.loc["ESP", "rank_gain_g"], 20)

    def test_annual_ranks_and_ties(self):
        d = pd.DataFrame(
            dict(
                year=[2011, 2011, 2011, 2012],
                iso3=list("ABCA"),
                sbii_t=[0.5, 0.5 + 1e-13, 0.2, 0.1],
                sbii_g=[1, 2, 3, 1],
            )
        )
        r = ranked(d, True)
        self.assertEqual(r.sbii_t_rank.tolist(), [1.5, 1.5, 3, 1])
        self.assertEqual(r.sbii_g_rank.tolist(), [3, 2, 1, 1])


if __name__ == "__main__":
    unittest.main()

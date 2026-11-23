import unittest
import numpy as np
import pandas as pd
from build_user_guides import evidence_flags
from validate_release import validate_panel,SCORES


class ReleaseTests(unittest.TestCase):
    def panel(self):
        return pd.DataFrame([dict(iso3='TST',country='Test',year=2023,sbii=.5,**{s:.5 for s in SCORES})])

    def test_valid_panel(self):
        validate_panel(self.panel(),'test',{('TST',2023)},True)

    def test_duplicate_rejected(self):
        with self.assertRaises(AssertionError):validate_panel(pd.concat([self.panel()]*2),'test')

    def test_range_rejected(self):
        f=self.panel();f.loc[0,'cit_score']=1.01
        with self.assertRaises(AssertionError):validate_panel(f,'test')

    def test_infinity_rejected(self):
        f=self.panel();f.loc[0,'cit_score']=np.inf
        with self.assertRaises(AssertionError):validate_panel(f,'test')

    def test_missing_component_cannot_be_renormalized(self):
        f=self.panel();f.loc[0,'cit_score']=np.nan
        with self.assertRaises(AssertionError):validate_panel(f,'test')

    def test_unknown_aggregate_retained(self):
        f=self.panel();f.loc[0,['cit_score','sbii']]=np.nan
        validate_panel(f,'test')

    def test_grid_rejected(self):
        with self.assertRaises(AssertionError):validate_panel(self.panel(),'test',{('TST',2024)})

    def test_wrong_aggregate_rejected(self):
        f=self.panel();f.loc[0,'sbii']=.6
        with self.assertRaises(AssertionError):validate_panel(f,'test')

    def test_evidence_flags_can_overlap(self):
        f=evidence_flags('verified_scoped_absence','intervening continuity inferred')
        self.assertTrue(f['observed_verified_or_dated_label'])
        self.assertTrue(f['scoped_absence_or_exclusion_label'])
        self.assertTrue(f['continuity_or_inference'])

    def test_structural_missingness_separate(self):
        f=evidence_flags('not_applicable_no_headcount_test')
        self.assertTrue(f['structural_inapplicability_label'])
        self.assertFalse(f['continuity_or_inference'])


if __name__=='__main__':unittest.main()

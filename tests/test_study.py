import unittest
from build import read_counts, summarize

class Study(unittest.TestCase):
    def setUp(self):
        self.rows=read_counts()
        self.results=summarize(self.rows)

    def test_structure(self):
        self.assertEqual(len(self.rows),120)
        self.assertEqual(len(self.results),20)
        self.assertNotIn(2020,{r['year'] for r in self.rows})

    def test_pooled_totals(self):
        self.assertEqual([(r['enrolled'],r['tested'],r['proficient']) for r in self.results[-4:]],
                         [(228,172,155),(8050,3865,3266),(228,174,153),(8041,3928,3149)])

    def test_bounds(self):
        for r in self.results[-4:]:
            self.assertLessEqual(r['lower_pct'],r['proficiency_pct'])
            self.assertGreaterEqual(r['upper_pct'],r['proficiency_pct'])
            self.assertAlmostEqual(r['upper_pct']-r['lower_pct'],100-r['participation_pct'],places=3)

    def test_grade_five_suppression(self):
        subset=[r for r in self.rows if r['year']==2021 and r['grade']==5 and r['group']!='all']
        self.assertEqual([r['proficient'] for r in subset],[None]*4)

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            summarize(self.rows+self.rows[:1])

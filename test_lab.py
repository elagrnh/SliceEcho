import unittest
import lab
from app import compute


class TomographyTests(unittest.TestCase):
    def test_support(self):
        line = lab.project(1,0)
        self.assertEqual(line[0],0)
        self.assertGreater(line[lab.D//2],0)

    def test_zero_filter_input(self):
        self.assertEqual(lab.filter_line([0]*lab.D,100),[0]*lab.D)

    def test_more_views(self):
        self.assertGreater(compute({'views':9})['metrics'][2],compute({'views':108})['metrics'][2])

    def test_shapes(self):
        d = compute({})
        self.assertEqual(len(d['sino']),36)
        self.assertEqual(len(d['sino'][0]),lab.D)
        self.assertEqual(len(list(lab.rows(d))),lab.N**2+1)

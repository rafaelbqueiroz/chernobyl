import csv
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import parse_qs

import numpy as np

from baseline import registry_request, YEARS, COUNTIES, axes, wrong
from analysis import test as conditional_test, expected, shrink

class SwedenTests(unittest.TestCase):
    def test_window(self):
        self.assertEqual(YEARS,list(range(1970,1986)))
        for m in (0,1):
            args=parse_qs(registry_request(m).data.decode())
            self.assertEqual([int(v) for v in args['vAR'][0].split(';') if v],YEARS[::-1])
            self.assertEqual(args['vKON'],[';1;;2;'])
        self.assertEqual(axes(COUNTIES)['Tid'],list(map(str,range(1969,1986))))

    def test_rounding(self):
        self.assertFalse(wrong(1,3.33,30000))
        self.assertTrue(wrong(1,3.34,30000))

    def test_internal_standard(self):
        n=np.array([[4,1],[4,3]])
        p=np.array([[1,2],[3,2]])
        e,_,_=expected(n,p)
        np.testing.assert_allclose(e,[4,8])
        self.assertEqual(e.sum(),n.sum())

    def test_equal_rates(self):
        n=np.array([[2,0,5],[2,0,5]])
        _,_,adj,stats=conditional_test(n,np.ones_like(n),10,200)
        self.assertEqual(stats[-1],1)
        self.assertTrue((adj==1).all())

    def test_shrink(self):
        o=np.array([3,10,22])
        e=np.array([10,10,10])
        _,post,interval=shrink(o,e)
        self.assertTrue(np.all(np.abs(post-1)<=np.abs(o/e-1)))
        self.assertTrue((interval[0]<interval[1]).all())

    def test_release_tables(self):
        root=Path(__file__).parent
        rows=list(csv.DictReader((root/'counties.csv').read_text().splitlines()))
        self.assertEqual(len(rows),21)
        self.assertEqual([int(r['code']) for r in rows],list(map(int,COUNTIES[1:])))
        self.assertEqual(sum(int(r['observed']) for r in rows),5324)
        self.assertAlmostEqual(sum(float(r['expected']) for r in rows),5324,places=3)
        for r in rows:
            self.assertAlmostEqual(float(r['sir']),int(r['observed'])/float(r['expected']),places=4)
        self.assertEqual(len(ET.parse(root/'forest.svg').findall('.//{*}circle')),21)

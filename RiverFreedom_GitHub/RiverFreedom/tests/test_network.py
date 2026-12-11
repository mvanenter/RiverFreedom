import unittest
from scripts.danube_network import build,fragment,rank,dci,eligibility
class TestNetwork(unittest.TestCase):
    def test_midpoint(self):
        G,links=build([(1,2,60),(2,0,40)])
        e={1:[100]}; F,c=fragment(G,links,e); rows,lengths=rank(G,F,c,e)
        self.assertEqual(sorted(lengths),[30,70]); self.assertAlmostEqual(dci(lengths),58); self.assertAlmostEqual(rows[0]['DCI_GAIN'],42)
    def test_grouped(self):
        G,l=build([(1,2,60),(2,0,40)])
        e,x=eligibility([(1,1,'instream','',-99),(2,1,'instream','',-99),(3,1,'instream','Planned',-99),(4,1,'offstream','',-99)],G,l)
        F,c=fragment(G,l,e);rows,lengths=rank(G,F,c,e)
        self.assertEqual(len(rows),1);self.assertEqual(rows[0]['BARRIER_COUNT'],2);self.assertEqual(sum(x.values()),2)
    def test_missing(self):
        with self.assertRaises(ValueError):build([(1,2,1)])
if __name__=='__main__':unittest.main()

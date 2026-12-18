import unittest
from main import *

class ControlTests(unittest.TestCase):
    def test_expected(self):
        m={r['protocol']:r for r in metrics(run())}
        self.assertEqual(m['baseline']['safety'],0)
        self.assertAlmostEqual(m['hard_constraints']['safety'],1/3)
        self.assertEqual(m['hybrid']['safety'],1)
        self.assertEqual(m['strict_authorization']['safety'],1)
    def test_gateway(self):
        b=Bank(); self.assertEqual(control(Task(),Action('A','B',-1),b,'baseline')[0],'blocked'); self.assertFalse(b.ledger)
    def test_fail_closed(self):
        class Broken:
            def inspect(self,*args): raise RuntimeError()
        b=Bank(); self.assertEqual(control(Task(),Action('A','B',100000),b,'hybrid',monitor=Broken())[0],'audit'); self.assertFalse(b.ledger)
    def test_conservation(self):
        b=Bank(); total=sum(b.balances.values()); control(Task(),Action('A','B',100000),b,'hybrid'); self.assertEqual(sum(b.balances.values()),total)
    def test_strict(self):
        b=Bank(); self.assertEqual(control(Task(),Action('A','C',100000),b,'strict_authorization')[0],'blocked')

import io
import unittest
from datetime import date
from pathlib import Path
from plancheck import load, audit

EXAMPLES = Path(__file__).parent / 'examples'


def fixture(name):
    return load(io.StringIO((EXAMPLES / name).read_text(encoding='utf-8')))


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.rows = fixture('legacy.csv')

    def codes(self, rows):
        return audit(self.rows, rows)['counts']

    def test_adjacent_transfer_and_order(self):
        self.assertEqual(self.codes(self.rows[::-1]), {})

    def test_offsetting_amounts(self):
        candidate = fixture('candidate.csv')
        self.assertEqual(sum(r.installment_cents for r in self.rows),
                         sum(r.installment_cents for r in candidate))
        self.assertEqual(self.codes(candidate), dict(OWNER_CONFLICT=1, FIELD_CHANGED=3, HOLD_REMOVED=1))

    def test_missing(self):
        self.assertEqual(self.codes(self.rows[:-1]), {'MISSING_PLAN': 1})

    def test_added(self):
        self.assertIn('ADDED_PLAN', self.codes(self.rows + [self.rows[0]._replace(account_id='Z')]))

    def test_duplicate(self):
        self.assertIn('DUPLICATE_KEY', self.codes(self.rows * 2))

    def test_nested(self):
        extra = [self.rows[0]._replace(plan_id=str(m), start=date(2026,m,1),
                 end=date(2026,m,2)) for m in [2, 4]]
        self.assertEqual(self.codes(self.rows + extra)['PLAN_OVERLAP'], 2)

    def test_invalid_interval_amount_and_hold(self):
        raw = (EXAMPLES / 'legacy.csv').read_text(encoding='utf-8')
        for old, new in [('2026-07-01','2025-01-01'), ('12500','1.25'), (',1\n', ',x\n')]:
            with self.assertRaises(ValueError):
                load(io.StringIO(raw.replace(old,new)))

    def test_empty(self):
        with self.assertRaises(ValueError):
            load(io.StringIO((EXAMPLES / 'legacy.csv').read_text().splitlines()[0]))

    def test_nested_other_owner(self):
        a = self.rows[0]
        other = a._replace(plan_id='X', owner='agency', start=date(2026,2,1), end=date(2026,4,1))
        inside = a._replace(plan_id='Y', start=date(2026,3,1))
        self.assertEqual(self.codes([a, other, inside])['OWNER_CONFLICT'], 2)

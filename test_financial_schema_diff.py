import unittest
from financial_schema_diff import audit

class AuditTests(unittest.TestCase):
    def test_same(self):
        result = audit({'old': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}]})
        self.assertEqual(result["issues"], [])
    def test_removed(self):
        result = audit({'old': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': []})
        self.assertEqual(result["issues"][0]["type"], 'removed_concept')
    def test_added(self):
        result = audit({'old': [], 'new': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}]})
        self.assertEqual(result["changes"][0]["type"], 'added_concept')
    def test_rename(self):
        result = audit({'old': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': [{'id': 'RevenueNet', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'renames': {'Revenue': 'RevenueNet'}})
        self.assertEqual(result["changes"][0]["type"], 'rename')
    def test_period_semantics(self):
        result = audit({'old': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'instant', 'sign': 'credit'}]})
        self.assertEqual(result["issues"][0]["field"], 'period_type')
    def test_currency_change(self):
        result = audit({'old': [{'id': 'Revenue', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': [{'id': 'Revenue', 'unit': 'USD', 'period_type': 'duration', 'sign': 'credit'}]})
        self.assertEqual(result["issues"][0]["field"], 'unit')
    def test_collision(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'old': [{'id': 'A', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}, {'id': 'B', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': [{'id': 'B', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'renames': {'A': 'B'}})
    def test_duplicate(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'old': [{'id': 'A', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}, {'id': 'A', 'unit': 'INR', 'period_type': 'duration', 'sign': 'credit'}], 'new': []})

if __name__ == "__main__":
    unittest.main()

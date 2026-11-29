import unittest
from pathlib import Path

from tools.check_financials import calculate
from tools.check_installation import check


def assumptions(**updates):
    data = {
        "unit_price": "20",
        "units_per_month": "100",
        "variable_cost_per_unit": "5",
        "fixed_monthly_cost": "1000",
        "startup_cost": "3000",
    }
    data.update(updates)
    data["provenance"] = {field: "Illustrative assumption, not a market quote" for field in data}
    return data


class CheckTests(unittest.TestCase):
    def test_monthly_arithmetic(self):
        result = calculate(assumptions())
        self.assertEqual(result["operating_profit"], "500.00")
        self.assertEqual(result["break_even_units_per_month"], 67)
        self.assertEqual(result["simple_payback_months"], "6.00")

    def test_loss_does_not_have_payback(self):
        result = calculate(assumptions(units_per_month="1"))
        self.assertIsNone(result["simple_payback_months"])
        self.assertIsNone(calculate(assumptions(unit_price="4"))["break_even_units_per_month"])

    def test_bad_inputs_rejected(self):
        for value in ["NaN", "Infinity", "-1", True]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate(assumptions(unit_price=value))
        data = assumptions()
        data["provenance"] = {}
        with self.assertRaises(ValueError):
            calculate(data)

    def test_portable_skill_references(self):
        self.assertIn("valid", check(Path("skills/business-expert")))

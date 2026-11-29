"""Calculate a small monthly operating model from explicit assumptions."""

import argparse
import json
from decimal import ROUND_CEILING, Decimal, InvalidOperation
from pathlib import Path

FIELDS = [
    "unit_price",
    "units_per_month",
    "variable_cost_per_unit",
    "fixed_monthly_cost",
    "startup_cost",
]


def calculate(inputs):
    values = {}
    for field in FIELDS:
        if field not in inputs or isinstance(inputs[field], bool):
            raise ValueError(f"Missing numeric assumption: {field}")
        try:
            value = Decimal(str(inputs[field]))
        except InvalidOperation as error:
            raise ValueError(f"{field} must be numeric") from error
        if not value.is_finite() or value < 0:
            raise ValueError(f"{field} must be finite and nonnegative")
        if not inputs.get("provenance", {}).get(field):
            raise ValueError(f"{field} needs a source or explicit assumption")
        values[field] = value
    contribution = values["unit_price"] - values["variable_cost_per_unit"]
    revenue = values["unit_price"] * values["units_per_month"]
    variable = values["variable_cost_per_unit"] * values["units_per_month"]
    profit = revenue - variable - values["fixed_monthly_cost"]
    break_even = (
        (values["fixed_monthly_cost"] / contribution).to_integral_value(rounding=ROUND_CEILING)
        if contribution > 0
        else None
    )
    # Payback excludes taxes, financing, working-capital changes and growth.
    payback = values["startup_cost"] / profit if profit > 0 else None

    def money(value):
        return str(value.quantize(Decimal("0.01"))) if value is not None else None

    return {
        "currency": inputs.get("currency", "unspecified"),
        "revenue": money(revenue),
        "variable_cost": money(variable),
        "contribution_per_unit": money(contribution),
        "operating_profit": money(profit),
        "break_even_units_per_month": int(break_even) if break_even is not None else None,
        "simple_payback_months": money(payback),
        "provenance": inputs["provenance"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json", type=Path)
    args = parser.parse_args()
    print(json.dumps(calculate(json.loads(args.json.read_text())), indent=2))

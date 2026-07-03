"""Tools for evaluating real estate investments."""

from realestate.metrics import (
    cap_rate,
    cash_on_cash_return,
    dscr,
    gross_rent_multiplier,
    net_operating_income,
    one_percent_rule,
    operating_expense_ratio,
)
from realestate.mortgage import (
    amortization_schedule,
    monthly_payment,
    total_interest,
)
from realestate.valuation import (
    income_approach_value,
    price_per_sqft,
    value_from_comps,
)

__all__ = [
    "amortization_schedule",
    "cap_rate",
    "cash_on_cash_return",
    "dscr",
    "gross_rent_multiplier",
    "income_approach_value",
    "monthly_payment",
    "net_operating_income",
    "one_percent_rule",
    "operating_expense_ratio",
    "price_per_sqft",
    "total_interest",
    "value_from_comps",
]

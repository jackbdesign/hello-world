"""Core investment metrics used to evaluate rental properties."""


def net_operating_income(gross_income: float, operating_expenses: float) -> float:
    """NOI = income minus operating expenses (excludes mortgage payments).

    Operating expenses include taxes, insurance, maintenance, management,
    and vacancy losses — but never debt service.
    """
    return gross_income - operating_expenses


def cap_rate(noi: float, price: float) -> float:
    """Capitalization rate: annual NOI as a fraction of purchase price.

    A 0.06 result means a 6% cap rate.
    """
    if price <= 0:
        raise ValueError("price must be positive")
    return noi / price


def cash_on_cash_return(annual_cash_flow: float, cash_invested: float) -> float:
    """Annual pre-tax cash flow as a fraction of total cash invested.

    Cash invested is typically down payment + closing costs + upfront repairs.
    """
    if cash_invested <= 0:
        raise ValueError("cash_invested must be positive")
    return annual_cash_flow / cash_invested


def gross_rent_multiplier(price: float, gross_annual_rent: float) -> float:
    """GRM = price / gross annual rent. Lower generally means cheaper.

    Useful for quick screening; ignores expenses entirely.
    """
    if gross_annual_rent <= 0:
        raise ValueError("gross_annual_rent must be positive")
    return price / gross_annual_rent


def dscr(noi: float, annual_debt_service: float) -> float:
    """Debt Service Coverage Ratio: NOI / annual mortgage payments.

    Lenders usually want to see at least 1.2 — 1.25.
    """
    if annual_debt_service <= 0:
        raise ValueError("annual_debt_service must be positive")
    return noi / annual_debt_service


def one_percent_rule(price: float, monthly_rent: float) -> bool:
    """True if monthly rent is at least 1% of the purchase price.

    A quick screening heuristic — not a substitute for full analysis.
    """
    if price <= 0:
        raise ValueError("price must be positive")
    return monthly_rent >= 0.01 * price


def operating_expense_ratio(operating_expenses: float, gross_income: float) -> float:
    """Operating expenses as a fraction of gross income."""
    if gross_income <= 0:
        raise ValueError("gross_income must be positive")
    return operating_expenses / gross_income

"""Evaluate a sample rental property end to end.

Run with:  python examples/evaluate_property.py
"""

from realestate import (
    cap_rate,
    cash_on_cash_return,
    dscr,
    monthly_payment,
    net_operating_income,
    one_percent_rule,
)

# --- Deal assumptions (edit these!) ---------------------------------------
PRICE = 250_000
DOWN_PAYMENT_PCT = 0.20
INTEREST_RATE = 0.065
LOAN_YEARS = 30
CLOSING_COSTS = 6_000

MONTHLY_RENT = 2_100
VACANCY_RATE = 0.05  # 5% of rent lost to vacancy
MONTHLY_EXPENSES = 550  # taxes, insurance, maintenance, management
# ---------------------------------------------------------------------------

down_payment = PRICE * DOWN_PAYMENT_PCT
loan_amount = PRICE - down_payment
payment = monthly_payment(loan_amount, INTEREST_RATE, LOAN_YEARS)

gross_annual_income = MONTHLY_RENT * 12 * (1 - VACANCY_RATE)
annual_expenses = MONTHLY_EXPENSES * 12
noi = net_operating_income(gross_annual_income, annual_expenses)
annual_debt_service = payment * 12
annual_cash_flow = noi - annual_debt_service
cash_invested = down_payment + CLOSING_COSTS

print(f"Purchase price:        ${PRICE:,.0f}")
print(f"Down payment:          ${down_payment:,.0f}")
print(f"Monthly P&I payment:   ${payment:,.2f}")
print()
print(f"Net operating income:  ${noi:,.0f}/yr")
print(f"Annual cash flow:      ${annual_cash_flow:,.0f}/yr")
print()
print(f"Cap rate:              {cap_rate(noi, PRICE):.2%}")
print(f"Cash-on-cash return:   {cash_on_cash_return(annual_cash_flow, cash_invested):.2%}")
print(f"DSCR:                  {dscr(noi, annual_debt_service):.2f}")
print(f"Meets 1% rule:         {one_percent_rule(PRICE, MONTHLY_RENT)}")

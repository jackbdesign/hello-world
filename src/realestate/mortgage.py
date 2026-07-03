"""Mortgage math: payments, amortization, and interest costs."""


def monthly_payment(principal: float, annual_rate: float, years: int) -> float:
    """Monthly principal-and-interest payment for a fixed-rate loan.

    Args:
        principal: Loan amount borrowed (e.g. 300_000).
        annual_rate: Annual interest rate as a decimal (6% -> 0.06).
        years: Loan term in years (e.g. 30).

    Returns:
        The fixed monthly payment.
    """
    if principal <= 0:
        raise ValueError("principal must be positive")
    if annual_rate < 0:
        raise ValueError("annual_rate cannot be negative")
    if years <= 0:
        raise ValueError("years must be positive")

    n_payments = years * 12
    if annual_rate == 0:
        return principal / n_payments

    monthly_rate = annual_rate / 12
    factor = (1 + monthly_rate) ** n_payments
    return principal * monthly_rate * factor / (factor - 1)


def amortization_schedule(principal: float, annual_rate: float, years: int) -> list:
    """Full month-by-month amortization schedule.

    Returns a list of dicts, one per month, each with:
    ``month``, ``payment``, ``interest``, ``principal``, ``balance``.
    """
    payment = monthly_payment(principal, annual_rate, years)
    monthly_rate = annual_rate / 12
    balance = principal
    schedule = []

    for month in range(1, years * 12 + 1):
        interest = balance * monthly_rate
        principal_paid = payment - interest
        balance -= principal_paid
        # Guard against tiny floating-point residue on the final payment.
        if month == years * 12:
            balance = 0.0
        schedule.append(
            {
                "month": month,
                "payment": round(payment, 2),
                "interest": round(interest, 2),
                "principal": round(principal_paid, 2),
                "balance": round(balance, 2),
            }
        )
    return schedule


def total_interest(principal: float, annual_rate: float, years: int) -> float:
    """Total interest paid over the life of the loan."""
    payment = monthly_payment(principal, annual_rate, years)
    return payment * years * 12 - principal

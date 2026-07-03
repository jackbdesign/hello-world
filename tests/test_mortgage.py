import pytest

from realestate import amortization_schedule, monthly_payment, total_interest


def test_monthly_payment_standard_loan():
    # Well-known reference value: $300k at 6% for 30 years ≈ $1,798.65/mo
    assert monthly_payment(300_000, 0.06, 30) == pytest.approx(1798.65, abs=0.01)

def test_monthly_payment_zero_rate():
    assert monthly_payment(120_000, 0.0, 10) == pytest.approx(1000.0)

def test_monthly_payment_rejects_bad_inputs():
    with pytest.raises(ValueError):
        monthly_payment(0, 0.06, 30)
    with pytest.raises(ValueError):
        monthly_payment(100_000, -0.01, 30)
    with pytest.raises(ValueError):
        monthly_payment(100_000, 0.06, 0)

def test_amortization_schedule_shape_and_payoff():
    schedule = amortization_schedule(200_000, 0.05, 15)
    assert len(schedule) == 180
    assert schedule[0]["month"] == 1
    assert schedule[-1]["balance"] == 0.0
    # Early payments are mostly interest; later ones mostly principal.
    assert schedule[0]["interest"] > schedule[0]["principal"] * 0.5
    assert schedule[-1]["principal"] > schedule[-1]["interest"]

def test_total_interest_positive_and_consistent():
    interest = total_interest(300_000, 0.06, 30)
    payment = monthly_payment(300_000, 0.06, 30)
    assert interest == pytest.approx(payment * 360 - 300_000)
    assert interest > 0

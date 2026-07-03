import pytest

from realestate import (
    cap_rate,
    cash_on_cash_return,
    dscr,
    gross_rent_multiplier,
    net_operating_income,
    one_percent_rule,
    operating_expense_ratio,
)


def test_net_operating_income():
    assert net_operating_income(24_000, 9_000) == 15_000

def test_cap_rate():
    assert cap_rate(15_000, 250_000) == pytest.approx(0.06)
    with pytest.raises(ValueError):
        cap_rate(15_000, 0)

def test_cash_on_cash_return():
    assert cash_on_cash_return(4_500, 56_000) == pytest.approx(0.0803571, rel=1e-4)
    with pytest.raises(ValueError):
        cash_on_cash_return(4_500, 0)

def test_gross_rent_multiplier():
    assert gross_rent_multiplier(250_000, 25_000) == pytest.approx(10.0)
    with pytest.raises(ValueError):
        gross_rent_multiplier(250_000, 0)

def test_dscr():
    assert dscr(15_000, 12_000) == pytest.approx(1.25)
    with pytest.raises(ValueError):
        dscr(15_000, 0)

def test_one_percent_rule():
    assert one_percent_rule(200_000, 2_000) is True
    assert one_percent_rule(200_000, 1_999) is False
    with pytest.raises(ValueError):
        one_percent_rule(0, 2_000)

def test_operating_expense_ratio():
    assert operating_expense_ratio(9_000, 24_000) == pytest.approx(0.375)
    with pytest.raises(ValueError):
        operating_expense_ratio(9_000, 0)

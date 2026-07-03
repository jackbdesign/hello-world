import pytest

from realestate import income_approach_value, price_per_sqft, value_from_comps


def test_income_approach_value():
    assert income_approach_value(30_000, 0.06) == pytest.approx(500_000)
    with pytest.raises(ValueError):
        income_approach_value(30_000, 0)

def test_price_per_sqft():
    assert price_per_sqft(300_000, 1_500) == pytest.approx(200.0)
    with pytest.raises(ValueError):
        price_per_sqft(300_000, 0)

def test_value_from_comps():
    comps = [(200_000, 1_000), (330_000, 1_500), (240_000, 1_200)]
    # Price/sqft: 200, 220, 200 -> average ≈ 206.67
    assert value_from_comps(1_400, comps) == pytest.approx(289_333.33, abs=0.5)

def test_value_from_comps_rejects_bad_inputs():
    with pytest.raises(ValueError):
        value_from_comps(0, [(200_000, 1_000)])
    with pytest.raises(ValueError):
        value_from_comps(1_400, [])

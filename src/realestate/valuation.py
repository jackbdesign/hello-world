"""Property valuation helpers: income approach and sales comparables."""


def income_approach_value(noi: float, market_cap_rate: float) -> float:
    """Estimate value from income: NOI / market cap rate.

    If similar buildings trade at a 6% cap rate and this one produces
    $30,000 NOI, it is worth roughly $500,000.
    """
    if market_cap_rate <= 0:
        raise ValueError("market_cap_rate must be positive")
    return noi / market_cap_rate


def price_per_sqft(price: float, sqft: float) -> float:
    """Price per square foot."""
    if sqft <= 0:
        raise ValueError("sqft must be positive")
    return price / sqft


def value_from_comps(subject_sqft: float, comps: list) -> float:
    """Estimate value from comparable sales.

    Averages the price per square foot of the comps and applies it to the
    subject property's square footage.

    Args:
        subject_sqft: Square footage of the property being valued.
        comps: List of ``(sale_price, sqft)`` tuples for comparable sales.
    """
    if subject_sqft <= 0:
        raise ValueError("subject_sqft must be positive")
    if not comps:
        raise ValueError("need at least one comp")

    ppsf_values = [price_per_sqft(price, sqft) for price, sqft in comps]
    avg_ppsf = sum(ppsf_values) / len(ppsf_values)
    return avg_ppsf * subject_sqft

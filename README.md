# Real Estate Evaluation

A Python toolkit for evaluating real estate investments — mortgage math,
rental property metrics, and property valuation.

Hi, I'm Jack! I'm learning Python and using this project to automate the
real estate analysis I'd otherwise do by hand.

## What's here

```
src/realestate/       The Python package
  mortgage.py         Monthly payments, amortization schedules, total interest
  metrics.py          NOI, cap rate, cash-on-cash, GRM, DSCR, 1% rule
  valuation.py        Income-approach value, price/sqft, comps-based value
examples/             Runnable example scripts
data/                 Sample property data (CSV)
tests/                Test suite (pytest)
```

## Setup

Requires Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Try it

Evaluate a sample deal:

```bash
python examples/evaluate_property.py
```

Or use the package directly:

```python
from realestate import monthly_payment, cap_rate, net_operating_income

payment = monthly_payment(principal=240_000, annual_rate=0.065, years=30)
noi = net_operating_income(gross_income=23_940, operating_expenses=6_600)
print(f"Payment: ${payment:,.2f}/mo, cap rate: {cap_rate(noi, 250_000):.2%}")
```

## Run tests and linter

```bash
pytest          # run the test suite
ruff check .    # lint the code
```

## Ideas for what's next

- Read `data/sample_properties.csv` and rank properties by cap rate
- Add appreciation and equity projections over time
- Pull real listing data from an API
- Build a simple CLI or spreadsheet export

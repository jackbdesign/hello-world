# Real Estate Evaluation

Python toolkit for evaluating real estate investments. The owner is learning
Python — prefer clear, well-commented, beginner-friendly code over clever
one-liners, and briefly explain new concepts when introducing them.

## Layout

- `src/realestate/` — the package (src layout; installed editable via `pip install -e ".[dev]"`)
  - `mortgage.py` — payments, amortization, interest
  - `metrics.py` — NOI, cap rate, cash-on-cash, GRM, DSCR, 1% rule
  - `valuation.py` — income approach, price/sqft, comps
- `examples/` — runnable scripts
- `data/` — sample CSVs
- `tests/` — pytest suite

## Commands

- Test: `pytest`
- Lint: `ruff check .`
- Example: `python examples/evaluate_property.py`

## Conventions

- Interest rates and returns are decimals (`0.06`), not percentages (`6`)
- Money values are annual unless the name says `monthly_`
- Public functions validate inputs and raise `ValueError` with a clear message
- Every public function gets a docstring and tests

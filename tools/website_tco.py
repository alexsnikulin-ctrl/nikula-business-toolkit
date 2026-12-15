"""Nominal website TCO model; monetary values must use a single currency."""
import argparse
from decimal import Decimal

def total(initial, annual, years, migration=0, exit_cost=0):
    amounts = [Decimal(str(x)) for x in (initial, annual, migration, exit_cost)]
    if not isinstance(years, int) or years < 0 or any(not x.is_finite() or x < 0 for x in amounts):
        raise ValueError("Costs and years must be finite and nonnegative; years must be an integer")
    a, b, c, d = amounts
    return a + b * years + c + d

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("initial", "annual"):
        p.add_argument("--"+name, type=Decimal, required=True)
    p.add_argument("--years", type=int, required=True)
    p.add_argument("--migration", type=Decimal, default=0)
    p.add_argument("--exit-cost", type=Decimal, default=0)
    args = p.parse_args()
    try:
        print(f"TCO: {total(**vars(args)):,.2f}")
    except ValueError as exc:
        p.error(str(exc))

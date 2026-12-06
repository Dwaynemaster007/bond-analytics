# Bond Analytics

Price, yield to maturity, Macaulay and modified duration, convexity and the duration-convexity price-change estimate for plain-vanilla fixed-coupon bonds.

Built as part of my path toward quantitative finance and treasury work. I'm Thubelihle Dlamini, a Pricing Analyst and MSc Financial Engineering student.

## Quick start

```python
from bonds import price, yield_to_maturity, modified_duration, convexity, price_change_estimate

price(100, 0.05, 0.06, 8)                     # price of an 8-year 5% bond at a 6% yield
yield_to_maturity(95.0, 100, 0.05, 8)         # yield implied by a market price
modified_duration(100, 0.05, 0.06, 8)
convexity(100, 0.05, 0.06, 8)
price_change_estimate(100, 0.05, 0.06, 8, dy=0.005)   # approx. % price change for +50bp
```

## Tests

```bash
pip install -r requirements.txt
pytest
```

Checks include: a bond with coupon equal to yield prices at par, yield round trips, zero-coupon duration equals maturity, modified duration against a numerical derivative, and the estimate against a full repricing.

## Notes

Assumes valuation on a coupon date with a flat yield and regular periods. No day-count conventions or accrued interest. Educational code.

## Licence

MIT

import pytest

from bonds import (convexity, macaulay_duration, modified_duration, price,
                   price_change_estimate, yield_to_maturity)


def test_par_bond_prices_at_par():
    assert price(100, 0.06, 0.06, 10) == pytest.approx(100.0, abs=1e-9)


def test_discount_and_premium():
    assert price(100, 0.04, 0.06, 10) < 100 < price(100, 0.08, 0.06, 10)


def test_ytm_roundtrip():
    p = price(100, 0.05, 0.073, 7)
    assert yield_to_maturity(p, 100, 0.05, 7) == pytest.approx(0.073, abs=1e-10)


def test_zero_coupon_duration_equals_maturity():
    assert macaulay_duration(100, 0.0, 0.05, 5) == pytest.approx(5.0, abs=1e-9)


def test_modified_duration_is_price_sensitivity():
    h = 1e-6
    p0 = price(100, 0.05, 0.06, 8)
    num = -(price(100, 0.05, 0.06 + h, 8) - price(100, 0.05, 0.06 - h, 8)) / (2 * h) / p0
    assert modified_duration(100, 0.05, 0.06, 8) == pytest.approx(num, rel=1e-5)


def test_estimate_close_for_small_shift():
    dy = 0.005
    actual = price(100, 0.05, 0.06 + dy, 8) / price(100, 0.05, 0.06, 8) - 1
    assert price_change_estimate(100, 0.05, 0.06, 8, dy) == pytest.approx(actual, abs=1e-4)
    assert convexity(100, 0.05, 0.06, 8) > 0

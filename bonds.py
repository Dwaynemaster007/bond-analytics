"""Fixed-income analytics: price, yield to maturity, duration, convexity."""
from __future__ import annotations

from scipy.optimize import brentq


def cash_flows(face, coupon_rate, years, freq=2):
    """Return (times_in_years, cash_flows) for a plain-vanilla bond."""
    n = int(round(years * freq))
    c = face * coupon_rate / freq
    times = [(i + 1) / freq for i in range(n)]
    flows = [c] * n
    flows[-1] += face
    return times, flows


def price(face, coupon_rate, ytm, years, freq=2):
    """Clean price on a coupon date: present value of cash flows at the yield to maturity."""
    times, flows = cash_flows(face, coupon_rate, years, freq)
    return sum(cf / (1 + ytm / freq) ** (t * freq) for t, cf in zip(times, flows))


def yield_to_maturity(market_price, face, coupon_rate, years, freq=2):
    """Solve for the yield that reprices the bond to market_price."""
    return brentq(lambda y: price(face, coupon_rate, y, years, freq) - market_price, -0.5, 5.0, xtol=1e-14)


def macaulay_duration(face, coupon_rate, ytm, years, freq=2):
    times, flows = cash_flows(face, coupon_rate, years, freq)
    pv = [cf / (1 + ytm / freq) ** (t * freq) for t, cf in zip(times, flows)]
    return sum(t * p for t, p in zip(times, pv)) / sum(pv)


def modified_duration(face, coupon_rate, ytm, years, freq=2):
    return macaulay_duration(face, coupon_rate, ytm, years, freq) / (1 + ytm / freq)


def convexity(face, coupon_rate, ytm, years, freq=2):
    times, flows = cash_flows(face, coupon_rate, years, freq)
    pv = [cf / (1 + ytm / freq) ** (t * freq) for t, cf in zip(times, flows)]
    total = sum(pv)
    return sum(p * t * (t + 1 / freq) for t, p in zip(times, pv)) / (total * (1 + ytm / freq) ** 2)


def price_change_estimate(face, coupon_rate, ytm, years, dy, freq=2):
    """Duration-convexity approximation of the percentage price change for a yield shift dy."""
    md = modified_duration(face, coupon_rate, ytm, years, freq)
    cv = convexity(face, coupon_rate, ytm, years, freq)
    return -md * dy + 0.5 * cv * dy**2

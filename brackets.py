"""Exact interval checks along a rounded two-block sequence, not proofs of optimality."""

from math import isqrt
from fractions import Fraction as Q

R = 10**54
lo = isqrt(6 * R * R)
a, b = Q(lo, R), Q(lo + 1, R)
assert a * a < 6 < b * b


def trial(N):
    m = int((54 - 19 * b) * N / 100)
    assert m == int((54 - 19 * a) * N / 100)
    n = N - m

    def u(t):
        return (m * t * t + 6 + 4 * t) / (m + 2)

    def check(t):
        w = u(t)
        return n * (w - t * t) - 2 * w * (3 * w + 2 * t - 1)

    r, s = Q(1), Q(3)
    assert check(r) > 0 > check(s)
    for _ in range(132):
        t = (r + s) / 2
        if check(t) > 0:
            r = t
        else:
            s = t
    assert check(r) > 0 >= check(s) and s < 3
    A, B = u(r), u(s)
    small, large = n * r - (m + 2) * B, n * s - (m + 2) * A
    L0 = n * (n + 2 - m * s) - m * large
    L1 = n * (n + 2 - m * r) - m * small
    assert 0 < small <= large and 0 < L0 <= L1
    # Direct unexpanded Q, not the residual formula used for the derivative.
    low = N * (1 - large**2 / (A * L0))
    high = N * (1 - small**2 / (B * L1))
    bottom = N * (low - (24 + 32 * b / 3))
    h = N * (high - (24 + 32 * a / 3))
    assert bottom <= h and (h - bottom) < Q(1, 10**12)
    out = bottom * 10**5 // 1
    assert h * 10**5 <= out + 1
    print(N, m, "correction in", out, out + 1, "units of 1e-5")


for N in [10**4, 10**6, 10**8, 10**10]:
    trial(N)

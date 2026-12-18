"""Cross-check (12) by scalar optimization at rational nodes and interpolation.
No imported polynomial or computer algebra system.
"""

from fractions import Fraction as Q
from hashlib import sha256


def maximum(p, x, h, k):
    # Set c=t*u. Evaluate the unexpanded bound (12) at six points.
    def f(u, d):
        return (
            h * h * x
            - 2 * h * x * u
            - 3 * x * u * u
            - 6 * (d - x * u) ** 2 / (p - x)
            - x * (h * h * x - 2 * h * d - 3 * u) ** 2 / (3 * (k - 1))
            - (1 - d) ** 2 / (1 - p)
        )

    const = f(0, 0)
    a = (f(1, 0) - f(-1, 0)) / 2
    b = (f(0, 1) - f(0, -1)) / 2
    aa = const + a - f(1, 0)
    r = const + b - f(0, 1)
    cross = (f(1, 0) + f(0, 1) - f(1, 1) - const) / 2
    assert aa > 0 and r > cross * cross / aa
    d = (b - cross * a / aa) / (2 * (r - cross * cross / aa))
    u = (a - 2 * cross * d) / (2 * aa)
    assert f(u, d) == const + (a * u + b * d) / 2
    den = 3 * (
        (p - 1) * (4 * h * h * x * (p + x) + 24 * h * x)
        + 15 * k * p
        - 3 * k * x
        - 18 * k
        + 6 * x
    )
    assert den < 0
    return den * f(u, d) * p


def recover(values):
    # Values at 1,2,...,n; interpolate in descending powers.
    n = len(values)
    a = [[Q(i) ** j for j in reversed(range(n))] + [t] for i, t in enumerate(values, 1)]
    for i in range(n):
        a[i] = [t / a[i][i] for t in a[i]]
        for j in range(n):
            if j != i:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    return [row[-1] for row in a]


def endpoint(k, q, z, hi):
    def g(p):
        return maximum(p, p * z, k * q / p, k)

    a, b = g(Q(1, 3)), g(Q(2, 3))
    assert a + b == 2 * g(Q(1, 2))
    p = Q(1) if hi else k * (6 + 12 * q + 4 * q * q) / 51
    return a + (b - a) * (3 * p - 1)


values = []
for k, H in enumerate((117, 74, 49, 32, 20, 11, 4), 2):
    for hi in (True, False):
        count = 4 if k == 2 and not hi else 1
        degree = 4 if hi else 6
        for piece in range(count):
            table = []
            for u in range(1, degree + 2):
                q = Q(H * (piece + (piece + 1) * u), 100 * count * (1 + u))
                row = [
                    (1 + u) ** degree * (1 + v) ** 4 * endpoint(k, q, Q(v, 1 + v), hi)
                    for v in range(1, 6)
                ]
                table.append(recover(row))
            grid = list(zip(*(recover(col) for col in zip(*table))))
            assert all(min(row) > 0 for row in grid)
            values.extend(str(t) for row in grid for t in row)
print(len(values), sha256(",".join(values).encode()).hexdigest())

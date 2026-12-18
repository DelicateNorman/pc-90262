"""Rational tests of the diagonal-sector and saddle identities."""

from fractions import Fraction as Q
from random import Random
import sympy as s

rng = Random(90262)


def check(a, b):
    n = len(a)
    H = s.Matrix(n, n, lambda i, j: 3 * a[i] if i == j else b[i][j])
    A = H - 2 * s.diag(*a)
    W = s.Matrix(n, n, lambda i, j: a[i] if i == j else 2 * b[i][j] ** 2)
    assert H == H.T and H - H * H == 2 * W
    T = (H * H).applyfunc(lambda q: q * q)
    R = s.diag(*(sum(W.row(i)) for i in range(n)))
    assert R == s.diag(*(3 * x - 18 * x * x for x in a))
    one = s.ones(n, 1)
    B = H * one
    L = one.dot(B)
    E = R.trace()
    assert L == B.dot(B) + 2 * E
    assert all(x >= 0 for x in a)
    # Check W-2T as rational quadratic forms on every coordinate pair.
    U = W - 2 * T
    for i in range(n):
        assert U[i, i] == a[i] * (1 - 2 * a[i])
        for j in range(i):
            c = b[i][j]
            assert U[i, j] == 2 * c * c * (8 * c - 16 * c * c)
            if c:
                assert (1 - 2 * a[i]) * (1 - 2 * a[j]) >= (
                    (1 - 9 * a[i]) * (1 - 9 * a[j]) * (2 * (8 * c - 16 * c * c)) ** 2
                )
    # Test the residual as a polynomial identity in the component squares.
    assert (H * B + 2 * R * one) == B
    F = 4 * A.applyfunc(lambda z: z * z) - 4 * s.diag(*(x * x for x in a))
    assert A == H * H + F
    for _ in range(4):
        y = s.Matrix([rng.randrange(9) for i in range(n)])
        delta = L + 2 * B.dot(y) + (A * y).dot(y)
        D = H * (one + y)
        assert delta == 2 * E + 4 * one.dot(R * y) + D.dot(D) + y.dot(F * y)
    return A, B, L


def cubic(n):
    a = Q(n - 1, 9 * n)
    b = Q(1, 3 * n)
    return check([a] * n, [[b] * n for i in range(n)])


for n in [2, 3, 5, 11]:
    cubic(n)
print("hypercubic sector including the saturated positive pair passed")

for m, n, r in [(3, 50, Q(4, 3)), (10, 49, Q(6, 5)), (7, 53, Q(9, 7))]:
    low = 1 / (n + 8 + m * r * r)
    high = (m * r * r + 6 + 4 * r) / (m + 2) * low
    mix = -r * low
    a = [high] * m + [low] * n
    b = [
        [
            high if i < m and j < m else low if i >= m and j >= m else mix
            for i in range(m + n)
        ]
        for j in range(m + n)
    ]
    A, B, L = check(a, b)
    y = s.Matrix([-B[0] / high] + [0] * (m + n - 1))
    assert y[0] > 0 and min(B + A * y) == 0 and (B + A * y)[-1] > 0
    assert high * low > mix**2
    delta = L + 2 * B.dot(y) + (A * y).dot(y)
    assert delta == -2 * B[0] + 6 * n * (high - mix)
    print("ordered", m, n, "scaled gap", s.cancel((m + n) * delta / L))
    # Wrong sign or loss of a mixed edge must violate a fixed-point equation.
    for t in [0, -mix, 2 * mix]:
        z = [row[:] for row in b]
        z[0][m] = z[m][0] = t
        try:
            check(a, z)
        except AssertionError:
            continue
        raise AssertionError("undetected wrong mixed coupling")
print("nine altered systems rejected")

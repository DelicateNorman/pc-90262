"""Integer coefficient test of the auxiliary inequality. Requires SymPy."""

from sympy import Poly, Rational, cancel, symbols, expand
from poly import P, h, p, x, k

q, z, u, v = symbols("q z u v")
R = cancel(p * P.subs(x, p * z).subs(h, k * q / p))
assert Poly(R, p).degree() == 1
upper = [117, 74, 49, 32, 20, 11, 4]  # ceiling in hundredths


def positive(F, a, b, c, d):
    # Substitute q=(a+bu)/(1+u), z=(c+dv)/(1+v).
    poly = Poly(F, q, z)
    n, m = poly.degree(q), poly.degree(z)
    X = [Poly((a + b * u) ** i * (1 + u) ** (n - i), u) for i in range(n + 1)]
    Y = [Poly((c + d * v) ** i * (1 + v) ** (m - i), v) for i in range(m + 1)]
    val = [[0] * (m + 1) for _ in range(n + 1)]
    for (i, j), w in poly.terms():
        for idx, A in enumerate(X[i].all_coeffs()):
            for r, B in enumerate(Y[j].all_coeffs()):
                val[idx][r] += w * A * B
    assert min(map(min, val)) > 0
    return [str(t) for row in val for t in row]


if __name__ == "__main__":
    from hashlib import sha256

    values = []
    for rank, num in enumerate(upper, 2):
        M = Rational(num, 100)
        assert rank * (6 + 12 * M + 4 * M * M) > 51
        for side in [1, rank * (6 + 12 * q + 4 * q * q) / 51]:
            F = expand(R.subs(k, rank).subs(p, side))
            n = 4 if rank == 2 and side != 1 else 1
            start = len(values)
            for i in range(n):
                values.extend(positive(F, M * i / n, M * (i + 1) / n, 0, 1))
            print(
                rank,
                "high" if side == 1 else "low",
                n,
                "pieces",
                len(values) - start,
                "positive coefficients",
            )
    print(len(values), sha256(",".join(values).encode()).hexdigest())

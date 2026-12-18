"""Uniform finite-rank certificate. Run in this directory with assertions enabled."""

from pathlib import Path
import json
from functools import lru_cache
import sympy as S
from equations import keys, cross, other, C, X, weights, metric, word, system
from intervals import Ball, Q, ball, invertible, multiply, norm

cutoff = Q(1, 10**60)
radius = Q(1, 10**24)


def data():
    s = Q(1, 10)
    f = 6 / (144 - s * s)
    plus, minus = 2 * s + 12, 2 * s - 12
    gp = (1 - f * s * s + minus * f * s) / (plus * (plus - minus))
    gm = (-f * s - gp * plus) / minus
    a = 1 - f - gp - gm
    assert f * s + gp * plus + gm * minus == 0
    assert f * s * s + gp * plus**2 + gm * minus**2 == 1
    assert min(a, f, gp, gm) > 100 * cutoff
    eps = Ball(0, cutoff)
    # n_P=nearest(f*N/2); n_+,n_-=nearest(g_+*N),nearest(g_-*N)
    # E has two copies. A gets all remaining fields.
    unit = Ball(-cutoff, cutoff)
    return [unit * 8 + a, unit + f, unit + gp, unit + gm, 2 * eps, eps]


@lru_cache(None)
def terms(expr):
    return S.Poly(expr, *(X + weights)).terms()


def val(expr, box):
    if expr == 0:
        return Ball(0)
    ans = Ball(0)
    for powers, c in terms(expr):
        item = Ball(Q(int(c.p), int(c.q)))
        for j, n in enumerate(powers):
            for _ in range(n):
                item *= box[j]
        ans += item
    return ans


def decode(v):
    assert type(v) is list and len(v) == len(keys) and all(type(i) is int for i in v)
    return [Q(i, 10**70) for i in v]


def read_center():
    return decode(json.loads(Path("center.json").read_text()))


def validate_root(center):
    # Banach fixed point for the projected equations with interval parameters.
    F, G = system()
    params = data()
    point = [Ball(x) for x in center] + params
    box = [Ball(x - radius, x + radius) for x in center] + params
    jac = [[val(g.diff(v), box) for v in X] for g in G]
    Y = invertible(jac)
    defect = multiply(Y, [[val(g, point)] for g in G])
    assert norm(defect) < radius / 4
    print("25 equations: derivative error <=1/2, displacement < radius/4", flush=True)
    # Restore the missing equations using injectivity on the cross block.
    E = S.zeros(9)
    v = S.symbols("y:9")
    for (i, j), z in zip(cross, v, strict=True):
        E[i, j] = E[j, i] = z
    cm = C * metric * E - E * metric * C
    invertible([[val(cm[i, j].diff(z), box) for z in v] for i, j in cross])
    print("9 omitted equations restored", flush=True)
    return (
        [[val(t, box) for t in row] for row in C.tolist()],
        [[val(t, box) for t in row] for row in F.tolist()],
        params,
    )


def trial(C, F, params):
    a, f, gp, gm, e, t = params
    ell = [a, f, gp, gm, e, e, 0, 0, 0]
    M = [a, f, gp, gm, e, e, f, 2 * e, f]

    def apply(A, v):
        return [sum(b * x for b, x in zip(row, v, strict=True)) for row in A]

    def quad(A, v):
        return sum(x * y for x, y in zip(apply(A, v), v, strict=True))

    # Use only E's first coordinate and the scalar minus block, chosen
    # at the actual root by exact cancellation of the pivot coordinates.
    B = apply(C, ell)
    det = C[0][4] * C[2][3] - C[0][3] * C[2][4]
    rho = (C[0][3] * B[2] - C[2][3] * B[0]) / det
    r = (C[2][4] * B[0] - C[0][4] * B[2]) / det
    assert rho.lo > 0 and r.lo > 0
    v = [0, 0, 0, r, rho, 0, 0, 0, 0]
    z = [ball(q) + w for q, w in zip(v, ell, strict=True)]
    trace = sum(C[i][i] * M[i] for i in range(9))
    denom = quad(C, ell) + 2 * t * trace
    assert denom.lo > Q(95, 100)

    # Cz=t*u. The pivot coordinates vanish, the others solve
    # (I-CM)_{other,other} u_other=4(Fz)_other.
    Y = invertible([[int(i == j) - C[i][j] * M[j] for j in other] for i in other])
    bound = 8 * norm(Y) * max(r.upper() for r in apply(F, z))
    correction = Ball(0, cutoff * bound * bound * sum(ball(x).upper() for x in M))
    cross_term = sum(
        C[i][j] * Q(int(c.p), int(c.q)) * v[k]
        for i in range(9)
        for j in range(9)
        for k, c in word((i, j))
    )
    result = (correction + 4 * quad(F, z) + 2 * trace + 4 * cross_term) / denom
    assert result.lo > Q(4256, 100) and result.hi < Q(4258, 100)
    print("trial bound: 42.56 < Delta / (L/N) < 42.58")


if __name__ == "__main__":
    trial(*validate_root(read_center()))

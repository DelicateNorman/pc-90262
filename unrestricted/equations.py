"""Construct the finite-rank polynomial system over Q, by expanding matrix words."""

from functools import lru_cache
from itertools import product
import sympy as S

chars = (0, 0, 0, 0, 0, 0, 1, 1, 2)
pivots = {0, 2, 6, 8}
other = tuple(i for i in range(9) if i not in pivots)
keys = tuple((i, j) for i in range(9) for j in range(i, 9) if chars[i] == chars[j])
normal = tuple((i, j) for i, j in keys if (i in pivots) == (j in pivots))
cross = tuple((i, j) for i in pivots for j in other if chars[i] == chars[j])
assert (len(keys), len(normal), len(cross)) == (25, 16, 9)
X = S.symbols("c:25")
weights = S.symbols("a f gp gm e eps")
a, f, gp, gm, e, eps = weights
metric = S.diag(a, f, gp, gm, e, e, f, 2 * e, f)
basis = [S.zeros(7) for j in range(9)]
for i, j in enumerate([0, 1, 3, 4, 5, 6]):
    basis[i][j, j] = 1
basis[1][2, 2] = 1
basis[6][1, 2] = basis[6][2, 1] = 1
basis[7][5, 6] = basis[7][6, 5] = 1
basis[8][1, 1], basis[8][2, 2] = 1, -1
C = S.zeros(9)
for (i, j), v in zip(keys, X):
    C[i, j] = C[j, i] = v


@lru_cache(None)
def word(indices):
    m = S.eye(7)
    for i in indices:
        m = m * basis[i]
    row = [S.trace(m * b) / S.trace(b * b) for b in basis]
    return tuple((j, r) for j, r in enumerate(row) if r)


@lru_cache(None)
def system():
    T = S.zeros(9)
    nz = [(i, j) for i in range(9) for j in range(9) if C[i, j] != 0]
    for (i, j), (k, last) in product(nz, repeat=2):
        u = C[i, j] * C[k, last]
        for v, t in word((last, j, k)):
            T[i, v] += t * u
        for v, t in word((j, k)):
            for w, r in word((last, i)):
                T[v, w] += t * r * u
    F = ((T + T.T) / 2).applyfunc(S.expand)
    assert all(not F[i, j] for i in range(9) for j in range(9) if chars[i] != chars[j])
    R = C - C * metric * C - 4 * eps * F
    comm = C * metric * F - F * metric * C
    equations = [R[i, j] for i, j in normal] + [comm[i, j] for i, j in cross]
    return F, equations

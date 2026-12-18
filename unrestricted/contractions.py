"""Independent small-rank, integer check of the full coefficient map by polarization."""

from itertools import combinations_with_replacement
import numpy as np
import sympy as S
from equations import X, keys, system


def check(n_a, n_p, n_c, n_m, n_e):
    n = n_a + 2 * n_p + n_c + n_m + 2 * n_e
    D = np.zeros((9, n, n), dtype=np.int64)
    for i in range(n_a):
        D[0, i, i] = 1
    for j in range(n_p):
        i = n_a + 2 * j
        D[1, i, i] = D[1, i + 1, i + 1] = 1
        D[8, i, i] = 1
        D[8, i + 1, i + 1] = -1
        D[6, i, i + 1] = D[6, i + 1, i] = 1
    start = n_a + 2 * n_p
    for j in range(n_c + n_m):
        D[2 + int(j >= n_c), start + j, start + j] = 1
    for j in range(n_e):
        i = start + n_c + n_m + 2 * j
        D[4, i, i] = D[5, i + 1, i + 1] = 1
        D[7, i, i + 1] = D[7, i + 1, i] = 1
    trace = np.trace(D, axis1=1, axis2=2)
    gram = D.reshape(9, -1) @ D.reshape(9, -1).T
    assert np.array_equal(
        gram, np.diag([n_a, 2 * n_p, n_c, n_m, n_e, n_e, 2 * n_p, 2 * n_e, 2 * n_p])
    )
    assert np.array_equal(trace, [n_a, 2 * n_p, n_c, n_m, n_e, n_e, 0, 0, 0])
    F = system()[0]
    assert all(S.Poly(expr, *X).domain == S.ZZ for expr in 4 * F)
    calc = S.lambdify([X], 4 * F, modules="numpy")
    rng = np.random.default_rng(90262)
    tests = 0
    wrong = 0

    # All pure and mixed monomials in the 25 coefficients.
    # N<=16, coefficients <=1 for these tests, intermediate integers are small.
    for i, j in combinations_with_replacement(range(25), 2):
        a = np.zeros(25, dtype=np.int64)
        a[i] = a[j] = 1
        C = np.zeros((9, 9), dtype=np.int64)
        for (s, t), value in zip(keys, a, strict=True):
            C[s, t] = C[t, s] = value

        def tensor(c):
            T = (D.reshape(9, -1).T @ c @ D.reshape(9, -1)).reshape((n,) * 4)
            return T + T.transpose(0, 2, 1, 3) + T.transpose(0, 2, 3, 1)

        U = tensor(C)  # n G
        A = U.reshape(n * n, n * n)
        T = (A @ A).reshape((n,) * 4)
        pair = T + T.transpose(0, 2, 1, 3) + T.transpose(0, 2, 3, 1)
        Y = np.asarray(calc(a))
        assert np.issubdtype(Y.dtype, np.integer)
        Y = Y.astype(np.int64)
        w = C @ gram @ C
        assert np.array_equal(pair, tensor(w + Y))
        wrong += not np.array_equal(pair, tensor(w))
        tests += 1
    assert wrong > 0
    print(n, "fields:", tests, "polarization checks;", wrong, "detect dropped terms")

    # Compare n*Delta from nG itself with the quadratic-form expression.
    for _ in range(16):
        C = np.zeros((9, 9), dtype=np.int64)
        for i, j in keys:
            C[i, j] = C[j, i] = rng.integers(-2, 3)
        v = rng.integers(-2, 3, size=n)
        B = np.einsum("ijkk->ij", tensor(C))
        quartic = np.einsum("ijkl,i,j,k,l", tensor(C), v, v, v, v)
        y = trace + (v @ D) @ v
        assert quartic % 3 == 0 and np.trace(
            B
        ) + 2 * v @ B @ v + quartic // 3 == y @ C @ y + 2 * np.trace(
            C @ gram
        ) + 4 * sum(C[i, j] * (v @ D[i] @ D[j] @ v) for i in range(9) for j in range(9))
    print(n, "fields: 16 direct thermal checks")


if __name__ == "__main__":
    check(1, 2, 1, 1, 2)
    check(2, 2, 3, 1, 3)

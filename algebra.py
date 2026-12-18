"""Exact proof checks for the moment elimination, pair factors and upper branch."""

import sympy as s
from poly import P, h, p, k, x

b, c, d, t, w, r = s.symbols("b c d t w r")
for sign, poly in (
    (1, (1 - 6 * w) * (1 - 12 * w + 112 * w**2 - 192 * w**3)),
    (-1, (1 + 2 * w) * (1 - 20 * w + 144 * w**2 + 576 * w**3)),
):
    z = w * (1 - 4 * sign * w)
    assert (
        s.expand(1 - 2 * z - 2 * (8 * w - 16 * sign * w**2) * (1 - 9 * z) - poly) == 0
    )
print("pair factorizations passed")
F = (
    b * b
    - 2 * b * c
    - 3 * c * c
    - 6 * (d - t * c) ** 2 / (p - t * t)
    - (b * b * t - 2 * b * d - 3 * c) ** 2 / (3 * (k - 1))
    - (1 - d) ** 2 / (1 - p)
)
J = -s.hessian(F, (c, d)) / 2
v = s.Matrix([s.diff(F, j).subs({c: 0, d: 0}) / 2 for j in (c, d)])
Q = 3 * (
    (p - 1) * (4 * b * b * (p + t * t) + 24 * b * t)
    + 15 * k * p
    - 3 * k * t * t
    - 18 * k
    + 6 * t * t
)
D = J.det()
f0 = F.subs({c: 0, d: 0})
adj = v.dot(J.adjugate() * v)
assert s.cancel((Q * (D * f0 + adj) - P.subs(x, t * t) * D).subs(b, h * t)) == 0
print("full quadratic eliminant passed")
val = 24 + 32 * s.sqrt(6) / 3
assert (
    s.expand(
        (6 + 12 * b + 4 * b * b) * (1 + 2 * b / 3 + 2 * b * b / 3) / b**2
        - val
        - 2 * (2 * b * b - 3) ** 2 / (3 * b**2)
        - 8 * (2 * b - s.sqrt(6)) ** 2 / (3 * b)
    )
    == 0
)
m, u = s.symbols("m u")
m = 2 * (3 + 2 * r - u) / (u - r * r)
n = 2 * u * (3 * u + 2 * r - 1) / (u - r * r)
b = 1 / (n + 8 + m * r * r)
a, g = u * b, -r * b
B, C = (m + 2) * a + n * g, (n + 2) * b + m * g
L = m * B + n * C
for v in (
    a - (m + 8) * a * a - n * g * g,
    b - (n + 8) * b * b - m * g * g,
    1 - (m + 2) * a - (n + 2) * b - 4 * g,
    C - g * B / a - 6 * (a - g),
    L - B * B / a + 2 * B - 6 * n * (a - g),
):
    assert s.cancel(v) == 0
f = s.cancel(s.limit(s.cancel((m + n) * (-2 * B + 6 * n * (a - g)) / L), u, r * r))
assert s.simplify(f.subs(r, 1 + s.sqrt(6) / 3) - val) == 0
print("one-mode squares, block identities, upper sequence limit passed")

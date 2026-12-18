"""Verify the shift on the branch at fixed block fraction in two ways."""

import sympy as S

r, u, t, X = S.symbols("r u t X")
r0 = 1 + S.sqrt(6) / 3
x0 = S.Rational(27, 50) - 19 * S.sqrt(6) / 100
gamma = 24 + 32 * S.sqrt(6) / 3
constant = -496 - 608 * S.sqrt(6) / 3
m = 2 * (3 + 2 * r - u) / (u - r * r)
n = 2 * u * (3 * u + 2 * r - 1) / (u - r * r)
b = 1 / (n + 8 + m * r * r)
a, g = u * b, -r * b
B, C = (m + 2) * a + n * g, (n + 2) * b + m * g
phi = (
    -2
    * (2 * r * u + 2 * r + 3 * u * u - 2 * u + 3)
    * (3 * r * r + 6 * r * u - 2 * r + 3 * u * u - u - 1)
    / ((2 * r + u + 1) * (2 * r * r - 3 * u * u + 4 * u - 3))
)
assert S.cancel((m + n) * (-2 * B + 6 * n * (a - g)) / (m * B + n * C) - phi) == 0
dx = S.cancel((m + n) * (u - r * r))
first = S.factor((S.diff(phi, u) * dx).subs(u, r * r))
assert S.simplify(first.subs(r, r0) - constant) == 0
assert S.simplify(S.diff(phi.subs(u, r * r), r).subs(r, r0)) == 0

# Work directly with the normalized block equations, t=1/(m+n).
s = r * r + 2 * t * (3 - r) * (1 + r) / (X + 2 * t)
D = (1 - X) * (3 - r) / (X + 2 * t) - s * (3 * s + 2 * r - 1) / (1 + r)
b = 1 / (1 - X + 8 * t + X * r * r)
a = s * b
g = -r * b
B, C = (X + 2 * t) * a + (1 - X) * g, (1 - X + 2 * t) * b + X * g
f = (-2 * B + 6 * (1 - X) * (a - g)) / (X * B + (1 - X) * C)


def at(expr):
    return S.simplify(expr.subs(t, 0).subs(X, x0).subs(r, r0))


assert at(D) == 0 and at(f) == gamma
dr = at(D.diff(r))
assert dr < 0
for var, value in ((t, constant), (X, 0)):
    slope = -at(D.diff(var)) / dr
    assert S.simplify(at(f.diff(var)) + slope * at(f.diff(r)) - value) == 0
print("rational change of variables and implicit derivatives passed")
print("first correction:", constant)

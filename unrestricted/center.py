"""Optional numerical starting point. The certificate treats the output as untrusted."""

import json
import mpmath as mp
from equations import keys

mp.mp.dps = 100
s = mp.mpf(1) / 10
f = 6 / (144 - s * s)
c, b = 2 * s + 12, 2 * s - 12
g, j = mp.lu_solve(
    mp.matrix([[c, b], [c * c, b * b]]), mp.matrix([-f * s, 1 - f * s * s])
)
a = 1 / mp.sqrt(1 - f - g - j)
lam = 6 / f - 3 * s * s


def system(x, y, last, m, d):
    return (
        x * (x * x + last * last + 2 * a * x - 3 * a * a) + d * y,
        y * (y * y + m * m + 2 * a * y - 3 * a * a) + d * x,
        last * (last * last + x * x - 4 * s * last - lam) + d * (m + 2 * s),
        m * (m * m + y * y - 4 * s * m - lam) + d * (last + 2 * s),
        x * y + last * m + d + 2 * s * (last + m) - 5 * s * s,
    )


x, y, last, m, d = mp.findroot(system, (-0.012, -3, 0.00002, 0.00002, 0.012))
C = mp.matrix(9)
for v in (
    [a, 0, 0, 0, x, y, 0, 0, 0],
    [0, s, c, b, last, m, 0, 0, 0],
    [0] * 6 + [1 / mp.sqrt(f), mp.sqrt(d), 0],
    [0] * 8 + [1 / mp.sqrt(f)],
):
    v = mp.matrix(v)
    C += v * v.T

print(json.dumps([int(mp.nint(C[i, j] * 10**70)) for i, j in keys], indent=2))

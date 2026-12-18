"""Reject perturbed boxes by direct exclusion of zero in a residual."""

from uniform import Ball, Q, read_center, decode, keys, system, val, radius, data
from math import isqrt


def excludes(v):
    box = [Ball(x - radius, x + radius) for x in v] + data()
    for eq in system()[1]:
        z = val(eq, box)
        if z.lo > 0 or z.hi < 0:
            return True
    return False


def run():
    v = read_center()
    assert not excludes(v)
    for i in range(25):
        for sign in [-1, 1]:
            u = v.copy()
            u[i] += Q(sign, 1000)
            assert excludes(u)
    print("50 perturbed coefficient boxes excluded")
    # Earlier normalization error: use sqrt(d/f) instead of sqrt(d) on E.
    inv_f = Q(14399, 600)
    scale = 10**40
    u = v.copy()
    u[keys.index((6, 7))] *= Q(isqrt(14399 * scale**2 // 600), scale)
    u[keys.index((7, 7))] *= inv_f
    assert excludes(u)
    print("incorrect off-diagonal normalization rejected")
    for entry in [[0] * 24, [0] * 26, [0] * 24 + [False], ["0"] * 25, None, {}]:
        try:
            decode(entry)
        except AssertionError:
            continue
        raise AssertionError("incorrect center structure accepted")
    print("six malformed center tables rejected")


if __name__ == "__main__":
    run()

"""Exact intervals for the certificate. No floating-point decisions."""

from flint import fmpq as Q


class Ball:
    def __init__(self, a, b=None):
        self.lo = Q(a)
        self.hi = self.lo if b is None else Q(b)
        assert self.lo <= self.hi

    def __neg__(self):
        return Ball(-self.hi, -self.lo)

    def __add__(self, b):
        b = ball(b)
        return Ball(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return -self + b

    def __mul__(self, b):
        b = ball(b)
        vals = (self.lo * b.lo, self.lo * b.hi, self.hi * b.lo, self.hi * b.hi)
        return Ball(min(vals), max(vals))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo * self.hi > 0
        return Ball(1 / self.hi, 1 / self.lo)

    def __truediv__(self, b):
        return self * ball(b).inv()

    def upper(self):
        return max(abs(self.lo), abs(self.hi))


def ball(x):
    return x if isinstance(x, Ball) else Ball(x)


def norm(A):
    return max(sum(ball(x).upper() for x in row) for row in A)


def multiply(A, B):
    assert len(A[0]) == len(B)
    return [
        [
            sum(ball(x) * y for x, y in zip(row, col, strict=True))
            for col in zip(*B, strict=True)
        ]
        for row in A
    ]


def invertible(A):
    from flint import fmpq_mat

    n = len(A)
    mid = fmpq_mat([[(ball(t).lo + ball(t).hi) / 2 for t in row] for row in A])
    Y = mid.inv().tolist()
    R = multiply(Y, A)
    assert norm([[R[i][j] - int(i == j) for j in range(n)] for i in range(n)]) <= Q(
        1, 2
    )
    return Y

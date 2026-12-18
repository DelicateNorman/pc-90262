"""Algebraic test for the commuting lower bound."""

import sympy as s

h, p, x, k = s.symbols("h p x k")
P = (
    16 * h**4 * p**2 * x**2
    - 31 * h**4 * p * x**3
    - 16 * h**4 * p * x**2
    + 3 * h**4 * x**4
    + 34 * h**4 * x**3
    + 30 * h**3 * p * x**2
    - 18 * h**3 * x**3
    - 36 * h**3 * x**2
    - 15 * h**2 * p * x
    + 3 * h**2 * x**2
    + 18 * h**2 * x
    + 36 * h * x
    + k * (60 * h**2 * p * x - 6 * h**2 * x**2 - 72 * h**2 * x + 36 * h * x + 54)
)

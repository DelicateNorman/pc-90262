# Direct thermal bound

At each true root choose $q$ supported at indices $4,3$, representing the same two trial positions as in the analytic proof. Set $z=\ell_N+q$ and solve
$$
 (C z)_{\{0,2\}}=0
$$
for those two weights. The determinant avoids zero and both weights are positive by interval evaluation. Consequently $(Cz)_{I_0}=0$, since $z$ is in the first character. In particular this trial vector may depend on the coefficient root; neither locating the exact root nor minimizing the thermal polynomial is necessary.

Put $u=Cz/t$ at the physical $t>0$. By (1),
$$
 (I-CM)_{JJ} u_J=4(F(C)z)_J,\qquad
 N z^t C z=t u^t M u+4z^t F(C)z.
$$
We again check the inverse-midpoint criterion on the first matrix. If $Y$ is the inverse midpoint then the true inverse has norm at most $2\|Y\|_\infty$ by the geometric series bound. Thus the code encloses $t u^t M u$ between zero and
$$
 10^{-60}\big(8\|Y\|_\infty \|F(C)z\|_\infty\big)^2
 \sum_i |M_{ii}|,
$$
using upper interval bounds. Nonnegativity here concerns the actual replication weights.

With these estimates the [thermal contraction formulas](trial.md) give
$$
 L/N>0.95,\qquad 42.56<\Delta(v)/(L/N)<42.58 .
$$
The second interval concerns the trial, not the optimum. Its upper endpoint already disproves the proposed equality. The code uses exact rational endpoints throughout; the starting values from numerical root-finding have no authority beyond specifying the box to be checked.

## Audit

[Equations](equations.py) builds the polynomials by multiplication of seven-dimensional block matrices and tracing against the orthogonal basis. [Intervals](intervals.py) implements the rational interval operations. [Contractions](contractions.py) independently forms the original four-tensor at 11 and 16 fields and checks all 325 pairs of input coefficients at each size by polarization. These small-volume checks diagnose normalization and indexing mistakes. The uniform argument uses the interval calculation, not extrapolation from those checks.

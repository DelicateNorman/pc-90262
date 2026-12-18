# Rounding and free fields

Use $r,u$ as variables instead. In the two-block equations
$$
 m(u-r^2)=2(3+2r-u),\qquad n(u-r^2)=2u(3u+2r-1).
$$
Substituting these into $F=M\Delta/L$ yields the analytic continuation
$$
 \Phi(r,u)=
 \frac{-2(2ru+2r+3u^2-2u+3)(3r^2+6ru-2r+3u^2-u-1)}
 {(2r+u+1)(2r^2-3u^2+4u-3)}.
$$
Then $\Phi(r,r^2)=f(r)$, so variation along this curve contributes nothing to first order at $r_*$. For the derivative of $F$ at fixed $X_0=x_*$ we therefore get
$$
 C_*=\partial_u\Phi(r_*,r_*^2)\,[2(3+2r_*-r_*^2)+2r_*^2(3r_*^2+2r_*-1)]
 =-496-\frac{608\sqrt6}{3}.
$$

For some fixed $c,C>0$ throughout a neighborhood,
$$
 F(X_0,s)\ge\gamma+C_*s+c(X_0-x_*)^2-C s^2 .
$$
This follows from Taylor expansion and absorbing the mixed term into the two squares. With $M=N$ the nearest integer to $Nx_*$ attains $\gamma+C_*/N+O(N^{-2})$ by Taylor expansion on the branch. With $M/N\to1$ the actual scaled gap $(N/M)F$ is at least
$$
 \gamma+C_*/N+
 \frac{N-M}{M}\left(\gamma+C_*\frac{N+M}{MN}\right)-O(N^{-2}).
$$
Even one free coordinate would contradict the upper comparison for the chosen near-minimizers. Thus $M=N$ eventually, giving the claimed expansion and $m=Nx_*+O(1)$.

This also gives eventual attainment in $\mathcal D_N$. Otherwise take a subsequence with unattained infimum. In the stated neighborhood the no-free-coordinate two-block branch has only finitely many values for each size, by uniqueness for each integer $m$. If none attains the infimum, choose the error below both $N^{-3}$ and the positive gap to this finite list. The preceding argument requires such a choice to belong to the list eventually, a contradiction. No explicit onset size or exact integer rounding rule is claimed.

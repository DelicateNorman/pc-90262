# First finite-size correction

Let $\gamma_N=\inf_{\mathcal D_N}N(1-Q)$. We claim
$$
 \gamma_N=\gamma+\frac{C_*}{N}+O(N^{-2}),\qquad
 C_*=-496-\frac{608\sqrt6}{3}.
$$
To see what is relevant to the infimum, take tensors within $N^{-3}$ of it in scaled gap. The preceding rigidity applies. Use the notation of the two-block example on the active dimension $M=m+n$; the first block corresponds to the negative root and the second to the positive root. Then $M/N\to1$ by the full active mass in the limit. The ratio of the absolute negative root to the positive root is $r_*$. The first block fraction tends to
$$
 x_*=\frac{3-r_*}{(1+r_*)(3r_*^2-4r_*+3)}
$$
by the mean and variance-normalization identities on the two roots. Both fractions are positive. Since $\|H-\lambda x x^t\|\to0$ in Frobenius norm and the entries within each off-diagonal rectangle are constant, $Nb$ tends to the positive root squared and $Ng$ to the product of the roots. Thus $g<0$ eventually and $r=-g/b\to r_*$. The two-block parameterization follows from the fixed point equations without assuming the sign of $ab-g^2$: the second determines $b$, the third determines $u=a/b$, and then the first gives the remaining equation. In this neighborhood $u-r^2>0$ and the minimizing totals are as on page 11.

Write $X_0=m/M$ and $s=1/M$. After substituting
$$
 u=r^2+\frac{2s(3-r)(1+r)}{X_0+2s},
$$
the final scalar equation divided by $2(1+r)$ is
$$
 (1-X_0)(3-r)/(X_0+2s)-u(3u+2r-1)/(1+r)=0.
$$

The $r$ derivative is nonzero at $(r_*,x_*,0)$, so the local branch is unique and analytic in $(X_0,s)$. The scaled gap on the active fields, $F=M\Delta/L$, is analytic there as well, using the finite formula for $\Delta$ and $L/M$ bounded away from zero. At $s=0$ this is the rational function
$$
 f(r)=\frac{2(3r^2-1)(3r^2-4r+3)}{3(r-1)^2},
 \qquad X_0=\frac{3-r}{(1+r)(3r^2-4r+3)}.
$$
Its minimum at $r_*$ is nondegenerate by the squares on page 10, and $dX_0/dr\ne0$ there. We compute the derivative in $s$ and finish the optimization next.

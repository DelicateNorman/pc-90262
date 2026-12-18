# Verification of the upper sequence

Use blocks of sizes $m,n=N-m$ (here $m$ is a block size). The matrix $A$ is constant on each block pair, with values $a,b$ on the square blocks and $g<0$ on the cross block. Equivalently the quartic is three times the quadratic form with matrix $\left(\begin{smallmatrix}a&g\\g&b\end{smallmatrix}\right)$ in the squared block lengths. The fixed point equations reduce to
$$
 a=(m+8)a^2+ng^2,\quad b=(n+8)b^2+mg^2,\quad
 1=(m+2)a+(n+2)b+4g.
$$
For example for the $iijj$ equation within the first block the first pairing gives $(m+4)a^2+ng^2$ and the other two give $4a^2$. The $iiii$ equation has the corresponding factor three. On a mixed pair the terms give $(m+2)ag+(n+2)bg+4g^2$. Odd multiplicities vanish in each pairing.

Fix $r_*=1+\sqrt6/3$ and $y=(3-r_*)/[r_*^2(3r_*-1)]$. Take $m=\lfloor Ny/(1+y)\rfloor$. Set
$$
 b=\frac1{n+8+mr^2},\quad a=u b,\quad g=-r b,\qquad
 u=\frac{mr^2+6+4r}{m+2}.
$$
By substitution the remaining equation is $n(u-r^2)=2u(3u+2r-1)$. Its left minus right divided by $2(1+r)$ tends locally uniformly near $r_*$ to $(3-r)/y-r^2(3r-1)$, since $u-r^2=2(3-r)(1+r)/(m+2)$. This limit has a simple root there, so by continuity choose actual roots $r\to r_*$.

The thermal masses are $B_1=(m+2)a+ng=-\beta_N$ and $B_2=(n+2)b+mg$. Substitution gives
$$
 \beta_N\to\tfrac32(r_*-1)>0,\qquad
 B_2+g\beta_N/a=6(a-g)>0 .
$$
Since $u>r^2$ for large sizes, the quadratic form in the block totals of the $y_i$ is strictly convex. The minimizing totals are $(\beta_N/a,0)$ by these derivative signs. Thus
$$
 L=mB_1+nB_2,\qquad \Delta=L-\beta_N^2/a=2\beta_N+6n(a-g).
$$
With $nb\to1/(1+yr_*^2)$, we have
$$
 L/N\to\frac{9(r_*-1)^2}{2(3r_*^2-4r_*+3)},\qquad
 \Delta\to9r_*^2-3.
$$
The ratio of the last two limits in the order $\Delta/(L/N)$ is the claimed constant.

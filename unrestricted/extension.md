# The zero-weight block

On $E$, write $\alpha=3a^2$. From (2) and the table, stationarity with the same multipliers reduces to
$$
\begin{aligned}
 \alpha x &= x^3+l^2 x+d y+2a x^2,\\
 \alpha y &= y^3+m^2 y+d x+2a y^2,\\
 \lambda l &= l^3+x^2l+d m-4s l^2+2sd,\\
 \lambda m &= m^3+y^2m+d l-4s m^2+2sd,\\
 5s^2 &= xy+lm+d+2s(l+m).
\end{aligned} \tag{3}
$$
In the last equation we divided by $\sqrt d$; we will obtain $d>0$. The $Z_0$ image on $E$ is zero. In particular the $2sd$ terms in the $W$ equations are needed even though $E$ has zero limiting weight.

Here all traces come from the other blocks. At $s=0$ there is a solution
$$
 x=l=m=d=0,\qquad y=-3a .
$$
Use the first four equations to solve locally for $x,y,l,m$ as functions of $s,d$. Their derivative in these unknowns (left minus right) is diagonal there with entries
$3a^2,-12a^2,D_0,D_0-9a^2$, all nonzero.

At $d=0$ the same formulas $x=l=m=0,\ y=-3a(s)$ hold for all small $s$. At $(s,d)=(0,0)$ the derivative $x_d$ is $-1/a$ while $l_d=m_d=0$. So the last right hand side in (3) vanishes at $d=0$ and has derivative $4$ in $d$ at the origin. A second implicit function argument yields
$$
 d=(5/4+o(1))s^2,\qquad x=(-1/a+o(1))d,\qquad l,m=o(d)
$$
as $s\downarrow0$ for fixed $f$. In particular $d>0$ and $x<0$. The full five-variable derivative stays invertible by continuity. Returning to the actual off-diagonal variable $\sqrt d$ and undoing the division preserves invertibility for each fixed such $s$.

To see that the two derivative checks suffice, use the positive-weight block coordinates to choose the normalized frame as before, then use $x,y,l,m,\sqrt d$ freely for its extension. Projection onto the positive-weight blocks stays injective on the plane nearby. The first four residuals are independent of the extension, and the remaining five assert equality on $E$ with the coefficients computed by projecting the positive-weight images onto their frame. These are coordinates for all nine residuals modulo the plane, with triangular derivative. The lifting lemma therefore applies.

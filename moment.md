# A moment obstruction at two or more modes

Assume $k\ge2$. With $u$ distributed by $\nu$, let $\mathbb E$ refer to this probability law. For a vector $z$ in the support of $\xi$ with $\mu^t z<0$ write
$$
 z=-b e,\quad b>0,\quad |e|=1,\quad t=e^t\mu>0,\quad h=b/t.
$$
Such a point can be chosen with $h\le m/p$, since
$\int (-\mu^t z)\,d\xi=p$ by (10) and $\int |z|^2\,d\xi=m$. Otherwise integration on the negative dot-product set would give a strict contradiction.

Put $X=\mathbb E[(e^t u)uu^t]$, $c=e^tXe$ and $d=e^t X\mu$. Applying (9) at $-b e$, and then averaging (9) at $u$ with $\mathbb E[uu^t]=I_k$, gives
$$
 Ke=b^2e-2bXe,\qquad 3\operatorname{tr}X=b^2t-2bd.
$$
In the second identity use symmetry of $K$ and $K\mu=3\mathbb E[u|u|^2]$. Also multiplying (9) by $e^t u$ and taking the component along $e$ gives
$$
 b^2-2bc=e^tKe=\mathbb E[(e^t u)^2 |u|^2]+2\operatorname{tr}X^2.
$$

Project the random vector $(e^t u)u$ in $L^2$ onto the orthonormal coordinate functions of $u$ and also onto $1-\mu^t u$, orthogonal to all those functions and of squared norm $1-p$. The first projection costs $\operatorname{tr}X^2$ in squared norm. The additional projection costs at least $(1-d)^2/(1-p)$ by looking along $e$. Finally the decomposition $\mathbb R e\oplus e^\perp$ gives
$$
 \operatorname{tr}X^2\ge c^2+
 \frac{2(d-tc)^2}{p-t^2}+
 \frac{[(b^2t-2bd)/3-c]^2}{k-1}
$$
by Cauchy–Schwarz on the off-diagonal vector and the trace of the complementary block. A zero denominator in either bound means a zero numerator and the corresponding term is omitted. Thus
$$
 0\le b^2-2bc-3c^2-\frac{6(d-tc)^2}{p-t^2}
 -\frac{(b^2t-2bd-3c)^2}{3(k-1)}-\frac{(1-d)^2}{1-p}. \tag{12}
$$

# Eliminating the mixed moments

We show (12) forces
$$
 6k/p+12h+4ph^2/k>51 . \tag{13}
$$
This suffices by (11), $\operatorname{tr}M^2\ge m^2/k$ and $m\ge ph$. Only $2\le k\le8$ need consideration since $p\le1$.

Write $x=t^2$. In the interior $0<x<p<1$ the right side of (12) is a strictly concave quadratic in $c,d$. Its maximum is $P/Q_0$ where
$$
 Q_0=3\{(p-1)[4b^2(p+x)+24bt]+15kp-3kx-18k+6x\}<0,
$$
and, substituting $b=ht$, the numerator is
$$
\begin{aligned}
 P={}&h^4 x^2(16p^2-31px-16p+3x^2+34x)\\
    &+h^3x^2(30p-18x-36)+h^2x(-15p+3x+18)+36hx\\
    &+k\{h^2x(60p-6x-72)+36hx+54\}.
\end{aligned}
$$
For reproduction, if the quadratic is $F_0+2v^t w-w^t Jw$, $w=(c,d)^t$, use $F_0+v^t J^{-1}v$. The denominator stays strictly negative even at $p=1$ since $k\ge2$. Hence $P\le0$, also at the endpoints. To justify this last step, hold $c,d,h$ fixed and take interior $p,x$ approaching boundary values with changes of order $\epsilon$ and any vanishing denominator of order $\epsilon$. The corresponding numerator squares vanish to second order, so the interior maximum bounds the boundary expression by continuity.

## A short integer sign certificate

Suppose (13) fails. Set $q=ph/k$, $z=x/p$ and $p_0=k(6+12q+4q^2)/51$. Then $p_0\le p\le1$, $0\le z\le1$, and respectively for $k=2,\ldots,8$,
$$
 0\le q\le H_k,\qquad 100H_k=117,74,49,32,20,11,4.
$$
Indeed $p_0>1$ at the indicated upper endpoints. The polynomial $pP(kq/p,p,pz,k)$, where arguments stand for $h,p,x,k$, is affine in $p$. Evaluate at $p_0$ and at 1.

For each result $F(q,z)$ of bidegree $(i,j)$ take the interval $[a,b]=[0,H_k]$, except at $k=2,p=p_0$ use its four equal pieces. Every coefficient of
$$
 (1+s)^i(1+r)^j F\left(\frac{a+bs}{1+s},\frac{r}{1+r}\right)
$$
is strictly positive, including all four corners. See [certify.py](certify.py) for the binomial expansion and [the output](check_output.txt). This gives positivity on each whole closed rectangle, including endpoints by the leading coefficients. Thus $pP>0$, a contradiction.

# A comparison on the diagonal sector

The $iiii$ and $iijj$ equations give
$$
 (H^2)_{ii}=a_i,\quad
 d_i:=\sum_{j\ne i} b_{ij}^2=a_i(1-9a_i),\quad
 (H^2)_{ij}=b_{ij}-4b_{ij}^2\quad(i\ne j).
$$
Thus $0\le a_i\le1/9$, $d_i\le1/36$, $|b_{ij}|\le1/6$. Also $|b_{ij}|\le3\sqrt{a_i a_j}$ by the row Gram formula. Put
$$
 W=(H-H^2)/2,\qquad T_{ij}=((H^2)_{ij})^2.
$$
Here $W_{ii}=a_i$, $W_{ij}=2b_{ij}^2$ for $i\ne j$; $T$ is positive semidefinite as a Gram matrix of tensor squares.

**Lemma.** $W\succeq 2T$. In particular the eigenvalues of $H$ lie in $[0,1]$.

Write $r_i=(1-9a_i)/(1-2a_i)$ and set $z_i=x_i/\sqrt{r_i}$ at sites with $d_i>0$. For a vector $x$ the contribution of those sites to $x^t(W-2T)x$ is
$$
 \sum_{i<j:\ b_{ij}\ne0} b_{ij}^2
 \big(z_i^2+z_j^2+2q_{ij} z_i z_j\big),
 \qquad q_{ij}=2(8b_{ij}-16b_{ij}^2)\sqrt{r_i r_j}. \tag{3}
$$
The other sites contribute $a_i(1-2a_i)x_i^2$ each.

For $b=b_{ij}$ put $s=|b|$ and $u=s(1-4b)\le\sqrt{a_i a_j}$. The function $r(a)=(1-9a)/(1-2a)$ decreases, and $\log r(e^t)$ is concave where finite: its derivative $-7e^t/[(1-9e^t)(1-2e^t)]$ decreases. Thus $\sqrt{r_i r_j}\le r(u)$. The numerator of $1-2|8b-16b^2|r(u)$ over denominator $1-2u$ is
$$
 \begin{cases}
 (1-6s)(1-12s+112s^2-192s^3),& b\ge0,\\
 (1+2s)(1-20s+144s^2+576s^3),& b<0 .
 \end{cases}
$$
The cubics are strictly positive since $112-192s\ge80$ and the resulting quadratic lower bounds have negative discriminant. Thus $|q_{ij}|\le1$ with a uniform gap except near $b=1/6$. This proves the lemma.

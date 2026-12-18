# A positive residual

Write $G$ also for the self-adjoint operator on symmetric matrices by contracting its last two slots. All matrix and tensor norms without subscripts are Frobenius norms. Let
$$
 E=\|G\|^2,\qquad R_{ij}=G_{iabc}G_{jabc},\qquad G I=B .
$$
The equation implies $GB=B-2R$, $\operatorname{tr}R=E$, and
$0<L=\|B\|^2+2E\le N$ by $L^2\le N\|B\|^2$. Also $E\ge1/9$: the tensor is the sum of three rearrangements of $G^2$, each of norm at most $E$ (cf. [Hogervorst and Toldo, (3.3)](https://arxiv.org/abs/2010.16222)).

For any vector $w$, put $Y=ww^t$, $V=GY$ and $D=B+V$. Then $\langle Y,V\rangle=3\|V\|^2$ by the fixed point equation. Thus the quartic is nonnegative. If it vanishes, $V=0$ and contracting the equation against $Y$ shows that $\sum_{ab}(F^{ab}w)(F^{ab}w)^t=0$ with $F^{ab}_{ij}=G_{ijab}$. Hence all entries with a slot along $w$ vanish. Removing this common kernel, the quartic is coercive and the minimum exists.

Take $w=\sqrt{12}\,x$ for a minimizer, with no component on free coordinates. The identity from our proposal, obtained by expanding $\|D\|^2$ and using $GB=B-2R$, reads
$$
 \Delta=L(1-Q)= L+2\langle B,Y\rangle+\|V\|^2
       =2E+4\langle R,Y\rangle+\|D\|^2. \tag{1}
$$
It also holds at $w=0$.

## Reduction under reflections

Let $a_i=G_{iiii}/3$, $b_{ij}=G_{iijj}$ for $i\ne j$. Let $H$ have diagonal $3a_i$ and off-diagonal $b_{ij}$, and set $A=H-2\operatorname{diag}(a)$. With $y_i=w_i^2$, the minimized expression for $\Delta$ is
$$
 L+2(H{\bf1})^t y+y^t A y,\qquad y\ge0 .
$$
Here $B,D,R$ have diagonals $H{\bf1}$, $H({\bf1}+y)$ and $a_i+2\sum_{j\ne i} b_{ij}^2$ respectively; $B,R$ are diagonal. If $y_i>0$, then $(H{\bf1}+Ay)_i=0$, so $D_{ii}=2a_i y_i$. Since $D_{ij}=2b_{ij}w_i w_j$ off the diagonal,
$$
 \|D\|^2\ge4\sum_{ij} y_i y_j A_{ij}^2. \tag{2}
$$

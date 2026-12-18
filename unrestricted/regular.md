# Nonsingularity on the positive-weight blocks

First suppress the $E$ components. In the trivial character sector use the weighted scalar product on four coordinates $A,P,+,-$. There is a smooth normalized frame for nearby two-planes: choose the column $W$ vanishing on $A$, and $U$ perpendicular to it with positive $A$ component. The two other character spaces are now one-dimensional and filled. Thus the only four variables are the two tangent components of $U$ and the two of $W$ in the three coordinates $P,+,-$ perpendicular to
$w=(s,t_+,t_-)$. Use weights $f,g_+,g_-$ on these three coordinates.

The $U$ residual vanishes for all $w$ when $U$ is supported on $A$, so the derivative is triangular. For either column compute the derivative of its image minus its displayed eigenvalue times the column and project onto the complement. This accounts for motion of the plane. We can test invertibility by pairing with tangent vectors.

For $U$ the derivative in direction $v\perp w$ before projection is
$$
 \left[\operatorname{diag}(w_i^2+D_0\,1_{i=P})-3a^2 I\right]v
      +2 w^2\langle w^2,v\rangle,
$$
where powers of a vector are componentwise. In fact the two nontrivial characters contribute $2v_P/f$ in the first sum of (2) and $4v_P/f$ in its trace term, both in the $P$ coordinate. At $s=0$ the diagonal is $D_0-3a^2>0$ throughout. Positivity persists for small $s$.

For the $W$ residual with $U$ fixed, its image before subtraction is
$$
 w^3+2\langle w,w^2\rangle w^2+D_0 w_P\,{\bf e}_P .
$$
At the solution its linearization after subtraction of $\lambda w$ is
$$
 \operatorname{diag}(3w_i^2-8s w_i + D_0\,1_{i=P}-\lambda)
     +6w^2\langle w^2,\cdot\rangle .
$$

The $P$ diagonal entry is $-2s^2$. Each other entry tends to $2D_0$ and hence exceeds $D_0$ for sufficiently small $s$. But from $v\perp w$,
$$
 f^2s^2 v_P^2\le(1-fs^2)(g_+v_+^2+g_-v_-^2).
$$
Consequently the restricted quadratic form is positive definite for $s>0$: $D_0 f^2=6f>2f$, and $v_P=0$ leaves only positive terms for nonzero $v$. This also explains why we do not lift at $s=0$ itself.

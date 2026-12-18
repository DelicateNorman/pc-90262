# Lifting a limiting plane

Keep coefficients invariant under two conjugations: interchange the axes of $P$ by $X$, and conjugate both $P,E$ by $Z$. Their actions on symmetric matrices commute. The character spaces are:

* $A,I_P,+,-$ and the two diagonal entries of $E$ (dimension six);
* $X_P,X_E$ (dimension two);
* $Z_P$ (dimension one).

The trace metric respects this splitting. So does $F$ on invariant inputs, by conjugation of all matrix words. We seek an invariant plane with respective dimensions $2,1,1$ and orthonormal columns $H_i$ for the limiting metric $M$, identifying each column with its matrix. Let $D$ denote the matrix of these four columns and $C_0=DD^t$. Define
$$
 \Psi(H)=\sum_j H_j H H_j+
 2\sum_{j,l}\tau(H H_j H_l)\operatorname{sym}(H_j H_l).
 \tag{2}
$$
Call the plane stationary if $\Psi(H_i)$ belongs to it for every $i$. We require nonsingularity: the derivative of the components of these images modulo the plane is invertible on the invariant plane variables (eight plus one). The condition is basis independent since (2) is unchanged by orthogonal mixing of the columns and the residual vanishes at a stationary plane.

**Lifting lemma.** At a nonsingular stationary plane, (1) has real solutions $C=C_0+O(\varepsilon)$ for any trace weights differing by $O(\varepsilon)$ from the limiting ones. Here the metric is allowed to be singular off the plane.

Indeed $C_0 M C_0=C_0$. From the definition,
$$
 q^t F(C_0)q=
 \sum_{i,j} q(H_i)q(H_j H_i H_j)+\sum_{i,j}q(H_i H_j)^2 .
$$
Polarize in $q$ with second argument $M H_i$, which represents evaluation against $H_i$ by $\tau$. Modulo the plane this gives
$F(C_0)M H_i=\tfrac12\Psi(H_i)$: the other half of the first polarized sum is in the plane.

For nearby planes use graph coordinates in each character block. Orthonormalize the columns with respect to the varying metric using the positive definite Gram matrix on the plane; keep the notation $D$ for this moving frame. Complete it by columns $J$ within each character space with $D^t M J=0$, subtracting $DD^tM$ times fixed complementary columns. These operations are analytic near the base point even when the ambient metric has a kernel.

Put $R=[D,J]$ and seek
$$
 C=R\operatorname{diag}(I+\varepsilon S,\varepsilon T)R^t,
$$
where $S,T$ are symmetric respecting the character splitting. Express the residual of (1) by left and right multiplication with $R^{-1}$ and $R^{-t}$, respectively, and divide by $\varepsilon$. This extends analytically: the $C-CMC$ part after division is exactly
$$
 \operatorname{diag}(-S-\varepsilon S^2,\ T-\varepsilon T(J^t M J)T).
$$
At zero the off-diagonal part of the equation is therefore stationarity, up to an invertible factor, since the first rows of $R^{-1}$ are $D^tM$. The other parts determine $S,T$ uniquely. In this order the derivative is block triangular and invertible. The implicit function theorem with the weights and $\varepsilon$ as parameters proves the lemma.

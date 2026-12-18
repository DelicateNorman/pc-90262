# Uniform equations on bounded rows

For every fixed $C_0$, consider rows $i$ with $0<a_i\le C_0/N$, ordinary for large $N$. Write $\Pi$ for the projector onto the kept modes. We have uniformly
$$
 \|H_{i,*}-\Pi_{i,*}\|_2=o(\sqrt{a_i}),\qquad
 N a_i=|U_i|^2+o(1),\qquad
 \Pi_{ij}=U_i^t U_j/N. \tag{7}
$$
Indeed the row norm from $\lambda<1/2$ is at most $4\|W_{i,*}\|_2\le C a_i$ since $\sum_{j\ne i} b_{ij}^2\le a_i$. On each discarded high mode (6) gives $|x_i|\le C a_i/\sqrt\kappa=o(\sqrt{a_i})$ since $N\kappa\to\infty$. Replacing kept eigenvalues by one costs $O(\sqrt{a_i}/N)$. This proves (7). Also $(H^2)_{i,*}$ differs from $\Pi_{i,*}$ by the same order since $H$ has norm at most one as an operator and squaring changes a kept coefficient by $O(1/N)$.

There is a uniform lower bound $N a_i\ge c$ on **all** positive rows. Otherwise take rows with $Na_i\to0$. Even on kept modes (6) gives $|x_i|\le C a_i\sqrt N=o(\sqrt{a_i})$, contradicting (7).

## Passing the eigenvector equations to the limit

On the rows of (7) we claim
$$
 K U_i= |U_i|^2 U_i+2\int u (U_i^t u)^2\,d\nu(u)+o(1). \tag{8}
$$
To see this, multiply the kept $W$ equations by $N\sqrt N$. The diagonal terms give the first term on the right. In an exceptional pair $j,l$, $b_{ij}$ and $b_{il}$ are both $o(\sqrt{a_i})$ by (7) and the exceptional eigenvector bounds. In the paired estimate proving (6) this improves the two terms to $o(a_i\sqrt{\kappa_\alpha})$. Hence these pairs contribute $o(1)$ after scaling.

On ordinary $j$ we can replace $b_{ij}^2$ (zero at $j=i$ by convention) by $\Pi_{ij}^2$: the sum of absolute errors is $o(a_i)$ by (7) and Cauchy–Schwarz, using $H_{ii}=3a_i$. The $U_j$ are uniformly bounded there. This gives the integral in (8) by convergence of third moments. The relation holds exactly, without the error, for all $z$ in the support of $\nu$:
$$
 Kz=|z|^2 z+2\int u (z^t u)^2\,d\nu(u). \tag{9}
$$
Indeed $a_i=0$ gives $U_i=0$, and rows with $Na_i>C_0$ have empirical mass at most $C/C_0$. Let $C_0\to\infty$ and use continuity.

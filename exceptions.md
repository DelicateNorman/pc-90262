# Exceptional pairs

In the remainder take any sequence with $N(1-Q)$ bounded and $N\to\infty$. By (1), $\Delta,E=O(1)$ and $L/N$ stays away from zero. Also
$$
 R_{ii}=3a_i-18a_i^2\ge a_i,\qquad \sum_i a_i=O(1),\qquad \sum_i a_i y_i=O(1).
$$
Constants below can depend on this bound but not on $N$.

Call a pair exceptional if $b_{ij}>4/25$. Such pairs are disjoint since $2(4/25)^2>1/36$. Their number is bounded as each endpoint has $d_i\ge(4/25)^2$. All other sites are called ordinary. For a unit eigenvector $x$ of $H$ of eigenvalue $\lambda\ge1/2$ write $\kappa=(\lambda-\lambda^2)/2$, so $W x=\kappa x$.
Equation (3) and the strict gap on ordinary edges give
$$
 \sum_{\text{ordinary }i}a_i x_i^2\le C\kappa. \tag{4}
$$

On an exceptional pair write $b=b_{ij}$ and $\delta=1/6-b$. Both $a_i,a_j$ differ from $1/18$ by $O(\sqrt\delta)$ since $1/36-d_i=9(a_i-1/18)^2$ and $d_i\ge b^2$. The $r$'s and $q_{ij}$ stay bounded below by positive constants. The factorization above gives $1-q_{ij}\ge c\delta$. Writing the pair summand divided by $b^2$ as
$q_{ij}(z_i+z_j)^2+(1-q_{ij})(z_i^2+z_j^2)$, we obtain
$$
 |x_i+x_j|+\sqrt\delta(|x_i|+|x_j|)\le C\sqrt\kappa . \tag{5}
$$
Indeed the factors $\sqrt{r_i},\sqrt{r_j}$ differ by $O(\sqrt\delta)$.

In fact $a_i+a_j=1/9+O(\delta)$ since
$$
 b-4b^2=3b(a_i+a_j)+\sum_{l\ne i,j} b_{il}b_{jl}
$$
and the last sum has absolute value at most $1/36-b^2$. The two rows of $H$ thus differ in Euclidean norm by $O(\sqrt\delta)$, by their Gram matrix. Applying them to $x$ gives $|x_i-x_j|\le C\sqrt\delta$. Together with (5), this proves
$$
 |x_i|+|x_j|\le C\kappa^{1/4}
$$
by separating $\delta\le\sqrt\kappa$ from the opposite case, also covering $\delta=0$.

For any $l$ outside the pair, the row difference and Cauchy–Schwarz give
$$
 |(b_{li}-b_{lj})(1-4b_{li}-4b_{lj})|\le C\sqrt{a_l\delta}.
$$
Both couplings have magnitude at most $\sqrt{1/36-(4/25)^2}<1/20$. Hence
$|b_{li}-b_{lj}|\le C\sqrt{a_l\delta}$.
This extra difference factor is what permits a uniform estimate even on approach to the equality case.

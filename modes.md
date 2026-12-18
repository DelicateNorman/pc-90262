# Which eigenvectors can carry the trace?

For every ordinary row $l$ and $\lambda\ge1/2$,
$$
 |(\kappa-a_l)x_l|\le C a_l\sqrt\kappa . \tag{6}
$$
The left side is the absolute value of $2\sum_{j\ne l} b_{lj}^2 x_j$. For ordinary $j$ use $b_{lj}^2\le9a_l a_j$ and $\sum_{\rm ord}a_j |x_j|\le C\sqrt\kappa$ by (4). For an exceptional pair use
$$
 b_{li}^2(x_i+x_j)+(b_{lj}-b_{li})(b_{lj}+b_{li})x_j ,
$$
with (5) and the row difference. This proves (6).

If $a_l>2\kappa$, divide in (6); otherwise use $|x_l|\le2\sqrt{a_l}$ from the row norm. Thus ordinary entries are $O(\sqrt\kappa)$ in either case. Summing over them and using the exceptional $O(\kappa^{1/4})$ estimate on boundedly many sites gives $1\le C(N\kappa+\sqrt\kappa)$, so $\kappa\ge c/N$.

The number of eigenvalues at least $1/2$ is bounded since $\operatorname{tr}H^2=\sum_i a_i$. Pass to a subsequence of constant such number and with each $N\kappa$ convergent in the extended reals. Keep the $k$ modes for which $N\kappa$ has a finite limit. Denote their orthonormal eigenvectors by $x^\alpha$, their eigenvalues by $\lambda_\alpha\to1$, and let
$$
 U_i=\sqrt N(x_i^\alpha)_{\alpha=1}^k,\qquad
 K=\operatorname{diag}(\lim N\kappa_\alpha).
$$
The $U_i$ are uniformly bounded on ordinary sites.

The empirical measure $N^{-1}\sum_{\rm ord}\delta_{U_i}$ has, after extraction, a probability limit $\nu$ with
$$
 \int u u^t\,d\nu=I_k,\quad \mu=\int u\,d\nu,\quad
 L/N\longrightarrow p:=|\mu|^2>0 .
$$
The second moments follow since exceptional entries of $x^\alpha$ vanish. For the trace claim recall $L={\bf1}^t H{\bf1}$ and $\mathbf{1}^t W{\bf1}=E=O(1)$. The contribution to $L/N$ from eigenvalues below $1/2$ is $O(1/N)$ since $\lambda\le4\kappa$ there. Each discarded high mode contributes $O(1/(N\kappa))=o(1)$. The kept modes give the displayed limit. Thus $k\ge1$ and $0<p\le1$.

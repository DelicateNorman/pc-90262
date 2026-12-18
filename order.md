# Accounting for the ordered direction

We must also retain (9) on sites used by the condensate. They may be rare in the empirical measure. Let
$$
 \xi_N=N^{-1}\sum_{\rm ord} y_i \delta_{U_i}.
$$
It has bounded mass by $\sum_i a_i y_i=O(1)$ and the positive-row lower bound, since free rows have $y_i=0$. Take a weak limit $\xi$ along a subsequence. Rows with $Na_i>C_0$ contribute at most $C/C_0$ to its approximating mass, so (8) again implies (9) throughout its support. Moreover
$$
 \int z\,d\xi(z)=-\mu . \tag{10}
$$
Indeed $\|H({\bf1}+y)\|$ is bounded by (1) using the diagonal of $D$. Project on each kept mode and divide by $\sqrt N$. Exceptional sites make a vanishing contribution since their $a_i$ are bounded below, their number is bounded and $\sum_i a_i y_i=O(1)$.

Let $M=\int zz^t\,d\xi$ and $m=\operatorname{tr}M$. Then
$$
 \liminf \Delta \ \ge\ 6k+12m+4\operatorname{tr}M^2. \tag{11}
$$
For the first two terms of (1), restrict to $J=\{i:0<a_i\le C_0/N\}$ and use $N R_{ii}=3|U_i|^2+o(1)$ on $J$. The estimates on discarded masses for both measures and boundedness of ordinary $U_i$ give the asserted bounds by first taking large $N$, then large $C_0$. Omitted terms are nonnegative.

For (2), on $J\times J$ we have $A_{ij}^2\ge(1-o(1))((H^2)_{ij})^2$, by equality on the diagonal and $|b_{ij}|\le3C_0/N$ otherwise. Restrict $H^2$ to $J$ and multiply on both sides by $\operatorname{diag}(\sqrt{y_i})$ there. Dropping the contributions from all but the kept eigenvectors before this operation can only decrease the squared Frobenius norm by positive semidefinite order. The resulting squared norm is
$$
 \sum_{\alpha,\beta}\lambda_\alpha^2\lambda_\beta^2
 \left(\frac1N\sum_{i\in J} y_i U_{i\alpha} U_{i\beta}\right)^2.
$$
The same tail estimate gives $\operatorname{tr}M^2$ in the successive limit (up to errors vanishing with $1/C_0$). This proves (11).

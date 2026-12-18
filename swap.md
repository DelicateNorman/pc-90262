# Two roots force two exact blocks

On all active sites the values $u_i=\sqrt N x_i$ stay bounded and uniformly away from zero by (7), the positive-row bound and $\max_i a_i=O(1/N)$. Equation (8) shows they approach the two roots uniformly. The following divided-difference argument excludes splitting within either cluster.

For a transposition of sites $i,j$, denote rotated quantities by primes and put $\delta=|x_i-x_j|$. Since $\|X-X'\|=\sqrt2\delta$, subtracting the last two representations of $G$ gives
$$
 \|S-S'\|\le C\delta +6\eta\|S-S'\|,\quad
 \|S-S'\|+\|G-G'\|=O(\delta),\quad
 \|F-F'\|=O(\delta/N),
$$
where $F=\mathcal S(S^2)$. The norms are Frobenius; the factor $\eta$ comes from operator norm in each product. For a first-slot slice, $\|G_{i,*}\|^2=R_{ii}=O(1/N)$ and $\|F_{i,*}\|=O(N^{-3/2})$. Indeed rows of $S$ are those of $G$ projected off $X$ on the right, multiplication by $S$ costs $\eta$, and the pairings keep the first slot fixed.

In the exact row equation $(W x)_i=\sum_{jkl}x_j G_{ijkl}^2=\kappa x_i$, replace $G$ by $\lambda^2 J$. The resulting equation is
$$
 \kappa x_i=\lambda^4(x_i^3+2M_3x_i^2+6x_i^5)+e_i,\qquad
 M_3=\sum_j x_j^3,\qquad |e_i-e_j|\le C\delta/N^2.
$$
For the polynomial, the $j=i$ terms of the sum for $J$ give $x_i^3(1+8x_i^2)$, the rest $2x_i^2(M_3-x_i^3)$. For the error write $G^2_{ijkl}-\lambda^4 J^2_{ijkl}=F_{ijkl}(G_{ijkl}+\lambda^2 J_{ijkl})$ entry by entry. Compare this weighted sum with its rotated version at fixed site $i$. Changing the weights costs $O(\delta N^{-3/2}N^{-1/2})$. Changing either factor costs $O(N^{-1/2}[(\delta/N)N^{-1/2}+N^{-3/2}\delta])$ by the preceding bounds.

If unequal entries approach the same root after rescaling, subtract, divide by their signed difference and multiply by $N$. Since $\sqrt N M_3\to c$, the root $u$ must satisfy $K=3u^2+4cu$, but $K=u^2+2cu$. This would give $u=-c$ and $K\le0$, impossible. Thus the active eigenmatrix has exactly two levels eventually (both roots occur by the equality moments). Its stabilizer gives the asserted orthogonal blocks. The argument applies to any putative failing subsequence.

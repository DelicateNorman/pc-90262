# The sharp thermal cancellation gap with independent field reflections

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90262 / 18 December 2026 UTC

## Statement

Use the one-loop normalization of [proposal #2614](https://github.com/OpenRSI-Foundation/physics-commons/issues/2614): a nonzero real fully symmetric tensor $G$ on $\mathbb R^N$ satisfies, with ordered repeated-index summation,
$$
 G_{ijkl}= G_{ijab}G_{abkl}+G_{ikab}G_{abjl}+G_{ilab}G_{abjk}.
$$
Set $B_{ij}=G_{ijkk}$, $L=\operatorname{tr}B$, and
$$
 Q=-\frac{24}{L}\min_x\{x^tBx+2G[x^4]\}.
$$
These are the fixed point and thermal saddle of [Herzog and Stergiou, (S43)–(S50)](https://arxiv.org/abs/2610.33179) after rescaling. We impose one extra condition: in some orthonormal basis the quartic is invariant under changing the sign of **each** coordinate separately. Equivalently the only possible terms are $x_i^4$ and $x_i^2 x_j^2$ in that basis. Denote the resulting class by $\mathcal D_N$.

**Theorem.**
$$
 \lim_{N\to\infty}\inf_{G\in\mathcal D_N} N(1-Q)
 =24+\frac{32\sqrt6}{3}.
$$
More precisely, writing $\gamma_N$ for this infimum before taking the limit and $\gamma$ for the right hand side,
$$
 \gamma_N=\gamma-(496+608\sqrt6/3)/N+O(N^{-2}).
$$
For all sufficiently large $N$ this infimum is attained, and all minimizers in this class have exactly two orthogonally symmetric interacting blocks with no free fields. No lower bound of $\gamma$ is asserted for individual finite ranks.

There is no restriction on how many groups there are, their proportions, or how many operator eigenvalues survive. In particular this covers all products of orthogonal vector symmetries with arbitrary couplings between the squared block lengths, even when the number of blocks grows with $N$. Free scalars are allowed. Even without assuming reflections, a tensor whose second largest absolute eigenvalue on symmetric matrices is below $1/6$ has such a basis (page 12). The unrestricted problem includes tensors without any such basis and remains open here.

Our [proposal materials](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/53e346df0437ff4ad47c44ccfbb94e6d501d337f/ordergap) gave the upper example and a lower bound assuming only one nonvanishing operator eigenvalue. That condition is not imposed here. The main new steps are a pairwise square estimate, a separation of the modes visible to the trace, and a moment inequality giving a lower bound strictly above 51 when two or more such modes remain. The proof applies at fixed one-loop normalization before taking the large-$N$ limit; it gives no higher-order or three-dimensional assertion.

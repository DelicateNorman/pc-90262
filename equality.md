# Rigidity at the limiting optimum

Write $\gamma=24+32\sqrt6/3$. Take any sequence in $\mathcal D_N$ with $N(1-Q)\to\gamma$. We show it eventually has exactly two interacting orthogonally symmetric blocks, up to rotations and free coordinates. This statement is about exact equalities at large finite $N$ along the sequence.

As above work along extracted subsequences. By (13), $k=1$. Equality in the one-mode argument forces
$$
 \beta=\sqrt{3/2},\quad r=1+\sqrt6/3,\quad
 \nu(u\ne0)=1,\quad m=\beta,\quad E\to3 .
$$
Indeed any excess in $2E$ above the lower bound six in (11) persists in $\Delta$ along a further subsequence. In fact $\max_i a_i\to0$. A positive outlier would lie outside every bounded-row truncation used for $E$ in (11), adding at least its $a_i$ to the limiting lower bound. Thus $E=\sum_i(3a_i-18a_i^2)$ gives $\sum_i a_i\to1$. The kept eigenvalue $\lambda\to1$ then exhausts $\operatorname{tr}H^2$; all other eigenvalues tend to zero uniformly.

There are no exceptional pairs eventually. For the unit eigenvector $x$ of the kept mode we have $|x_i|=O(N^{-1/2})$. Every other eigenvalue of $H$ is now below $1/2$, so the Euclidean norm of row $i$ of $H-\lambda x x^t$ is $O(a_i)$ as on page 6. Hence $\sqrt{a_i}\le C/\sqrt N+C a_i$, proving $\max_i a_i=O(1/N)$. The largest row sum of $W$ is then $O(1/N)$, so all other eigenvalues of $H$ are $O(1/N)$ by $\lambda'\le4\kappa'$.

On real symmetric matrices with the Frobenius norm the full operator $G$ acts by $H$ on diagonal matrices and by $2b_{ij}$ on symmetric off-diagonal units. Therefore
$$
 G=\lambda X\otimes X+S,\qquad X=\operatorname{diag}(x),\qquad
 SX=0,\quad \eta=\|S\|_{\rm op}=O(1/N),
$$
where $X\otimes X$ maps $Z$ to $X\langle X,Z\rangle$.

Let $\mathcal S$ sum the three slot pairings of a pair-symmetric array as in the fixed point equation. Then
$$
 G=\lambda^2 J+\mathcal S(S^2),\qquad J=\mathcal S(X\otimes X).
$$
This already shows any orthogonal field rotation stabilizing $X$ stabilizes $G$ when $6\eta<1$. Subtract the rotated equation: the norm of the difference of the two $G$'s is at most $6\eta$ times the norm of the difference of the two $S$'s, which is the same. This observation also holds without the reflection assumption for any leading eigenmatrix with the stated spectral gap. Diagonalizing it thus supplies independent reflections whenever the remaining absolute eigenvalues are below $1/6$.

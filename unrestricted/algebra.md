# A finite coefficient equation

Use real symmetric matrices in five blocks, denoted $A,P,+,-,E$, with respective matrix sizes $1,2,1,1,2$. Replicate each block as a tensor product with an identity of size $n_A,n_P,n_+,n_-,n_E$ respectively, where $n_E=2$ and
$$
 N=n_A+2n_P+n_++n_-+2n_E .
$$
This gives nine basic quadratic forms. Fix a basis $D_a$ of this space of matrices. Use $I,X,Z$ on each two-dimensional factor with
$$
 X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad Z=\operatorname{diag}(1,-1).
$$
Write $\tau(H)=\operatorname{tr}(H)/N$, $M_{ab}=\tau(D_aD_b)$ and $\ell_a=\tau(D_a)$. Matrix words need not be symmetric: use their symmetric part when evaluating a functional on symmetric matrices. The block products do not depend on the multiplicities. We can vary the trace weights continuously; a two-dimensional block contributes its fraction of the fields times the half-trace of its matrix. In the limiting trace the $E$ fraction is zero.

Let $C$ be a real symmetric coefficient matrix. Define the fully symmetric tensor
$$
 G_{ijkl}=\frac1N\sum_{a,b}C_{ab}\big[
 (D_a)_{ij}(D_b)_{kl}+(D_a)_{ik}(D_b)_{jl}+(D_a)_{il}(D_b)_{jk}\big].
$$
For any real functional $q$, writing $q_a=q(D_a)$, define the symmetric matrix $F(C)$ by
$$
 q^t F(C) q=\sum_{a,b,c,d}C_{ab}C_{cd}
 \big[q_a q(D_d D_b D_c)+q(D_bD_c)q(D_dD_a)\big].
$$

**Sufficient equation.** With $\varepsilon=1/N$ (a rank parameter, not the dimensional expansion parameter), it suffices to solve
$$
 C=CMC+4\varepsilon F(C). \tag{1}
$$
Indeed, for $q(H)=y^t H y$ put $S=\sum C_{ab}q_aD_b$ and $T=\sum C_{ab}D_a yy^tD_b$. Then $NG(yy^t)=S+2T$ and $NG[y^4]=3q^tCq$. The squared Frobenius norm of $S+2T$ is $Nq^t CMC q+4q^t F(C)q$ by expanding the two traces $\operatorname{tr}(ST)$ and $\operatorname{tr}(T^2)$. This proves sufficiency without any independence assumption on products of the quadratic forms.

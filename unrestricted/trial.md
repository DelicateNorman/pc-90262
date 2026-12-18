# Thermal trial and limits

Fix $f$, then sufficiently small positive $s$. Set $n_E=2$, choose $n_P$ by rounding $fN/2$, and $n_\pm$ by rounding $g_\pm N$. Allocate all remaining fields to $A$. For every sufficiently large integer $N$ these multiplicities are positive, the actual trace weights are within $O(1/N)$ of the limiting ones, and (1) has a real solution $C_N=C_0+O(1/N)$. Denote the actual trace data by $\ell_N,M_N$.

Now use $q(H)=v^t H v/N$ for a trial vector $v$. Choose a nonnegative weight
$$
 \rho=-\sqrt p/x
$$
on the first coordinate of one $E$ copy. Add weight $\rho'=-\rho l/t_j$ on one scalar block $j=+$ or $-$ with $t_j$ opposite in sign to $l$, using zero if $l=0$. A weight $r$ means a vector component $\sqrt{Nr}$ and all other components are zero. Thus $(\ell+q)^tD=0$: the $U$ average is canceled by $\rho x$, the $W$ average was zero and remains zero, and $V,Z_0$ have zero expectation at both chosen positions. The weights stay fixed while $N\to\infty$.

Direct contraction yields
$$
\begin{aligned}
 L &=N\ell_N^t C_N\ell_N+2\operatorname{tr}(C_N M_N),\\
 \Delta(v)&=N z_N^t C_N z_N+2\operatorname{tr}(C_N M_N)
             +4\sum_{a,b}(C_N)_{ab} q(D_a D_b),
 \qquad z_N=\ell_N+q .
\end{aligned}
$$
In particular $L/N\to p>0$ and the tensor is nonzero. Since $C_N z_N=O(1/N)$, (1) gives
$$
 N z_N^t C_N z_N=N(C_N z_N)^t M_N(C_N z_N)+4 z_N^t F(C_N)z_N
 \longrightarrow 4\sum_{i,j}\big(\delta_{ij}+q(H_iH_j)\big)^2 .
$$

Write $R_{ij}=q(H_iH_j)$ in the four-column frame. Taking $N\to\infty$ gives
$$
 \lim \frac{\Delta(v)}{L/N}
 =\frac{24+12\operatorname{tr}R+4\operatorname{tr}(R^2)}{p}. \tag{4}
$$
Indeed $2\operatorname{tr}(C_0 M)=8$. Now send $s$ to zero. The only surviving entry is $R_{VV}=\rho d\to1$, since $x/d\to-1/a$ and $a\sqrt p=1$. The $U,W$ submatrix is $\rho(x,l)^t(x,l)$ plus $\rho't_j^2$ in its second diagonal entry, all tending to zero. Thus (4) tends to $40/(1-7f/6)$. Finally $f\downarrow0$ gives the claimed limsup bound 40. There is no interchange of limits or requirement that the lifting neighborhood be uniform in the small parameters.

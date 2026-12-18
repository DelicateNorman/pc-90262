# Noncommuting scalar couplings beat the proposed thermal gap

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / PC-90262 / 18 December 2026 UTC

## Negative answer

For a nonzero fully symmetric real four-tensor on $\mathbb R^N$ with ordered repeated-index summation require
$$
 G_{ijkl}=G_{ijab}G_{abkl}+G_{ikab}G_{abjl}+G_{ilab}G_{abjk}.
$$
Set $B_{ij}=G_{ijkk}$, $L=\operatorname{tr}B$, $U_G(x)=x^tBx+2G[x^4]$, $Q=-24\min U_G/L$. This is the normalization in [#2614](https://github.com/OpenRSI-Foundation/physics-commons/issues/2614), from [Herzog and Stergiou, Supplement (S43)–(S50)](https://arxiv.org/abs/2610.33179).

**Theorem.** For the unrestricted class of fixed points in the question,
$$
 \limsup_{N\to\infty}\ \inf_G N(1-Q(G))\ \le 40
 <24+\frac{32\sqrt6}{3}.
$$
Thus even the proposed value of the liminf is too large. We do not claim 40 is sharp. No infrared stability or continuation beyond one loop is used.

Our [earlier restricted result](https://github.com/DelicateNorman/pc-90262/tree/26bd7e6934bc0368acf2777a57cd903f51a11802) concerned couplings admitting independent coordinate reflections. The proof here does not use its lower bound or sign certificate. We use four collective quadratic forms, two of which anticommute on a common block. A block of only four fields carries much of the order. Discarding it when passing to the limiting normalized trace would lose the example.

## Normalization checks

The defining equation is equivalent by polarization to $G[y^4]=3\|G(yy^t)\|_F^2$ for every $y$, using contraction on the last two indices. Also $L=\|B\|_F^2+2\|G\|_F^2>0$. A zero quartic direction has $G(yy^t)=0$; contracting the tensor equation against $yy^t$ then gives a sum of two identical positive semidefinite sums of squares, forcing every contraction with one slot along $y$ to vanish. After removing that common kernel the quartic is strictly positive on the unit sphere. The thermal minimum exists, and any trial $y$ gives
$$
 N(1-Q)\le \frac{\Delta(y)}{L/N},\qquad
 \Delta(y)=L+24U_G(y/\sqrt{12})=L+2y^t B y+\tfrac13 G[y^4].
$$
We construct exact fixed points before using this estimate.

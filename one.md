# One trace-scale mode and sharpness

When $k=1$, arrange the sign so $\mu>0$. By (9) all nonzero values under both measures solve
$$
 u^2+2c u=K,\qquad c=\mathbb E_\nu[u^3].
$$
Here $K>0$. Denote the roots by $a>0$ and $-b<0$. The mean of $\nu$ is positive and (10) requires $\xi$ to charge the negative root. This does not require $\nu$ to charge that root. On the roots and zero we have $u^3=(a-b)u^2+ab u$, hence $c=a-b+ab\mu$. Thus with $r=b/a$,
$$
 \mu b=\frac32(r-1)=:\beta>0.
$$
Using $u^2=(a-b)u+ab$ at nonzero entries,
$$
 1=(a-b)\mu+ab\,\nu(u\ne0),\qquad
 p=\mu^2\le\frac{\beta^2}{1+2\beta/3+2\beta^2/3}.
$$

Also $m\ge\beta$ since $u^2\ge-bu$ on this set. From (11),
$$
 \liminf N(1-Q)\ge
 \frac{(6+12\beta+4\beta^2)(1+2\beta/3+2\beta^2/3)}{\beta^2}
 = 24+\frac{32\sqrt6}{3}
 +\frac{2(2\beta^2-3)^2}{3\beta^2}
 +\frac{8(2\beta-\sqrt6)^2}{3\beta}.
$$
This is the two-root optimization of the original proposal applied only to the trace-scale modes. Additional localized modes have not been assumed absent.

## Sharpness

Take the [two-block sequence in the original materials](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/53e346df0437ff4ad47c44ccfbb94e6d501d337f/ordergap/blocks.md), based on [Chai et al., (3.6)–(3.9)](https://arxiv.org/abs/2005.03676). These are in $\mathcal D_N$ for every sufficiently large $N$. We include a verification below. Together with the subsequence lower bounds, this proves the limit: any violation along a subsequence of near-infima with bounded scaled deficit would admit one of the preceding reductions.

# Noncommuting scalar couplings beat the proposed thermal gap

[PC-90262](https://github.com/OpenRSI-Foundation/physics-commons/issues/2614) · [Nine-page proof](unrestricted/proof.pdf) · [Proof sources and reproduction guide](unrestricted/README.md) · [Checks](unrestricted/check_output.txt) · [Research log](unrestricted/log.md)

**Proposed disproof.** With no symmetry assumption on the one-loop fixed points, we construct a family proving
$$
\limsup_{N\to\infty}\inf_G N(1-Q(G))\le40 < 24+32\sqrt6/3 .
$$
This answers the yes/no question in the negative. The exact unrestricted optimum is unknown to us.

Two anticommuting matrices on a common block cancel a cubic term. Four more fields can then carry a large condensate with little cost in the normalized trace. Pages 1–7 prove the bound 40 analytically, taking the large-rank limit before the two small-parameter limits. Pages 8–9 and the [rational interval certificate](unrestricted/uniform.py) give a separate disproof from the same coefficient equation: for every integer $N\ge10^{60}$ there exists an exact fixed point with $N(1-Q)<42.58$. That cutoff is sufficient for this certificate; the trial value need not be optimal.

## Earlier companion: independent field reflections

[Original version](https://github.com/DelicateNorman/pc-90262/tree/26bd7e6934bc0368acf2777a57cd903f51a11802) · [15-page proof](proof.pdf) · [Research log](log.md) · [Reproduction output](check_output.txt)

**Restricted theorem.** Work at one loop, with orthonormal coordinates in which each field can be reflected separately. The sharp large-rank gap in this class is $24+32\sqrt6/3$. Its first correction for the scaled objective $N(1-Q)$ is $-(496+608\sqrt6/3)/N$. For all sufficiently large sizes the infimum in this class is attained and every minimizer consists of two interacting orthogonally symmetric blocks. The proof gives no explicit onset or exact rounding rule. The disproof above is independent of this theorem.

**Scope.** This includes any number of orthogonal vector blocks, arbitrary sizes, free sectors, and all real fixed points for which the second largest absolute eigenvalue on symmetric matrices is below $1/6$ (see page 12). The source model and normalization are due to Herzog and Stergiou; the two-block equations are due to Chai et al. The upper example and one-mode calculation were already in our [initial material](https://github.com/DelicateNorman/pc-open-questions-20261216/tree/53e346df0437ff4ad47c44ccfbb94e6d501d337f/ordergap). Our new lower bound uses neither a one-mode hypothesis nor a fixed number of blocks.

### Reading order

1. [Statement](theorem.md), [positive residual](residual.md) and [comparison on the diagonal sector](pairs.md).
2. [Exceptional pairs](exceptions.md), [trace modes](modes.md), [uniform approximation](rows.md), [condensate measure](order.md).
3. [Moment obstruction](moment.md), [elimination](eliminate.md), [one-mode equality](one.md), [upper sequence](example.md).
4. [Rigidity](equality.md), [row transposition](swap.md), [finite correction](correction.md), [rounding and attainment](optimum.md).

### Reproduction

Use Python 3.12.3 and SymPy 1.14.0, assertions enabled.

~~~sh
python3 -B certify.py
python3 -B interpolate.py
python3 -B algebra.py
python3 -B derivative.py
python3 -B finite.py
python3 -B brackets.py
~~~

The proof's finite sign test is on page 9. The first program expands integer or rational coefficients of 17 rectangles, using [poly.py](poly.py). The second independently recovers all 525 numbers by interpolation using fractions and the quadratic in (12) directly. Their ordered list hashes should agree. The remaining scripts verify the symbolic eliminant and factorizations, differentiate the finite correction two ways, exercise exact finite systems and enclose trial values on the rounded two-block sequence. These are author checks, not a platform decision or a formal proof of the limits.

Optional PDF build: **python3 -B render.py** with Pandoc and pdfLaTeX, including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, verification, implementation and writing. Original text and data CC BY 4.0; original code Apache-2.0.

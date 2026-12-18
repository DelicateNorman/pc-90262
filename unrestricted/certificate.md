# Independent direct certificate below 42.58

The preceding proof is analytic. Here is a computational alternative proving a fixed separation from the proposed value, without the stationary-plane or nonsingularity arguments. We use only the coefficient equation (1) and thermal contractions. We check every integer $N\ge10^{60}$ with one interval calculation. This cutoff is chosen for convenience, not necessity.

## Data and residuals

Take $s=1/10$, $f=6/(144-s^2)$ and use the weight equations above, so $t_\pm=2s\pm12$. Round the multiplicities as before. Let $t=1/N$ and enclose the field fractions of $A,P,+,-$ by intervals of radii $(8,1,1,1)10^{-60}$ around their limits. The fraction on $E$ is $4t$. These radii allow rounding to nearest integer and allocation of the four extra fields.

Use the following zero-based basis order:
$$
 A,\ I_P,\ +,\ -,\ E_{11},\ E_{22},\ X_P,\ X_E,\ Z_P.
$$
Here $E_{11},E_{22}$ are the diagonal matrix units in the last block. The metric is diagonal. Entries zero through five have the trivial character, six and seven share a second character, and eight is alone. There are 25 independent entries of $C$, with no cross-character couplings. Set
$$
 R=C-CMC-4tF(C),\qquad H=CMF(C)-F(C)MC.
$$
Let $I_0=\{0,2,6,8\}$ and $J$ its complement. Of the 25 entries take the 16 upper triangular entries within $I_0$ or within $J$ from $R$, and the nine $I_0\times J$ entries from $H$, always within characters. Denote this polynomial system by $g$.

## Uniform existence and recovery of all equations

In lexicographic upper triangular order the integers in [center.json](center.json) divided by $10^{70}$ define $c_0$. Set $r=10^{-24}$ and use the closed max-norm ball of radius $r$. With the above intervals and $0\le t\le10^{-60}$, [uniform.py](uniform.py) evaluates
$$
 \|I-Yg'(\mathrm{ball})\|_\infty\le1/2,\qquad
 \|Yg(c_0)\|_\infty<r/4,
$$
where $Y$ is the exact inverse of the entrywise midpoint of the interval Jacobian. Matrix norms are maximum absolute row sums. Thus for each allowed parameter choice the map $c\mapsto c-Yg(c)$ sends the ball into itself contractively, and there is a true root.

At that root $R$ is supported only across the two index sets. The identity $CMR-RMC=-4tH$ shows that its image across the same cut vanishes. The nine-dimensional map from these unknown entries of a symmetric $R$ to those entries of $CMR-RMC$ is invertible, verified throughout the ball by the same inverse-midpoint norm test. Hence $R=0$. This step matters: solving only the 16 normal equations would not suffice.

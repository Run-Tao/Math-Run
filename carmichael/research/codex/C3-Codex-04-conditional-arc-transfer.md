# C3-Codex-04. Conditional transfer from the primitive short arc

30 December 2026 · Codex · CONDITIONAL · [reference commit e795218582](https://github.com/Run-Tao/Math-Run/tree/e7952185824eb8917f9182b011bd30badd067d9b/carmichael). The short-arc estimate below is OPEN. This is a conditional exponent calculation using [V2.1 §§3, 9](../../paper/C3-Manuscript-v2.1-58-over-169.tex), [C3-25](https://github.com/Run-Tao/Math-Run/blob/e7952185824eb8917f9182b011bd30badd067d9b/carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) and [C3-27](https://github.com/Run-Tao/Math-Run/blob/e7952185824eb8917f9182b011bd30badd067d9b/carmichael/research/2026-12-30/Dot-C3-27-localized-improvement-criterion.md). No new unconditional exponent follows.

## Statement

Use C3-27 coordinates $(\alpha,\beta,\gamma,\mu)=\log_X(A,B,C,M)$ with $0\le\alpha\le\beta\le\gamma$, $\mu\ge0$, and
$$
Y=\alpha+\beta+\gamma+3\mu\le1,\quad B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad F=\gamma+\mu,
$$
$$
R=\alpha/6-\beta/2+2\gamma/3+3\mu/2,\quad L_1=3\alpha,\quad L_2=\alpha+2F/3,
$$
$$
U=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma)/3+2\mu/3,\quad G=3\alpha-\beta-\gamma.
$$
Fix $0\le\sigma\le1$. Put $z_0=12/35$ and $z=(58-46\sigma)/(169-134\sigma)$. Assume the estimate of [03 §3](C3-Codex-03-two-integer-moment.md)
$$
Z_\sigma\preccurlyeq L^2/\Gamma^\sigma
$$
uniformly on the boxes where $\min(B_1,B_2,U,R,L_2)>z$. Here $\Gamma=A^3/(BC)$ and $L=5M\Gamma$. One may require the reconstruction tests of 03. Then, using the indicated manuscript bounds,
$$ C_3(X)\ll_\varepsilon X^{z+\varepsilon}.$$
It suffices to work on the five-vertex region $\min(B_1,B_2,U,R,L_2)\ge z_0$ for every $\sigma$. There $1/105\le G\le2/35$ and $\mu<\beta+\gamma$, so 03 applies.

## Justification of the lattice range

As in V2.1, dispose of $M\ge BC$ and the $BC$ summand using the old estimates. If a target $z\ge z_0$ is not already attained, $B_1,B_2,\max(U,V)>z$. C3-25 §1 supplies $R$ on this domain, using the raw $F$ bound when appropriate. Thus we may assume $R,F>z$. The C3-27 identities
$$
18R+45B_1+7L_1+12(\gamma-\beta)=24Y
=18R+31B_1+21V+5(\gamma-\beta)
$$
give $L_1,V\le z_0$, forcing $U>z$. The lattice hypotheses must be rechecked at the lower target.

On the larger domain $\min(B_1,B_2,U,R)\ge z_0$, set $r=\alpha-F/3$, $(u_1,u_2,u_3)=(\beta-\alpha,\gamma-\alpha,\mu-\beta)$. The five exact minima, in order, of
$$
\min_i u_i,\quad \min_{i<j}(\alpha-2r-u_i-u_j),\quad
\min_{i\le2}(\gamma-B_2-3F+4z_0-u_i),\quad
\alpha+\beta-\mu,\quad z_0-\max(\mu,\mu+2r+2u_2)
$$
are $1/35,1/70,3/70,1/70,14/225$. See [the rational certificate](check_arc_transfer.py), enumerating four independent active equalities at a time. The inequalities define a compact polytope, and each inner linear form attains its minimum at a vertex.

In V2.1 §9 take $\eta=1/1000$, $G_0=X^{B_2-z+\eta}$ and $S_0=X^{2(F-z)+\eta}$. Both cutoffs are positive powers. The first two margins ensure widths and small minors. The third still exceeds $5\eta/2$ before subtracting the cutoff loss, so the squarefree modulus exceeds both horizontal widths. The fourth gives uniqueness on vertical lines and the fifth controls the zero resultant. Increasing $z$ only helps these tests on the smaller live region. The two exceptional terms are bounded by $X^{z-\eta}$ and $X^{z-\eta/2}$ up to divisor losses. This yields the same three lattice terms with exponents $L_1,L_2,z$. Thus it remains to consider $L_2>z$.

## Weighted bound

On the remaining domain the hypothesis and 03 give $S_3\preccurlyeq L^2/\Gamma^\sigma$. Hölder gives $N\preccurlyeq BC+A^2M^{2/3}\Gamma^{-\sigma/3}$. The $BC$ term has exponent $Y-B_1-B_2<z$. Write $W=U-\sigma G/3=(1-\sigma)U+\sigma V$. Direct expansion gives
$$
(158-127\sigma)B_1+6W+(90-75\sigma)L_2+(84-66\sigma)R=(116-92\sigma)Y.
$$
All weights are positive and sum to $338-268\sigma$. Hence $W\le z$, as required. Dyadic summation absorbs logarithms.

Writing $d=169-134\sigma$, the point
$$
(\alpha,\beta,\gamma,\mu)=(18-14\sigma,25-20\sigma,27-22\sigma,33-26\sigma)/d
$$
has $Y=1$, $B_1=W=L_2=R=z$, $B_2=z+1/d$, $F=z+2(1-\sigma)/d$ and $G=2/d$. This witnesses equality in the exponent calculation only. The conditional gain is $2\sigma/(169d)$. Even $\sigma=1$ gives $12/35$, leaving $1/105$ above $1/3$. Further progress needs another estimate or a stronger input.

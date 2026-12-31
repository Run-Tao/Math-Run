# C3-131: Direct no-lattice global transfer to \(1/3+1/135\)

**Unconditional upper-bound proof candidate, 31 December 2026, independently cross-audited.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{46/135+\varepsilon}
      =X^{1/3+1/135+\varepsilon}.}
\]
This applies the smooth/singular quartic projection of [C3-130](C3-130-quartic-smooth-basepoint-projection.md) to the full direct recentered-prism count. It does not use the old affine-lattice or dense-cell subdivision proof. The earlier analytic divisor, determinant-moment and switched-modulus square-sieve inputs are the internally reviewed V2.1 ones. No unproved correlation estimate, RH or GRH is assumed. External qualified human review of the full proof chain remains pending.

## 1. The analytic domain

Use C3-124/C3-128 notation and the same direct analytic transfer: with \(z=46/135\) impose the old-live constraints \(B_1,B_2\ge z\), and \(U\ge z\) or \(V\ge z\); then split into \(F\ge z,E\ge F\) (raw divisor bound) or \(R\ge z,F\ge E\) (optimized square sieve). The elementary probe range was proved in C3-25 §1; at this target the exact base margins are
\[
 (\min\alpha,\max(\beta-\mu),\max(F-E-3\alpha))=
 (13/135,-1/45,-577/2160),
\]
\[
 (101/945,-1/45,-169/630)
\]
on the \(U,V\) domains respectively. These assure the same analytic input range. The final regions satisfy the full-modulus uniqueness condition \(\mu-\alpha-\beta-\gamma<0\), proved directly from \(hQ\equiv s+a\bmod a^2s\) and \((Q,a^2s)=1\) in C3-127. Also the horizontal widths remain strictly below \(\gamma\), and \(K>0\).

For a box choose horizontal exponent \(0<u<\gamma\), put
\[
 K=\mu-\alpha,\quad W=K+\max(0,u+2\alpha-2\gamma),\quad H_F=\beta+\gamma+W.
\]
The primitive recentered graph and its scaled Mahler height give exactly the C3-124 prism:
\[
 \mathcal E=\theta(\theta+1)u/2+(1+3\theta)(K+W)/6-\theta H_F/2,\quad
 r=\lambda\max(0,\mathcal E).
\]
Take \(\theta=81/100,\lambda=707407/10^6\) in all four polytopes. The reciprocal normalizer check is
\[
 \lambda^2(8/9)(\theta+1/2)^3-1
   =182527344059/1125000000000000000>0.
\]
Hence the same graph-minor, good-prime refinement, persistence and uniform height arguments give per-base exponent \(\max(2r,r+p)\) up to fixed arbitrarily small positive slack, where \(p\) bounds every persistent curve. Base intervals cost \(X^{\alpha+\beta+\gamma-u+\varepsilon}\).

## 2. Persistent-curve envelope with projection

All C3-128 elementary and ordinary height bounds remain, except for the hard quartic \(d=4,j=\deg_y=2\), present \(p_{22}\). Replace the old two direct-congruence height terms with the C3-130 cases:
- If \(P_2(x_*)=0\), scaled leading-coefficient height is at least \(\beta+\gamma+2K\), already covered.
- If the opposite rational basepoint is singular and \(P_2(x_*)\ne0\), the double rational root yields \(\alpha_N^2\mid (a+b)^2P_2(x_*)\), giving exponent at most \(\max(0,(2u+2K-4\alpha-2\beta+2\gamma)/16)\).
- If the basepoint is smooth, choose one of three bounded integer shears to avoid the \(J\)-root in \(P_2\). The exact rational substitution \(y=(Qw-s-a)/J\), after clearing denominators and dividing **exactly one** primitive \(Q\) factor, gives an absolutely irreducible degree-five plane curve in \((x,w)\). Its \(x^3w^2\) coefficient after primitive normalization has absolute value \(\ge a+b\); this is because its \(w^2\) coefficient is \(P_2Q\), whose content divides \(p_{22}\). With filtration \(3i+4j\) this yields weighted-height curve exponent at most \(\max(0,(32u+27W-12\beta)/289)\). The fixed-\(J=0\) points cost a bounded contribution.
All exact algebraic, factor-multiplicity, absolute irreducibility and singular cases are proved in C3-130, not assumed here.

Consequently \(p\) is the maximum of
\[
\begin{gathered}
0,\ \max(u,K)/6,\ u-(\alpha+\beta)/2,\ K/5,\ u/12+K/8,\\
(5u+K-\beta-\gamma)/25,\quad(4u+K-2\alpha-\beta+\gamma)/25,\\
(4u+2K-\beta-\gamma)/16,\quad(3u+2K-2\alpha-\beta+\gamma)/16,\\
(32u+27W-12\beta)/289,\quad(2u+2K-4\alpha-2\beta+2\gamma)/16,
\end{gathered}
\]
and the previous ordinary height terms for \(d=2,3,4,\ 2\le j\le d,\ (d,j)\ne(4,2)\) defined in C3-128. In particular, the degree-five and higher treatment is unchanged. The actual logarithmic widths may satisfy \(u<K\); all displayed terms and the weighted projection proof are valid in either orientation.

Since \(W\) has positive coefficient in the smooth projected-curve term and in the graph arch numerator, the full exponent
\[
 S=\alpha+\beta+\gamma-u+r+\max(r,p)
\]
is convex in the joint logarithmic parameter vector and \(u\). Interpolate selected horizontal widths by barycentric combinations of the exact parameter vertices, as in C3-124/128; strict affine requirements are preserved uniformly.

## 3. Exact vertex certificate

The standalone [C3NoLattice135Certificate.py](C3NoLattice135Certificate.py) uses standard-library Python Fraction arithmetic, exact active-constraint vertex enumeration, and selection of \(u\) from the \(10^{-6}\) grid below \(\gamma-10^{-5}\). It was actually run independently; all assertions passed. The four vertex counts are \(5,9,5,9\). All four regions have the same exact upper selected peak
\[
 \max S=\frac{241458155715859823}{708750000000000000}
        \approx0.3406817012.
\]
The gap to \(z=46/135\approx0.3407407407\) is
\[
 \frac{41844284140177}{708750000000000000}
    \approx5.904\cdot10^{-5}>10^{-5}.
\]
A worst vertex is \((38/315,1/7,1/7,187/945)\) with width \(u=12747/125000\). Uniform graph/refinement/curve slacks \(10^{-6}\) each fit well inside the exact margin; the usual dyadic and divisor losses are absorbed in \(\varepsilon\).

A completely separate rational optimization by another independent reviewer, with \(\theta=4/5\) and a different affine envelope for some higher-degree factors, also certified \(46/135\). The current script and analytic argument therefore give the claimed full actual global count relying only on the original analytic divisor/moment/sieve estimates and the new generic graph-prism determinant. No claim of a proof of \(1/3\), full Lean formalization of analytic estimates or external peer-reviewed publication is made.

The accompanying [C3Projection135Certificate.lean](C3Projection135Certificate.lean) also compiled successfully, with 29 exact finite rational vertex-check declarations (see [build log](C3-Projection135-Lean-build.txt)). This checks arithmetic at the selected vertices only; the Python enumerator and analytic proof are separate.

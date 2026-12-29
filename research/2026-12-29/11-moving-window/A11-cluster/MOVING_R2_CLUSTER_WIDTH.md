# A11. Translation-invariant exclusion of a single narrow high-frequency cluster

**Status:** a new local-amplitude bound for an actual near-one zero packet in one primitive real quadratic character, using two moving logarithmic-derivative probes and the classical Heath–Brown low-zero counts. It is not a global spectral bound, and does not prove Goldbach. The proof is uniform for arbitrarily many positive-height roots within the stated width, and does not assume those roots have random gaps.

## 1. Main theorem

Let $X\to\infty$, $L=\log X$, and let $\chi$ be a primitive nonprincipal real quadratic character modulo $r\le2X^{1/4}$. For each selected nontrivial zero $\rho$ of $L(s,\chi)$ put
\[
 d=(1-\Re\rho)L,\quad g=(\Im\rho)L .
\]
Count multiplicity. Let $\mathcal P_X$ be any multiset of selected **positive-height** roots, $0<\Im\rho\le1$, contained in a single scaled-height interval
\[
 |g-G_X|\le W=35/2,\qquad G_X\to+\infty.
\]
Then uniformly for such selections,
\[
 2\sum_{\rho\in\mathcal P_X}e^{-d}\le\frac{124}{125}+o(1).       \tag{A11.1}
\]
Consequently the real coefficient from the corresponding conjugate-symmetric packet obeys
\[
 \left|2\sum_{\rho\in\mathcal P_X}e^{-d}\cos g\right|
 \le .992+o(1).
\]
The same upper bound holds for the complex envelope $|2\sum e^{-d+i(g-G_X)}|$. If no selected root has $d<2.78$, the coefficient bound improves to $2(81/50)(29/152)=2349/3800<.619$ (plus $o(1)$). The width is an upper bound on the *entire* scaled-height diameter of the positive-frequency cluster, not on the spacing of consecutive roots.

A specific consequence for the real single-character Fourier coefficient of A8 is that if the entire non-negligible portion consists of a single such cluster and its conjugate, with omitted coefficient $o(1)$ at $t=1$, then no exact saturation limit is possible. If there are other clusters, real roots, other characters, complex amplitude factors, or a nonvanishing omitted coefficient, (A11.1) does not exclude saturation of their combined sum. A real exceptional root is **not** included in $\mathcal P_X$.

## 2. Uniform moving R2 constraints and classical input

For $a>0$ fixed and either moving center $b=G_X+c$ with $c$ fixed, define the retained sum
\[
 R(a,b)=\sum_{\rho}\frac{a+d}{(a+d)^2+(b-g)^2}.
\]
It satisfies
\[
 R(a,b)\le\frac{3}{4a}+\frac{a}{4(a^2+4b^2)}+\frac18+o(1)
       =\frac{3}{4a}+\frac18+o(1).                         \tag{A11.2}
\]
Here it suffices to sum over the positive-height packet; dropping other zeros decreases the left side. This is a moving-center extension of A8's R2, not an assumption about arbitrary translated spectra.

For clarity, if the packet is empty (A11.1) is trivial. Otherwise $|G_X|/L\le1+W/L$, so physical shifts $\tau=b/L$ are bounded, including the gamma factors and principal log-derivative error below. Apply $3+4\cos\theta+\cos(2\theta)=2(1+\cos\theta)^2\ge0$ termwise in the absolutely convergent Euler sums at $\sigma=1+a/L$. In normalized units,
\[
 0\le-\frac3L\,\frac{\zeta'}{\zeta}(\sigma)
       -\frac4L\Re\frac{L'}L(\sigma+i\tau,\chi)
       -\frac1L\Re\frac{L'}L(\sigma+2i\tau,\chi^2).
\]
(Here $L'/L$ denotes a log derivative of the function, not the number $L=\log X$.) The even-power character is the principal character modulo $r$. The pole-subtracted $\zeta'/\zeta$ is bounded on a fixed compact neighborhood of these points in the half-plane $\Re s\ge1$, by the usual nonvanishing of zeta on the one-line. Removing the Euler factors at primes dividing $r$ adds an error bounded by $\sum_{p\mid r}\log p/(p-1)=O(1+(\log\log(3r))^2)$: split the sum at $p=\log(3r)$ and bound the small-prime part even by the sum over all integers. This is $o(L)$. The principal polar contributions after division by $L$ are $1/a$ and $a/(a^2+4b^2)$. The real completed logarithmic-derivative identity for the primitive nonprincipal character, with the gamma term bounded on the same compact physical range, gives
\[
 -L^{-1}\Re L'/L(\sigma+i\tau,\chi)
 =\frac{\log r}{2L}-\sum_\rho\frac{a+d}{(a+d)^2+(b-g)^2}+o(1).
\]
All terms in the sum are nonnegative. Substitution and $\log r/(2L)\le1/8+o(1)$ prove (A11.2). No uniformity for unbounded physical heights is asserted.

For sufficiently large $r$, Theorems 1 and 2 of D.R. Heath-Brown (1992) give respectively at most one zero (real and simple) and at most two zeros counted with multiplicity of the product of the L-functions at one common modulus $r$, in the two regions
\[
 (1-\Re\rho)\log r\le0.348,\quad
 (1-\Re\rho)\log r\le0.696,\qquad |\Im\rho|\le1.
\]
See [author manuscript, pp. 3–4, Theorems 1 and 2](https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12#page=4); published DOI [10.1112/plms/s3-64.2.265](https://doi.org/10.1112/plms/s3-64.2.265). These are used as published theorems; no new proof of them is claimed. Do not confuse the count of roots in Theorem 2 with the count of characters appearing in its Theorem 5.

Since $r\le2X^{1/4}$, the strict safe thresholds
\[
 d_0=139/100=1.39,\qquad d_1=139/50=2.78
\]
give $(d_0/L)\log r<0.348$, $(d_1/L)\log r<0.696$ eventually. Every selected nonreal root has $d\ge d_0$, and at most one **positive** root counted with multiplicity has $d<d_1$: its negative conjugate would use the second slot. This applies even if a real exceptional root is present, since that root is outside the selected positive block. If $r$ stays among finitely many bounded moduli, their L-functions have only finitely many zeros in the compact region near $\Re s=1,|\Im s|\le1$ and no zeros on the one-line, so for large $X$ no selected root can have $d<d_1$. This covers all sufficiently large $X$: fix the minimum large modulus for Heath-Brown, then apply the fixed finite-modulus argument to the remaining moduli.

## 3. Exact two-probe certificate

Fix
\[
 a=57/5,\quad c=13,\quad W=35/2,\quad B=3/(4a)+1/8=29/152.
\]
For $x=a+d$ and $z=g-G_X$ set
\[
 K(x,z)=\frac12\left(\frac{x}{x^2+(z-c)^2}
                       +\frac{x}{x^2+(z+c)^2}\right)>0 .
\]
Averaging (A11.2) at centers $G_X-c,G_X+c$ gives $\sum_{\mathcal P_X}K(a+d,z)\le B+o(1)$.

**Endpoint lemma.** For each $x>0$ and $|z|\le W$, the minimum of $K(x,z)$ is at $z=0$ or $|z|=W$. Indeed put $A=x^2+c^2,y=z^2$. Then
\[
 K=x(A+y)/((A+y)^2-4c^2y).
\]
The denominator is a product of the two positive quadratic denominators. The sign of the derivative in $y$ is the sign of $4c^2A-(A+y)^2$, which decreases strictly. Therefore there is no interior strict minimum on $0\le y\le W^2$.

For the high-$d$ region $d\ge d_1$, let $H=81/50$. The following exact endpoint inequalities (verified in the companion program) hold:
\[
 e^{-d_1}<6204/100000<H\min(K(a+d_1,0),K(a+d_1,W)).
\]
For each summand $f=x/(x^2+v^2)$, elementary differentiation gives $|\partial_x f|\le f/x$ and $|\partial_x f|\le1/x^2$. Both bounds also hold for the average $K$. Thus
\[
 \frac{\partial}{\partial d}\log\frac{e^{-d}}{K(a+d,z)}
 \le-1+\frac1{a+d}<0 ,
\]
so for the entire unbounded strip $d\ge d_1,\ |z|\le W$ one has $e^{-d}\le H K(a+d,z)$.

For the low strip $d_0\le d<d_1$, use the defect $F(d,z)=e^{-d}-HK(a+d,z)$. It is strictly decreasing in $d$ since
\[
 \partial_d F\le -e^{-d_1}+H/(a+d_0)^2<0.
\]
Here $e^{-d_1}>31/500>H/(a+d_0)^2$ by the exact rational bounds. The endpoint lemma and two more rational checks imply
\[
 e^{-d_0}<E_0=2491/10000,\qquad
 \min_{|z|\le W}K(a+d_0,z)>M_0=769/20000 .
\]
Hence $e^{-d}\le H K(a+d,z)+E_0-HM_0$ on the low strip. There are either zero or one low roots. Summing the two inequalities gives
\[
 2\sum_{\mathcal P_X}e^{-d}
 \le 2\max\{HB, E_0+H(B-M_0)\}+o(1)
 <124/125+o(1).
\]
Every comparison uses fixed rational constants and Taylor bounds on two real exponentials. The proof covers all heights and all $d$ in the specified strip, not just sampled values. The companion script verifies the constants and also performs an exact rational grid regression of the endpoint lemma; the calculus argument, not the sampled regression, is what certifies the continuum.

## 4. Difference-frequency envelopes and independent carriers

Consider a fixed finite symmetric positive packet, grouped into finitely many positive-frequency clusters with negative conjugates. Suppose
\[
 g_{j,n}=G_{\ell,n}+\delta_{\ell j}+o(1)
\]
for indices $j$ in cluster $\ell$, real bounded relative offsets, with $G_{\ell,n}\to+\infty$, and finite limiting positive amplitudes and decays. The real coefficient is, up to locally uniform $o(1)$,
\[
 C_n(t)=\Re\sum_\ell e^{itG_{\ell,n}} Q_\ell(t),
 \qquad Q_\ell(t)=\sum_j w_{\ell j}e^{-d_{\ell j}t+i\delta_{\ell j}t}.
\]
Here $w_{\ell j}$ already includes the pair multiplicity, e.g. $w=2$ for a simple positive root. The triangle bound of §1 is specific to actual unit root multiplicities in the positive half. The following geometric statement instead allows arbitrary fixed positive weights.

Suppose the carriers are independent in the precise sense that $|k\cdot G_n|\to\infty$ for every nonzero integer vector on the carrier index set. A10's shrinking-window Fourier-moment proof then gives full-torus Haar probability at any fixed interior time. Hence if $\sup|C_n|\le1+o(1)$ uniformly on an open interval $U$, then
\[
 S(t):=\sum_\ell |Q_\ell(t)|\le1\quad(t\in U).
\]
Indeed the full torus includes phases aligning all the terms with the positive real axis; any strict excess at that point would persist on a relatively open set of positive Haar measure. If $1\in U$ and $|C_n(1)|\to1$, then $S(1)=1$ by the triangle inequality.

Write $A_j(t)=w_{\ell j}e^{-d_{\ell j}t}$ within a cluster. Its squared envelope satisfies
\[
 |Q_\ell(t)|^2=\sum_{i,j}A_i(t)A_j(t)\cos(t(\delta_i-\delta_j)),
\]
\[
 (|Q_\ell|^2)'=-\sum_{i,j}A_iA_j\big[(d_i+d_j)\cos(t(\delta_i-\delta_j))
 +(\delta_i-\delta_j)\sin(t(\delta_i-\delta_j))\big].
\]
If all $d_j\ge d_0>0$, the cluster's offset diameter is at most $\pi/2$, and $0<t\le1$, then both trigonometric factors multiplied by their respective coefficients are nonnegative. More precisely $(|Q_\ell|^2)'\le-2d_0|Q_\ell|^2$. Integration yields $|Q_\ell(1)|\le e^{-d_0(1-t_0)}|Q_\ell(t_0)|$ for $0<t_0<1$. If every cluster has that width and independent carriers and $t_0,1\in U$, then
\[
 S(1)\le e^{-d_0(1-t_0)}S(t_0)\le e^{-d_0(1-t_0)}<1 .
\]
This contradicts saturation. The independence assumption is essential: bounded relations among different carriers prevent replacing the coset maximum by the unrestricted sum of envelope magnitudes. No unproved claim of such independence for actual ordinates is made.

## 5. Unconditional geometric alternative at narrow physical offsets

A quantitative variant of the last alternative avoids independent-carrier assumptions. Suppose a finite positive cosine packet satisfies $d_j\ge1.39$, $|C(1)|\ge .99$, and $C(t)\le1.01$ on $I=[1/2,3/4]$. Partition its positive frequencies into $m$ clusters with arbitrary centers $G_\ell$ and offsets $|g_j-G_\ell|\le3/4$. This is a hypothesis of scaled diameter at most $1.5$ in each cluster, not $35$.

If every $tG_\ell$ lies within $\rho=1/8$ of $0\bmod2\pi$ at some $t\in I$, then each full phase is within $b(3/4)+\rho=11/16$ of zero, where $b=3/4$. The total positive amplitude at this $t$ is at least $.99\exp(1.39/4)$. Consequently
\[
 C(t)\ge .99e^{139/400}\cos(11/16)
 \ge .99(1+139/400+(139/400)^2/2)(391/512)>1.01,
\]
a contradiction. Thus on the **carrier torus** (dimension $m$, not the total number of roots) the same product Fourier kernel from A10 obeys its pointwise strict deficit with $q=(1+\cos(1/8))/2$.

In particular A10's even convolution window can be applied to the vector of centers $G$, with midpoint $s=5/8$, halfwidth $h=1/8$, integer radius $K$ chosen by $q^K\le[2(2K+1)^m]^{-1}$, and
\[
 \Delta=\beta_K^m-q^K,\quad D=\Delta/(1-\beta_K^m).
\]
If $D>1$ the assumptions already contradict the averaged inequality. Otherwise some $0\ne k\in\mathbb Z^m$, $|k_\ell|\le K$, has
\[
 \frac{\arccos(-D)}s\le|k\cdot G|
 \le\frac e h(2+\log(1/D)).
\]
In a sequence of these packets with fixed $m$ and all centers tending to positive infinity, at least two distinct centers must enter a mixed-sign short relation that stays uniformly away from zero. Passing to a subsequence yields a genuinely nonzero limiting drift. This statement uses only the finite-packet hypotheses; it does not assert exclusion of such a relation for actual roots.

This offers a conceptual separation of the remaining arithmetic possibilities: either one or more clusters are not internally narrow, or finite rank inter-cluster beat relations are necessary. For the fully independent limiting carrier model, §4 excludes all clusters of width at most $\pi/2$; for **one** actual cluster under the moving R2 and low-root-count conditions, §1 excludes the much larger width 35 with any internal phase pattern. The three scope conditions must not be merged into a false statement about arbitrary spectra.

## 6. Verification and missing step

Run **node verify.mjs** with BigInt support. All pass/fail conditions are exact integer comparisons of rationals, including Taylor enclosures and the narrow-cluster gap. The test ran 720 checks successfully. There is no Lean claim; the earlier cloud environment did not have Lean installed. The arithmetic bounds in §2 use the cited classical analytic identities and theorems, not formalizations of them.

A9's artificial many-cluster counterexample is not contradicted: it has arbitrarily many widely separated offsets and is not concentrated in one narrow interval. Even though the new estimate is an actual statement about a selected near-one cluster, omitted spectral mass and multiple clusters can still carry saturation. The open task is to control the contributions from all such clusters together, or exploit actual inter-cluster relations; no pointwise Goldbach lower bound follows from this local estimate.

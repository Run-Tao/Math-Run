# A47. A true constant-scale signed low-rank coupling, and a cofactor-prime detector identity

**Status.** We convert the unconditional F19 adjacent-rank (3 or 4) count into a strictly positive **mixed signed cofactor ramp** of constant \(N\mathfrak S(N)\) scale on genuine polynomial-factor samples. No choice of which rank occurs is needed. We also derive a related exact combination that annihilates *all* odd composite cofactors and isolates the prime cofactor up to a controlled even-layer near-center difference. On a polynomially rough cofactor support, this difference admits a quadratic small-marker wall bound. The positive mixed functional is proved on the specified F19 good rank window, not silently extended to all rough objects; the full signed moment and genuine prime cofactor lower remain open.

## 1. Notation and exact two-marker algebra

For squarefree \(P=N-n=rsT\) with two distinct polynomial prime markers \(r,s\), write
\[
 a=\log r,\quad b=\log s,\quad R=\log P,\quad c=R/2,\quad
 u=c-a-b,\quad B=\log T=R-a-b .
\]
Use the unequal tiny marker bands of F19,
\[
    N^{.0010}<r\le N^{.0011},\qquad
    N^{.0030}<s\le N^{.0031}.
\]
In particular \(0<a<b\) and \(u>0\) on central or \(P\ge N/L^{4}\) samples for large \(N\). Put \(F_t(M)=\sum_{d|M}\mu(d)(t-\log d)_+\) as in A43. Define three genuinely signed conditional cofactor entries, all on this **same** two-marked object:
\[
 V_r=\mu(P/r)F_{c-a}(P/r),\qquad
 V_s=\mu(P/s)F_{c-b}(P/s),\qquad
 V_{rs}=\mu(T)F_u(T),\qquad U_{rs}=F_u(T).
\]
The single-marker entries here are conditioned additionally on the presence of the other designated polynomial marker, not unrestricted global sums. Since \(T\perp rs\) and \(P\) is squarefree, exact divisor splitting on \(s\) or \(r\) gives
\[
 \boxed{\quad
 V_r=-\mu(T)[F_{u+b}(T)-F_u(T)],\qquad
 V_s=-\mu(T)[F_{u+a}(T)-F_u(T)],\quad
 V_{rs}=\mu(T)F_u(T).
 \quad}\tag{47.1}
\]
All thresholds are actual logarithms, no replacement by \(L\) is made in the identities. For a squarefree \(T\) of at least two factors the affine alternating sum vanishes, and complementing subsets gives
\[
 F_{B-t}(T)=\mu(T)F_t(T),\qquad
 B-(u+a)=u+b .
 \tag{47.2}
\]
If \(T\) is prime instead, then on thresholds below \(B\) its ramp is exactly the threshold. We keep this exception separate.

## 2. Selected F19 adjacent-rank samples: positive signed mixture on either rank

Define
\[
          \mathcal H=V_r+V_s+\frac1{150}V_{rs}. \tag{47.3}
\]
Take F19's genuine good objects: \(rs\) are the two distinct specified small polynomial markers, \(P\) squarefree and a unit, and the remainder \(T\) is either a prime \(>N^{.094}\) or the product of two distinct primes each \(>N^{.094}\), with \(P\ge N/L^4\). Thus every good \(P\) has rank 3 or 4, and the designated tuple is unique. We prove
\[
          \boxed{\mathcal H>.0006\,L\quad\text{on every such object for large }N.}\tag{47.4}
\]
There is no assumption which adjacent rank carries the mass.

**Case 1: \(T=q\) prime.** Its size exceeds \(N^{.9958}/L^4\), so \(u+b,u+a,u<B\), all positive. Thus \(V_r=b\), \(V_s=a\), \(V_{rs}=-u\). Hence
\[
 \mathcal H=a+b-u/150
       \ge (.004-.5/150)L >.00066L.
\]
The prime exception in (47.2) is respected.

**Case 2: \(T=pq\), \(p<q\), with \(q>\sqrt P=e^c\).** Write \(d=\log p\), \(e=\log q\). Then \(d=B-e<u=c-a-b\), and all thresholds \(u,u+a,u+b\) lie in \([d,e]\): the uppermost is \(c-a<c<e\). The two-factor ramp is constant \(d\) on this plateau. Thus \(V_r=V_s=0,V_{rs}=d\), and
\[
 \mathcal H=d/150 \ge .094 L/150>.000626 L.
\]
This is the same large-factor geometry as A45/A46, but the second marked entry \(V_{rs}\) is now favorable even when both single-marker entries are exactly silent.

**Case 3: \(T=pq\), \(p<q\le\sqrt P\).** Then \(d=B-e\ge B-c=u\), and \(e\ge d\); hence \(F_u(pq)=u\). For \(0\le t\le B=d+e\) the exact two-factor tent is
\[
       F_t(pq)=\min(t,d,B-t).
\]
At \(t=u+b=c-a\), \(B-t=c-b=u+a\); at \(t=u+a=c-b\), \(B-t=c-a=u+b\). Both thresholds, both complements and \(d\) are at least \(u\), and each minimum is at most \(u+a\) since \(a<b\). Therefore \(u\le F_{u+b},F_{u+a}\le u+a\), so by (47.1)
\(V_r,V_s\in[-a,0]\), and \(V_{rs}=u\). On the sample \(R=L+O(\log L)\); in particular \(u\ge(.4958-o(1))L\) and \(2a\le.0022 L\). Hence
\[
 \mathcal H\ge -2a+u/150\ge(-.0022+.4958/150-o(1))L>.00110L
\]
for sufficiently large \(N\). The equality boundary \(q=\sqrt P\) fits this case. Cases 1–3 prove (47.4) uniformly.

F19's actual Chen weighted lower gives raw first-prime log mass of this good sample at least
\[
  .007 X,\quad
  X=\frac{N\mathfrak S(N)H_rH_s}{.094\,L},\quad
  H_r=\log(11/10)\ge1/11,\quad H_s=\log(31/30)\ge1/31.
\]
This is its pre-deduplication true lower, with unique tuple on the good sample, not an asymptotic count in an arbitrary marker residue. Consequently the exact signed entries evaluated on the same genuine rank-window objects satisfy the strictly positive **constant natural-scale lower**
\[
  \boxed{\quad
   \sum_{n\ {\rm true\ prime},\ P\ {\rm F19\ good}}
          \log n\ \mathcal H(P;r,s)
       \ge 10^{-7}N\mathfrak S(N)
         \qquad\text{for every sufficiently large even }N .
   \quad}\tag{47.5}
\]
Indeed \(.0006\cdot .007/(.094\cdot11\cdot31)>10^{-7}\). This is not a positivity conclusion from nonnegative unsiged moment data alone: the functional is a linear combination of three signed Möbius cofactor ramps and the pointwise algebra on the two actual possible ranks proves the sign. The markers are genuinely fixed positive powers, all remaining prime factors large polynomial powers, and the margin does not vanish as \(N\) grows. The constant is deliberately conservative.

### A phase-Gram form on a fixed central interval

F19's lower argument can be restricted to any fixed central interval \(I\subset[c_0N,(1-c_0)N]\) of positive relative length, with the same coefficient .007 and \(X\) replaced by \(|I|S H_rH_s/(.094 L)\). Indeed both ordinary BV lower and upper linear sieve terms (one tuple, and tuple plus medium factor) use maximal prime progressions on \(I\); their main \(N/\phi(d_0)\) becomes \(|I|/\phi(d_0)\) with unchanged fixed sieve functions and aggregate log error. The switched bad triple upper uses D9's actual positive compact boxes as in F19 §3; imposing the central radial interval for \(P=N-n\) changes the ordinary continuous radial mass \(N\) to \(|I|+o(N)\), by keeping full boxes meeting this interval and enlarging its endpoints by relative \(O(k\rho)\) (fixed compact ranks and \(\rho\to0\)). The same unconditional uniform bound holds and its \(o(N)\) cost is \(o(|I|)\) since \(I\) is macroscopic. All discarded proper powers/nonunits/squares remain negligible with the same multiplicity bounds. Thus (47.5) holds on this interval with \(N\) replaced by \(|I|\).

Choose A40/A41's exact phase ensemble, prime sequence \(P_0(n)=(\log n)1_{n\text{ prime}}\) on unit \(n<N\). Let \(B_{\mathcal H}(m)\) be \(\mathcal H(m;r,s)\) if \(m\) is a good cofactor target of the stipulated squarefree marker and residual-rank conditions, \(m=N-n\) in the central window, and zero otherwise. This is defined from the integer's factorization and marker tuple, not using the reflected primality of \(n\). It is composite-supported and nonnegative by (47.4). The exact matching Gram (41.1) of every character gives
\[
  \langle V_\chi(P_0),V_\chi(B_{\mathcal H})\rangle
       =\frac1{2N}\sum_{n+m=N}\log n\,
          1_{n\text{ prime},(n,N)=1} B_{\mathcal H}(m)
                       W(n/N,m/N)\ \gg_I\ \mathfrak S(N),
\]
since \(W\) has a fixed positive minimum on the central subarc of its target line. This is a real strict positive constant-order *mixed* spectral entry using signed polynomial cofactor ramps, not the true prime/prime excess or full unconditional inverse-sieve moment. Its validity is arithmetic and independent of \(\chi\); no FE for arbitrary \(B_{\mathcal H}\) is invoked.

## 3. A complementary exact detector for a prime remaining cofactor

With the same marker definitions define instead
\[
       \mathcal K=V_r+V_s-V_{rs}+U_{rs}. \tag{47.6}
\]
For every squarefree unit marked \(P=rsT\) in the macroscopic radial range, with \(T>1\), this satisfies the pointwise identity
\[
 \boxed{\quad
  \mathcal K=
    \begin{cases}
       \log T,&T\ {\rm prime},\\
       0,&\omega(T)\ge3\ {\rm odd},\\
       2[F_u(T)-F_{u+a}(T)],&\omega(T)\ge2\ {\rm even}.
    \end{cases}
 \quad}\tag{47.7}
\]
To verify it, if \(T\) is prime then \(V_r+V_s=a+b\) and \(-V_{rs}+U_{rs}=2u\), summing to \(a+b+2u=R-a-b=B\). For the odd composite case, (47.2) makes \(F_{u+a}+F_{u+b}=0\), so \(V_r+V_s=-2F_u\), exactly canceled by the remaining \(2F_u\). For the even case \(F_{u+a}=F_{u+b}\) and \(-V_{rs}+U_{rs}=0\), giving the displayed result.

This is not just a near-half largest-factor sign identity. It is valid on all cofactor shapes and all ranks for fixed small polynomial markers, with unknown even-cofactor correction given as a **small threshold difference** that can be bounded genuinely using A43/D11. It eliminates *all* odd composite cofactor orders, without assuming cancellation between the actual parity layers.

For arbitrary fixed tiny disjoint marker exponent boxes \([\alpha_i,\beta_i]\), \(\beta_1<\alpha_2,\ B_0=\beta_1+\beta_2<\eta_0\) with fixed \(\eta_0<1/8\), place the sample in a fixed macroscopic radial interval and assume subpower roughness of \(P\) as in A43/A44. Let their harmonic sizes be \(H_i=\log(\beta_i/\alpha_i)\). Then the true absolute sum of the even correction in (47.7), with any further selector of modulus at most one, is bounded by
\[
 \ll N S H_1H_2\,\beta_1^{1/16}+o(NS).
 \tag{47.8}
\]
Here all marker exponents are fixed before \(N\to\infty\); if they are subsequently taken small with fixed harmonic ratios, the leading constant can be kept independent of the exponents. To see this, apply A43 §3's actual D9 box transfer to the cofactor threshold difference, condition inside the positive continuous integral on the fixed marker logs \(a,b\) and cofactor radius \(B=\log T\asymp L\), and use D11's angular Hölder bound at \(u/B,(u+a)/B\) with difference \(a/B\ll\beta_1\). Both angles lie in a single fixed compact interior interval because \(B_0<1/8\). The cofactor degree cancels its radial denominator; outer marker log measures integrate to \(H_1H_2+o(1)\), remaining radius integral \(O(N)\). The arithmetic cell errors may depend on the fixed marker bands; they tend to zero first, so no uniform increasing-dimensional estimate is asserted. The positive bound allows even-only restriction and any additional rough/unmarked selector. Equivalently the full true sum of \(\mathcal K\) on such a sample equals the true cofactor-prime weight \(\sum\Lambda(n)\log T\,1_{T\ {\rm prime}}\) plus the controlled signed difference error. A43 evaluates \(U_{rs}\)'s unrestricted rough conditional part, but does not evaluate the three \(V\)'s; this approximate detector relation is not a lower bound on cofactor primes.

### Stronger quadratic correction bound on polynomially rough cofactors

On any sample with all remaining primes of \(T\) at least \(N^\gamma\) for a fixed \(\gamma>0\) (for example the F19 rough remainder before selecting its one/two ranks), the even correction can be bounded more sharply. Allow all genuine cofactor ranks on this support, \(j=\omega(T)\le1/\gamma\). For even \(j\), \(F_t(T)\) is symmetric about the midpoint \(B/2\) by (47.2). The two thresholds \(u,u+a\) lie within the symmetric window \([u,c]\) of half-width \((a+b)/2\) around \(B/2\). If no subset logarithm of \(T\) lies in this window, the ramp is affine there (all pieces have breakpoints at subset logarithms). Symmetry forces it constant on that affine window. Thus **a nonzero even correction requires a subset-sum wall within this small marker window**. On all objects \(|F_{u+a}-F_u|\le 2^j a\) by Lipschitzness.

In normalized cofactor angular variables \(x_i\), all \(x_i\ge\gamma\) because \(B\le L\). There are only finitely many \(j\le1/\gamma\); each proper nonempty subset gives the slab
\[
 \left|\sum_{i\in J}x_i-\tfrac12\right|
         \le(a+b)/(2B) \ll \beta_1+\beta_2 .
\]
Its Lebesgue simplex measure is \(O_j(\beta_1+\beta_2)\): select one index in the subset and one outside it as the dependent coordinate, so the varying subset sum contains a chosen independent coordinate with derivative one. The density on this compact region is bounded by \(\gamma^{-j}\). Sum the at most \(2^j\) slabs. Combined with the normalized ramp difference amplitude \(O(2^j\beta_1)\), the positive cofactor-angle integral is at most \(C_\gamma\beta_1(\beta_1+\beta_2)\). On the true central sample use D9's same positive compact box upper proof (D15's later upper constant is not needed) after conditioning on marker logs and cofactor radius as above; \(j\) finitely bounded here, cell-enlarged slab boundaries have negligible measure. This proves the quadratically small absolute contamination bound
\[
 \boxed{\quad
 \sum_{\substack{\text{true marked sample}\\ T\text{ polynomially rough},\ \omega(T)\text{ even}}}
   \Lambda(n)\,\big|2(F_u(T)-F_{u+a}(T))\big|
 \ll_\gamma
    N S H_1H_2\,\beta_1(\beta_1+\beta_2)+o(NS).
 \quad}\tag{47.9}
\]
Again the leading coefficient may depend on \(\gamma\) and fixed central ratio, but not on tiny marker exponents if their ratios and a small absolute upper bound are fixed; the \(N\)-threshold may depend on them. The unsigned conditional main on a polynomial-rough \(T\) sample is **not** supplied by A43's subpower-rough theorem, so do not use (47.9) with such an unproved positive main.

This is a second, independent coupling: \(\mathcal K\) probes exactly the desired prime remainder apart from a genuine small-wall correction, eliminating all odd-composite cofactor ranks and vanishing on even cofactors whose symmetric near-center interval has no wall. It can guide future signed estimates beyond mere rough parity headcounts. It does not turn F19's adjacent-rank lower into a prime-cofactor lower: for example the F19 semiprime \(T\) branch with largest factor \(>\sqrt P\) has \(F_{u+a}=F_u\), so \(\mathcal K=0\) there.

## 4. Scope and the actual next target

The F19 adjacent-rank lower plus the explicit algebra proves the strict signed lower (47.5) **on its selected good rank sample**. We have not controlled negative terms of the same mixture over all unrestricted cofactor orders. Indeed for odd composite \(T\), (47.2) and (47.1) give
\(\mathcal H=-(2+1/150)F_u(T)\), which can be negative; even composite higher ranks can also give a negative term. Thus positive selected lower is not a lower for the full sum. Both A45's signed parity obstacle and the F12 altered large-marker configurations remain untouched by this tiny-marker selected sample. The quantitative detector (47.7)–(47.9) identifies a different useful target: control of the full **three signed cofactor entries** \(V_r,V_s,V_{rs}\) at the same conditional polynomial scale, or of their specific combination after \(U_{rs}\) is known, could estimate genuine prime remainder mass without high-rank sign ambiguities. None of B47/B48 at subpower roughness, or F19's adjacent-rank count, provides that full signed estimate.

## Finite verification

The companion checker uses integer surrogate log coordinates (ramps scaled by two), verifies exact divisor split and parity reflection, checks the selected adjacent-rank sign inequalities, and exhaustively tests the cofactor detector and the near-center wall implication on finite tuples. This is algebra verification, not formalization of the D9/D11 analytic estimates or F19 sieve theorem.

Actual V8 execution: `PASS exact A47 checks: 159555 case counts 121,35498,197`.

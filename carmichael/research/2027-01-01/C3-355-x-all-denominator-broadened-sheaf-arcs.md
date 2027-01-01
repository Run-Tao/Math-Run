# Four-variable Kloosterman-sheaf completion and broadened arcs at all denominators

January 1, 2027. This strengthens the independently checked narrow rational-arc theorem by completing the difference of the two a-labels as well as both carrier variables. It proves square-root cancellation in the resulting four-dimensional complete modular sum, uniformly at squarefree good moduli. In particular this yields strict saving throughout the live adjacent regime at the full natural width \(1/(BH^2)\), not just the narrower width \(\rho^{2/3}/(BH^2)\). It does not estimate the unrestricted minor-arc complement.

## 1. Exact setup and modular statement

Write \(H=A^2K/B,\ P\asymp HC_0,\ C_0=R/B,\ \rho=A/B\), \(1\lesssim C_0\lesssim\rho^{-1/3}\), and \(\mathcal L=AKH\). Retain exactly the smooth weights and determinant representation in the earlier quartic-Weil note:
\[
d=a-a',\quad D=1+ka^2,\quad D'=1+k'(a-d)^2,\quad
z=Dh'-D'h-dhh'.
\]
The discrete-discrete energy is
\[
 \sum_{a,a',k,k',h,h'} \alpha\overline{\alpha'}
 \frac{hh'}P\int W(t hh'/P)e(tz)\,dt.
\]
Fix a reduced rational \(p/q\) with \(p\ne0\), \(H/C_0\lesssim q\lesssim H\), \(|p|\lesssim q C_0/H\), and take \(|t-p/q|\le c\eta_0/(BH^2)\), \(0<\eta_0\le1\). Require \(q\) squarefree with \((q,30)=1\) and \((kk',q)=1\). Inside the discrete sum on each such arc retain \((d,q)=1\), now as a modular mask in a completed variable, not an outer restriction. No other nonsmooth mask in completed variables is allowed.

For arbitrary residues \(u,\ell,v,w\) put
\[
 \mathcal U_q(u,\ell,v,w)=
 \sum_{\substack{a,d,h,h'\bmod q\\ (d,q)=1}}
 e_q\{p z+ua+\ell d+v h+w h'\}.
\]
Then uniformly
\[
 \boxed{|\mathcal U_q(u,\ell,v,w)|\ll_\epsilon X^\epsilon q^2.}\tag{1}
\]
Here \(p,k,k'\) are units modulo \(q\). The power \(q^2\) is the square-root size of the four-dimensional complete sum. No assumption of random phases occurs.

## 2. Prime-modulus proof, including degeneracies

It suffices by CRT to a prime \(s\ge7\) dividing \(q\), with the additive character possibly multiplied by a unit. Keep \(p,u,\ell,v,w\) as the corresponding finite-field coefficients (in particular \(pkk'\ne0\)). Denote the nontrivial additive character by \(\psi\). Summing \(h'\) exactly imposes
\[
 dh=F(a),\quad F(a)=1+ka^2+w/p
\]
and produces a factor \(s\). The branch \(h=0\) therefore has \(F(a)=0\), at most two \(a\)'s, and \(d\) any nonzero field element. Its full magnitude is at most \(2s(s-1)\). In the other branch \(h\ne0\), the unit condition on \(d\) is equivalent to \(F(a)\ne0\), and \(d=F(a)/h\). The remaining exponent is exactly
\[
 A_*(a)h+B_*(a)/h+R_*(a),\qquad
 A_*=v-p-pk'a^2,\quad
 B_*=F(\ell-pk'F),\quad R_*=ua+2pk'aF.
\]
Indeed, expanding \((a-d)^2h\) produces the two last terms \(2pk'aF-pk'F^2/h\) and \(\ell d=\ell F/h\).

The degrees of \(A_*, B_*, R_*\) are respectively \(2,4,\le3\); the first two leading coefficients are nonzero. Let \(C(a)=A_*(a)B_*(a)\). It has degree exactly six, with leading coefficient \(p^2 k'^2 k^2\ne0\). Hence its derivative is a nonzero polynomial in characteristic \(s\ge7\), so the finite polynomial map \(C:\mathbb A^1\longrightarrow\mathbb A^1\) is separable. There are at most six roots of \(C\), and every root of \(F\) is one of them. At exceptional \(a\) with \(C(a)=0,\ F(a)\ne0\), bound the inner \(h\)-sum trivially by \(s-1\), giving \(O(s^2)\) after the first factor \(s\). At \(C(a)\ne0\), change the multiplicative variable to \(j=A_*(a)h\), obtaining the usual unnormalized Kloosterman sum
\[
 K_\psi(C(a))=\sum_{j\in\mathbb F_s^\times}\psi(j+C(a)/j).
\]
It remains to show
\[
 \left|\sum_{a:C(a)\ne0}\psi(R_*(a))K_\psi(C(a))\right|\ll s
 \tag{2}
\]
uniformly in all coefficients, including coefficients making \(C\) have multiple roots.

### Sheaf proof of (2)

We use the classical rank-two Kloosterman sheaf and Deligne's theorem on weights, rather than a heuristic about Kloosterman values. For precise standard inputs see N. M. Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, Annals of Mathematics Studies 116, Princeton University Press (1988), §§4.1 and 11.1, author-hosted text https://web.math.princeton.edu/~nmk/Katz-GKM.pdf. Its rank-two Kloosterman sheaf \(\mathcal K\) is lisse on \(\mathbb G_m\), punctually pure of weight one, has trace \(-K_\psi(y)\) with the conventional sign, has tame ramification at zero and Swan conductor one at infinity, and geometric monodromy group \(\mathrm{Sp}_2=\mathrm{SL}_2\). The overall sign does not matter here. A primary geometric statement of these properties is also given in Heinloth–Ngô–Yun, *Kloosterman sheaves for reductive groups*, introduction, §0 (authors' PDF https://math.uchicago.edu/~ngo/Kloosterman.pdf).

Put \(U=\mathbb A^1\setminus C^{-1}(0)\) and consider on \(U\) the rank-two sheaf
\[
 \mathcal F=C^*\mathcal K\otimes \mathcal L_{\psi(R_*)},
\]
where the second factor is the rank-one Artin–Schreier sheaf associated to the polynomial \(R_*\). Its trace is \(-\psi(R_*(a))K_\psi(C(a))\) and it is pure of weight one.

Here is why no degenerate coefficient exception can make the sheaf constant or geometrically reducible. Delete zero and the finitely many branch values of \(C\) from the target and delete their preimages from the source. The resulting source is a connected open subset of the affine line over \(\overline{\mathbb F}_s\), and the finite separable map there is finite étale of degree six. Its fundamental group maps to a finite-index subgroup of the geometric fundamental group of the target open set. On the latter the Kloosterman representation still has Zariski closure \(\mathrm{SL}_2\), because restricting to an open subset induces a surjection onto the fundamental group of \(\mathbb G_m\). A finite-index subgroup of a Zariski-dense subgroup of the connected group \(\mathrm{SL}_2\) is still Zariski dense in \(\mathrm{SL}_2\). Consequently the pulled-back rank-two representation is geometrically irreducible on this smaller source and hence also on \(U\). Tensoring with a rank-one representation preserves irreducibility (invariant subspaces are unchanged). In particular \(\mathcal F\) has no trivial geometric quotient. This argument uses nonconstant separability, not distinctness of the roots of \(C\).

The compactly supported cohomology dimensions are uniformly bounded. There are at most six finite missing geometric points; their inertia is tame because the Kloosterman sheaf is tame at zero and pullback preserves tameness for this map. At infinity the polynomial map has ramification index six, prime to \(s\), so the two Kloosterman slopes are multiplied by six under tame restriction. In particular the pullback there has Swan conductor six. The Artin–Schreier rank-one factor has no finite singularities, and slope at infinity at most \(\deg R_*\le3\), including a constant/zero polynomial. On tensoring, the maximal break is at most the maximum of the maximal breaks of the factors (one can see this by restricting the upper-numbered inertia group above both breaks). Bounding the maximal break of the pullback by its Swan conductor six gives \(\operatorname{Swan}_\infty(\mathcal F)\le 2\max(6,3)=12\). These local bounds also apply if some points of \(C^{-1}(0)\) have multiplicity greater than one; their ramification indices are at most six and still tame.

The duality description of \(H_c^2(U_{\overline{\mathbb F}_s},\mathcal F)\) identifies it with the geometric coinvariants up to Tate twist, so it vanishes by irreducibility and rank two. \(H_c^0\) vanishes on the nonproper connected curve for a lisse sheaf. The Grothendieck–Ogg–Shafarevich Euler characteristic formula now bounds \(\dim H_c^1\) by an absolute constant: if \(m\le6\) is the number of removed finite geometric points, the Euler characteristic equals \(2(1-m)-\operatorname{Swan}_\infty(\mathcal F)\), and the other Swan terms vanish. Thus \(\dim H_c^1\le22\). By Deligne, *La conjecture de Weil II*, Publ. Math. IHÉS 52 (1980), Theorem 3.3.1, https://www.numdam.org/item/PMIHES_1980__52__137_0/, its Frobenius eigenvalues have weights at most \(1+1=2\), hence complex absolute value at most \(s\). The Grothendieck trace formula gives (2). This is an unconditional use of the finite-field Riemann hypothesis, uniformly in the polynomial coefficients.

After restoring the factor \(s\) from the \(h'\)-sum, (2) and both degenerate branches give \(O(s^2)\). Chinese remaindering factors the complete sum into these local sums (the local additive characters may be changed by units, which preserves all hypotheses), so the product of absolute constants is \(O_\epsilon(X^\epsilon)\). This proves (1).

## 3. Smooth completion and its strict adjacent saving

Write \(t=p/q+\beta\). The original two label weights as functions of \(a/A,d/A\) are still smooth, since \(a'=a-d\). The normalized derivatives of the polynomial \(z\) in \(a/A,d/A,h/H,h'/H\) are \(O(BH^2)\): here \(D,D'=O(A^2K)=O(BH)\) and \(A\lesssim B\). Therefore \(e(\beta z)\), \(W(t hh'/P)\), and the factor \(hh'/H^2\) can be folded into a smooth compactly supported normalized weight \(\Omega(a/A,d/A,h/H,h'/H)\) with bounded derivative norms independent of the arc (recall \(\eta_0\le1\)). The smooth factor from each \(k,k'\) is retained; only their unit masks remain external. The condition \((d,q)=1\) is exactly periodic and placed in the complete sum (1).

Poisson completion in all four variables gives the estimate
\[
\begin{split}
&\left|\sum_{a,d,h,h'}\Omega(a/A,d/A,h/H,h'/H)
 1_{(d,q)=1}e_q(pz)\right|\\
&\ll_\epsilon X^\epsilon
 \frac{A^2H^2}{q^4}\,q^2(1+q/A)^2(1+q/H)^2
 \ll_\epsilon X^\epsilon H^2 .\tag{3}
\end{split}
\]
The first bound is the absolute Fourier weight sum times (1), using rapid decay of the normalized smooth Fourier transform. The last bound uses \(q\gg A,\ q\lesssim H\), valid in the live adjacent scales since \(q\gtrsim H/C_0\) and \(H/(AC_0)=K\rho/C_0\) grows polynomially. Note that there is no outer \(A\)-factor for \(d\) now.

Restoring the factor \(H^2/P\asymp H/C_0\) in the exact integral, summing over \(O(K^2)\) choices of \(k,k'\), and integrating over a single arc of length \(O(\eta_0/(BH^2))\) gives
\[
 O_\epsilon\!\left(X^\epsilon\eta_0 K^2 H/(BC_0)\right).
\]
The arcs are disjoint, because the reduced fractions with \(q\lesssim H\) are separated by \(\gg H^{-2}\). In a denominator dyad \(q\asymp Q\) the number is \(O(Q^2 C_0/H)\), as noted in the original quartic-Weil argument. Consequently the aggregate over all selected arcs is
\[
 \boxed{O_\epsilon(X^\epsilon\eta_0 K^2 H^2/B).} \tag{4}
\]

Take the full natural width \(\eta_0=1\). Relative to the diagonal budget \(\mathcal L=AKH\), (4) has ratio
\[
 \frac{K H}{AB}=\frac{\rho K^2}{B}.
\]
On the live adjacent scales \(A=T^{3-\delta}, B=T^3, K=T^{1+4\delta/3}\), \(0\le\delta\le 1/10\), this is exactly \(T^{-1+5\delta/3}\), uniformly a strict power saving. It is therefore smaller than the allowed \(\mathcal L\rho^{-1/3}\). No log loss from the dyadic splitting affects this exponent.

## 4. Scope and actual remaining directions

As in the quartic-Weil argument, these arcs lie in the high discrete Fourier frequencies \(|\xi|=|t|hh'\gg H\), where the smooth continuous reference transform is negligible collectively in its original Fourier variable. There is no need to impose the discrete unit masks on continuous density integrals; no exact termwise correspondence of such masks is asserted.

The stronger cancellation is only for complete smooth sums with the stipulated periodic unit mask, \(q\) squarefree and \((q,30kk')=1\). Nonunit \(d\) sectors, \(k,k'\) nonunit sectors, other moduli, arbitrary additional arithmetic filters, frequencies outside these narrow neighborhoods, and the broad Dirichlet-approximation residual phases are not disposed of. In particular this is a new signed major-arc mechanism, not an assertion that the centered \(x\)-variance or the whole \(C_3\) endpoint has been proved.

## 5. All unit masks can be removed for squarefree denominators

In fact the preceding theorem holds for **every squarefree \(q\)** in the chosen denominator range, with no restriction on \(d,k,k'\), and including the primes 2, 3, and 5. This is an outer divisor-weight average, not an assertion of pointwise square-root cancellation at each bad modulus.

Define the unmasked complete sum \(\widetilde{\mathcal U}_q\) by summing over all \(a,d,h,h'\bmod q\). At a prime \(s\ge7\) for which \(s\nmid kk'\), the preceding restricted proof still applies to its unit \(d\) part. For the extra branch \(d=0\), the first \(h'\)-orthogonality forces \(F(a)=0\), giving at most two \(a\)'s, because \(k\ne0\) there. The remaining \(h\)-sum has absolute value at most \(s\). After multiplying by \(s\) from summing \(h'\), the branch contributes \(O(s^2)\). Thus the square-root bound holds also for unrestricted \(d\) at such good primes.

At any prime \(s\mid q\), even with \(s\mid kk'\), the numerator \(p\) is a unit. Summing \(h'\) exactly imposes \(dh=F(a)\). If \(F(a)\ne0\) there are \(s-1\) pairs \((d,h)\); if \(F(a)=0\) there are \(2s-1\), namely \(d=0\) or \(h=0\). Hence the trivial universal local bound is \(s\cdot s\cdot 2s=2s^3\). In the squarefree CRT product, the cost of the bad primes \(s\mid kk'\) is at most \((q,kk')\) beyond the square-root scale, and the primes \(2,3,5\) cost only an absolute factor (their product is at most 30). Therefore
\[
 |\widetilde{\mathcal U}_q(u,\ell,v,w)|
 \ll_\epsilon X^\epsilon q^2(q,kk').\tag{5}
\]

This divisor factor is harmless in the actual outer \(k,k'\) ranges. For a positive integer dyadic scale \(k\asymp K\), the count of multiples of \(d_0\) satisfies \(\#\{k\asymp K:d_0\mid k\}\ll K/d_0\) whenever \(d_0\lesssim K\), and is zero for \(d_0\) larger than the positive range. Equivalently the usual extra \(+1\) is absorbed on each occupied range. Since \((q,k)\le\sum_{d_0\mid q,\,d_0\mid k}d_0\),
\[
 \sum_{k\asymp K}(q,k)\ll K\tau(q).
\]
Primewise \((q,kk')\le(q,k)(q,k')\), and hence
\[
 \sum_{k,k'\asymp K}(q,kk')\ll K^2\tau(q)^2\ll_\epsilon X^\epsilon K^2.
\]
This argument uses the actual positive bounded integer \(k,k'\) ranges. No random independence between labels or divisibility conditions is assumed.

Now use (5) in the same smooth four-variable completion as (3); the estimate for each fixed \(k,k'\) is \(O_\epsilon(X^\epsilon H^2(q,kk'))\). Sum over all \(k,k'\) before the arc integration using the preceding average. This restores exactly the factor \(K^2H^2\) in the aggregate estimate. Consequently (4) holds, with full width \(\eta_0=1\), for **all squarefree denominators**, all \(d,k,k'\), and with the same strict adjacent power saving. In this extension the discrete sum on a selected arc is unmasked in all six labels. Nonsquarefree denominators and broader or minor-arc regions remain separate problems. Independent internal mathematical cross-check passed; see the final review scope below.

## 6. All prime-power denominators by an outer modulus average

The previous squarefree restriction can be removed completely. Uniform square-root cancellation need not hold at high prime powers, but the larger local bound below has a divisor weight whose average over the actual denominator range is subpower. No primality or squarefreeness of the labels is used.

### Prime powers

Use \(s\) for the modulus prime, \(r\) for the rational numerator coefficient (so \((r,s)=1\)), and suppose first \(s\ge7,\ s\nmid kk'\), \(\nu\ge2\). All four variables are unrestricted modulo \(s^\nu\). Summing \(h'\) gives exactly \(s^\nu\) times the sum on
\[
 dh=F(a)\pmod {s^\nu},\qquad F(a)=1+ka^2+w/r.
\]
In the branch \(s\mid d\), \(s\mid F(a)\), which leaves at most two residues of \(a\bmod s\), hence \(O(s^{\nu-1})\) choices modulo \(s^\nu\). For every fixed \(a\), the number of pairs \((d,h)\) satisfying the equation is at most \((\nu+1)s^\nu\): if \(v_s(d)=i<\nu\), there are at most \(s^{\nu-i}\) choices for \(d\), each with at most \(s^i\) solutions \(h\), and the final \(d=0\) case has at most \(s^\nu\) choices for \(h\). Bounding this branch absolutely after the orthogonality factor gives \(O((\nu+1)s^{3\nu-1})\).

In the unit \(d\)-branch, \(h=F(a)/d\) exactly and the remaining exponent is
\[
 u a+2r k'aF(a)+(\ell-rk'F(a))d+
   \big((v-r-rk'a^2)F(a)\big)/d.
\]
Thus the complete \(d\)-sum is a Kloosterman sum modulo \(s^\nu\). We use the classical uniform prime-power estimate for odd \(s\),
\[
 \left|\sum_{d\bmod s^\nu,\ (d,s)=1}
         e_{s^\nu}(\lambda d+\mu/d)\right|
 \le 2s^{\nu/2}(s^\nu,\lambda,\mu)^{1/2}.\tag{6}
\]
For clarity, it follows by dividing out the common power \(s^j=(s^\nu,\lambda,\mu)\), which multiplies the reduced complete sum by \(s^j\) when \(j<\nu\); \(j=\nu\) is trivial. At reduced exponent one apply the classical Kloosterman Weil bound (a zero parameter is also immediate). At even reduced exponent \(2b\), split \(d=d_0+s^b y\) and sum \(y\) first, giving \(s^b\) times a sum over stationary residues \(\lambda d_0^2=\mu\bmod s^b\). There are at most two if both reduced coefficients are units, and none if exactly one is a unit. At odd reduced exponent \(2b+1\ge3\), use \(d=d_0+s^b y\), \(y=y_0+s z\). Taylor expansion of the inverse modulo \(s^{2b+1}\) stops at degree two, since \(3b\ge2b+1\). Summing over \(z\bmod s^b\) imposes the same stationary condition modulo \(s^b\); each surviving unit root gives \(s^b\) times a quadratic Gauss sum in \(y_0\bmod s\) with nonzero quadratic coefficient \(\mu d_0^{-3}\). This proves the factor \(2s^{(2b+1)/2}\). These arguments prove (6), including all vanishing and common-gcd cases relevant here.

The first parameter \(\lambda(a)=\ell-rk'F(a)\) is a quadratic in \(a\) with unit coefficient of \(a^2\). Since \(s\) is odd, for each \(j\le\nu\) the congruence \(\lambda(a)=0\bmod s^j\) is \(a^2=\text{constant}\bmod s^j\). It has at most \(2s^{\lfloor j/2\rfloor}\) roots modulo \(s^j\): the zero case gives one divisibility condition, and the nonzero case is handled by removing an even valuation and lifting at most two unit roots. Therefore the number modulo \(s^\nu\) is at most \(2s^{\nu-\lceil j/2\rceil}\). It follows that
\[
 \sum_{a\bmod s^\nu}(s^\nu,\lambda(a))^{1/2}
 \le\sum_{j=0}^\nu s^{j/2}\#\{a:s^j\mid\lambda(a)\}
 \ll(\nu+1)s^\nu.
\]
Dropping the second parameter in the gcd in (6), and summing over \(a\) absolutely, bounds the unit \(d\)-branch after the \(h'\) factor by \(O((\nu+1)s^{(5/2)\nu})\). Since \(\nu\ge2\), this is at most \(O((\nu+1)s^{3\nu-1})\). Combined with the nonunit branch we obtain
\[
 |\widetilde{\mathcal U}_{s^\nu}|\ll(\nu+1)s^{2\nu}s^{\nu-1}
 \quad(s\ge7,\ s\nmid kk',\ \nu\ge2).\tag{7}
\]

For \(s\mid kk'\), or for \(s=2,3,5\), the same exact \(h'\)-orthogonality and the universal bound \((\nu+1)s^\nu\) pairs per \(a\) give \(O((\nu+1)s^{3\nu})\), without any hypotheses on the other coefficients. When \(\nu=1\), section 5 gives the good-prime \(O(s^2)\) estimate and the bad-prime \(O(s^3)\) estimate. These are every local case of the modular completion.

### Averaging over moduli

Define a multiplicative weight \(V\) by
\[
 V(s^\nu)=
 \begin{cases}
 s^\nu,&s\le5,\ \nu\ge1,\\
 1,&s\ge7,\ \nu=1,\\
 s^{\nu-1},&s\ge7,\ \nu\ge2.
 \end{cases}
\]
With \(\operatorname{rad}_{\ge7}(q)=\prod_{s\ge7,\ s\mid q}s\), CRT and (7), including the other local cases above, show
\[
 |\widetilde{\mathcal U}_{q}|
 \ll_\epsilon X^\epsilon q^2 V(q)
    (\operatorname{rad}_{\ge7}(q),kk').\tag{8}
\]
The local divisor factors \(\prod_{s^\nu\parallel q}O(\nu+1)\) are absorbed in \(X^\epsilon\). Uniformity is independent of the particular CRT unit in each additive character. The outer \(k,k'\)-average of the last gcd is \(O_\epsilon(X^\epsilon K^2)\), exactly as in section 5 with the radical in place of \(q\).

For every \(\epsilon>0\),
\[
 \sum_{q\le Q}V(q)\ll_\epsilon Q^{1+\epsilon}.\tag{9}
\]
Indeed the Dirichlet series at \(1+\epsilon\) has local factors for \(s\ge7\)
\[
 1+s^{-1-\epsilon}+\sum_{\nu\ge2}s^{-1-\nu\epsilon}
  =1+s^{-1-\epsilon}+\frac{s^{-1-2\epsilon}}{1-s^{-\epsilon}}
\]
whose product converges, and the finitely many factors for \(s\le5\) are convergent geometric series \(\sum_{\nu\ge0}s^{-\nu\epsilon}\). Positivity and Rankin's inequality give (9). This is a modulus average; it does not assert individual nonsquarefree square-root bounds.

Now (8) in smooth completion §3 gives total \(O_\epsilon(X^\epsilon K^2 H^2 V(q))\) after the outer \(k,k'\)-average. For a fixed \(q\asymp Q\), the number of admissible numerators is \(O(Q C_0/H)\). Integrating each natural-width arc and restoring its prefactor \(H/C_0\), the full denominator-dyad bound becomes
\[
 \ll X^\epsilon\frac{\eta_0 K^2 H}{B C_0}
      \frac{Q C_0}{H}\sum_{q\asymp Q}V(q)
 \ll_\epsilon X^\epsilon\eta_0 K^2 Q^2/B,
\]
where an arbitrarily small power in (9) is absorbed into the final \(X^\epsilon\). Reduced fractions with these denominators remain disjoint at this width. Consequently the exact aggregate bound (4) survives without any squarefree restriction, at all denominators \(H/C_0\lesssim q\lesssim H\), and with every integer \(d,k,k'\) in the smooth actual ranges retained. Its ratio to \(\mathcal L\) at width \(\eta_0=1\) remains \(T^{-1+5\delta/3}\), strictly saving throughout \(0\le\delta\le1/10\). The rational numerator must be nonzero and the fraction reduced, as originally stipulated.

Thus the entire nonzero natural-width rational-arc sector with denominator at most a fixed multiple of \(H\) is now controlled, with no arithmetic masks. The broad neighborhoods \(|t-p/q|\gg 1/(BH^2)\), including most of the full Dirichlet-approximation range, and the low-frequency neighborhood of zero remain separate unresolved sectors. This is not a global covariance estimate. Independent internal mathematical cross-check passed; see the final review scope below.

## 7. Power-broadened all-denominator arcs by integrated residual-phase submersion

The all-denominator estimate admits a further actual power widening of the selected rational arcs, not merely a formal increase of the smooth residual derivative constants. Integrating the residual phase first gains a factor from its transverse sublevel measure. This proof allows sharp arc intervals and retains the unmasked modular estimate (8).

Let \(1\le\Theta\ll B\) and take \(|t-p/q|\le c\Theta/(BH^2)\), with fixed c and the same nonzero reduced fractions \(H/C_0\lesssim q\lesssim H\). Change \(t=p/q+\Theta s/(BH^2)\), \(|s|\le c\). Put \(Z=z/(BH^2)\), and integrate over s before performing modular completion. The normalized label weight becomes
\[
\Omega_\Theta(a/A,d/A,h/H,h'/H)
=\alpha\overline{\alpha'}\frac{hh'}{H^2}
\int_{-c}^{c}W((p/q+\Theta s/(BH^2))hh'/P)e(\Theta s Z)\,ds.
\]
The outside prefactor is \((H^2/P)\Theta/(BH^2)\). All normalized derivatives of Z are bounded as before. On the occupied positive x support there is a uniform submersion in the fourth coordinate,
\[
\frac{\partial Z}{\partial (h'/H)}
=\frac{D-dh}{BH}=\frac{h(x+a')}{BH}\asymp1 .
\]
For fixed other three coordinates this function is affine with slope bounded below; hence the fixed compact support intersected with \(|Z|\le\lambda\) has volume \(O(\lambda)\) for \(0<\lambda\le1\).

The smooth multiplicative amplitude in the s integral has bounded normalized derivatives of every fixed order, uniformly in \(\Theta\): in particular s derivatives hitting W cost \(\Theta/(BP)=o(1)\). Differentiating any fixed number j of times in the four labels gives at most a factor \(\Theta^j\) times smooth bounded s-polynomials and amplitudes. Integration by parts once in s when \(\Theta|Z|\ge1\), retaining its boundary terms, gives the valid sharp-arc estimate
\[
|\partial^\nu\Omega_\Theta|\ll_\nu
  \Theta^{|\nu|}(1+\Theta|Z|)^{-1}.
\]
The submersion therefore implies \(\|\partial^\nu\Omega_\Theta\|_2\ll_\nu\Theta^{|\nu|-1/2}\), by direct integration in the fourth coordinate and the fixed compact support of the others.

We require a Fourier-weight estimate on the actual completion lattice \(M=\operatorname{diag}(A/q,A/q,H/q,H/q)\). For any smooth compactly supported function \(\Omega\) in this fixed normalized box, periodized Parseval gives
\[
\sum_{m\in\mathbb Z^4}|\widehat\Omega(Mm)|^2
\ll(\det M)^{-1}(1+A/q)^2(1+H/q)^2\|\Omega\|_2^2
\ll (q/A)^2\|\Omega\|_2^2 .
\]
Indeed the exact periodization formula expands into overlap integrals \(\int\Omega(y)\overline{\Omega(y+M^{-1}j)}\,dy\); each is bounded by \(\|\Omega\|_2^2\), and the number of possible overlap shifts is the stated product. The simplification is uniform for \(q\gg A,\ q\lesssim H\), including \(q<H\).

For any fixed integer \(s_0>4\), apply this also to fixed-order derivatives of \(\Omega_\Theta\), multiplying by the appropriate powers of \(\Theta^{-1}\). Polynomial equivalence of the Fourier derivative weights yields
\[
\sum_m(1+|Mm|/\Theta)^{2s_0}|\widehat{\Omega_\Theta}(Mm)|^2
\ll (q/A)^2\Theta^{-1}.
\]
The sum of the reciprocal weight is \(O((1+\Theta q/A)^2(1+\Theta q/H)^2)\). Cauchy's inequality, \(\Theta\ge1\), and \(q\lesssim H\) now give
\[
\sum_m|\widehat{\Omega_\Theta}(Mm)|\ll(q/A)^2\Theta^{3/2}.
\]
This is the integrated-phase improvement; applying the analogous argument to the unintegrated residual would cost \(\Theta^2\) instead.

Use (8) in the same four-variable modular completion, now with this Fourier-weight sum. For each fixed \(k,k'\), the completed expression is bounded by
\[
O_\epsilon\!\left(X^\epsilon H^2\Theta^{3/2}V(q)
 (\operatorname{rad}_{\ge7}(q),kk')\right).
\]
The actual \(k,k'\)-average is as in §6. Restore the arc prefactor, which has not yet been included, to obtain per reduced fraction
\[
O_\epsilon(X^\epsilon K^2 H\, V(q)\Theta^{5/2}/(BC_0)).
\]
For a denominator dyad \(q\asymp Q\), the numerator count is \(O(Q C_0/H)\) per q, and (9) controls the sum of \(V(q)\). Thus summing all selected broadened arcs gives the signed bound
\[
O_\epsilon(X^\epsilon K^2 H^2\Theta^{5/2}/B).
\]
They remain disjoint because \(\Theta\ll B\).

Relative to the centered target \(AKH\rho^{-1/3}\), this is at most target whenever
\[
\Theta\ll\left(\frac{B}{K^2\rho^{4/3}}\right)^{2/5}
=T^{2/5-8\delta/15}
\]
on the live adjacent scales. At balance this widens the natural arc by the genuine power \(T^{2/5}\). One may take a small fixed margin in this exponent for a strict saving. The range is still \(o(B)\), so arc separation and the stated amplitude derivative bounds remain valid. All denominators and all six discrete label variables remain unmasked, as in §6.

As before, these arcs lie in the high discrete Fourier frequencies of the original variable, and the continuous reference is negligible collectively there. Full Dirichlet arc width would require \(\Theta\asymp B\), far larger than the proven range; the remaining broad/minor arcs and the low-frequency neighborhood of zero are not disposed of. No generic x variance or global C3 endpoint is asserted. Independent internal mathematical cross-check passed; see the final review scope below.


## Review scope
Three independent reviewers checked the squarefree theorem, exact mask removal, prime-power local bounds and Euler weighted denominator average. Two independently checked the integrated residual submersion, periodized weighted Parseval bound, sharp interval boundary and final width scale. These results control selected nonzero rational arcs at all denominators without arithmetic masks. They do not prove the full broad Dirichlet or minor-arc complement or change the global candidate exponent.

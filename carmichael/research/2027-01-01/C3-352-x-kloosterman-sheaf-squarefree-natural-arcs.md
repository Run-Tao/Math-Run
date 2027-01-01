# Four-variable Kloosterman-sheaf completion of the natural-width rational arcs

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

Now use (5) in the same smooth four-variable completion as (3); the estimate for each fixed \(k,k'\) is \(O_\epsilon(X^\epsilon H^2(q,kk'))\). Sum over all \(k,k'\) before the arc integration using the preceding average. This restores exactly the factor \(K^2H^2\) in the aggregate estimate. Consequently (4) holds, with full width \(\eta_0=1\), for **all squarefree denominators**, all \(d,k,k'\), and with the same strict adjacent power saving. In this extension the discrete sum on a selected arc is unmasked in all six labels. Nonsquarefree denominators and broader or minor-arc regions remain separate problems. Two independent mathematical cross-checks passed the four-variable finite-field sheaf estimate and the full squarefree mask-removal extension, including all degenerate branches, conductor, CRT and actual outer divisor averaging. This does not estimate the complement of the selected arcs.
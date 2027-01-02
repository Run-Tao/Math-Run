# Full-modulus joint phase: one extra physical denominator and an exact spacing structure

**Internally independently cross-checked research note, January 2.** Scope: exact strengthened reduction of the C3-568 positive frequency moment, and rigorous restricted estimates. The new weighted near-pair estimate is unproved; no global exponent changes. Here \(p\) denotes the largest physical factor, allowed composite. All single-row labels \(a,b,p\) are positive pairwise coprime, no cross-row coprimality is assumed. Write
\[
 P=ab,\quad \sigma=a+b,\quad S=\sigma+p,\quad Q=P+p\sigma,\quad L=Pp^2.
\]
Set \(r\equiv S/Q\bmod L\), a well-defined residue since \(Q\) is a unit modulo \(L\). Label scales \(a\asymp A,b\asymp B,p\asymp C,\ A\le B\le C\). The exact full equation is \(P p k=mQ+S\).

## 1. Full-modulus positive count, exact aliases

Let \(\lambda\equiv0\bmod P,\ \lambda\equiv1\bmod p^2\) and \(V=p\lambda\). Then \(V\equiv Pp Q^{-1}\bmod L\): both sides are zero modulo \(P\), and both equal \(p\bmod p^2\) because \(Q\equiv P\bmod p\). Hence the full equation necessarily implies
\[
 m-Vk+r\equiv0\bmod L. \tag{1}
\]
In boxes where the absolute residual \(|Ppk-mQ-S|<L\) throughout the genuine positive windows, this condition is equivalent to the full equation. At the cap \(X=Z^{99}\), the scales
\[
 (A,B,C,M,K)\asymp(Z^{13},Z^{15},Z^{17},Z^{18},Z^5)
\]
give residual \(O(Z^{50})\), modulus \(\asymp Z^{62}\). For general boxes it remains a valid necessary projection even without this converse.

Let fixed smooth compact nonnegative weights \(w(m/M),v(k/K)\) majorize the genuine \(m,k\) intervals. Let \(W_p(a,b)\) be any nonnegative bounded label weight independent of the harmonics; all physical unit masks are retained, and it can indicate any true label subset before expansion. Ordinary finite orthogonality gives the nonnegative projected count
\[
 \mathcal N_p=\sum_{a,b}W_p(a,b)\frac1L
 \sum_{n\bmod L}\mathcal M(n)\mathcal K(\nu_0)e_L(nr),
\]
where \(\mathcal M(n)=\sum_m w(m/M)e_L(nm)\), \(\mathcal K(\nu_0)=\sum_k v(k/K)e_p(-\nu_0 k)\), and \(\nu_0\equiv n\,\overline P\bmod p\). Here \(V/L=\overline P_{p^2}/p\bmod1\). The residue representatives \(n,\nu_0\) are chosen once in complete periods.

With the ordinary Fourier convention \(\widehat f(t)=\int f(u)e(-tu)\,du\),
\[
 \mathcal M(n)=M\sum_{\ell\in\mathbb Z}\widehat w(M(\ell-n/L)),
 \quad
 \mathcal K(\nu_0)=K\sum_{h\in\mathbb Z}\widehat v(K(h+\nu_0/p)).
\]
Keep every alias, not just the central ones. Set \(n'=n-L\ell,\ \nu'=\nu_0+ph\); then \(n'\) runs over all integers and \(\nu'\) runs over integers satisfying \(\nu'\equiv n'\overline P\bmod p\). Thus \(j'=(n'-P\nu')/p\in\mathbb Z\). The mapping \((n,\ell,h)\mapsto(j',\nu')\) is a bijection onto \(\mathbb Z^2\), so the following expansion is exact, with no omitted tails:
\[
 \mathcal N_p=\sum_{a,b}W_p(a,b)\frac{MK}{Pp^2}
 \sum_{j,\nu\in\mathbb Z}
 \widehat w(-M j/(Pp)-M\nu/p^2)\widehat v(K\nu/p)
 e(jx+\nu z),
 \tag{2}
\]
where
\[
 x=r/(Pp)\pmod1,\qquad z=r/p^2\pmod1.
\]
Absolute convergence follows from Schwartz decay and finite label sums. The old C3-568 angles obey \(a x=\Theta_b,\ b x=\Theta_a,\ z=\Omega\). However \(x\) is a stronger single full-denominator angle, not one independent old angle.

## 2. Exact sufficient positive near energy

Define \(J=ABp/M,\ N=p/K\), assuming \(J,N\ge1\) and \(M/(pK)\ll1\) (true when \(M\asymp AK,\ A\le C\)). The prefactor in (2) is \((AB/P)/(JN)\). Pull out \(1/(JN)\), putting \(AB/P\asymp1\) inside the label weight. Uniformly over the dyadic labels the two Fourier arguments are
\[
 -(AB/P)(j/J)-(M/(pK))(\nu/N),\qquad \nu/N.
\]
The triangular change of variables and its inverse have bounded coefficients since \(AB/P\) lies in a compact positive interval. Thus for any fixed derivative order all actual Fourier weights are uniformly Schwartz in \(j/J,\nu/N\). The same is true of products for two label rows divided by \((1+(j/J)^2+(\nu/N)^2)^{-D_1}\) where \(D_1>2\) is fixed. Arbitrary bounded label factors independent of \(j,\nu\) only multiply these seminorms by a constant.

Let the inner label sum at \(j,\nu\) in (2), including \(AB/P\), be \(U_p(j,\nu)\). Weighted Cauchy as in C3-568 gives
\[
 \left|\sum_{j,\nu}U_p(j,\nu)\right|^2
 \ll JN\sum_{j,\nu}(1+(j/J)^2+(\nu/N)^2)^{D_1}|U_p(j,\nu)|^2 .
\]
Expand the square and apply ordinary two-dimensional Poisson to each pair's uniformly Schwartz symbol. Explicitly, summation contributes \(O_D(JN(1+J\|\Delta x\|)^{-D}(1+N\|\Delta z\|)^{-D})\) for any fixed \(D>1\): the Fourier transform of the scaled pair symbol decays in each coordinate by repeated integration by parts, and the complete period alias sum is uniformly dominated by the nearest-period bound when \(J,N\ge1\). Taking absolute values only after this valid expansion, all bounded label weights can be majorized by constants. Hence the genuine positive weighted spacing
\[
 E_p^{\rm full}(D)=
 \sum_{(a,b),(a',b')\ \rm actual\ unit\ masks}
 (1+J\|x-x'\|)^{-D}(1+N\|z-z'\|)^{-D}
\]
satisfies \(\mathcal N_p\ll_D \sqrt{E_p^{\rm full}(D)}\). Cauchy over \(p\asymp C\) shows that \(\sum_p E_p^{\rm full}(D)\ll_\epsilon X^\epsilon F^2/C\) is sufficient for the desired count \(F\). It is not proved here.

At the cap \(J=Z^{27},\,N=Z^{12},\,JN=Z^{39}\) (old C3-568 had \(J=Z^{14},JN=Z^{26}\)). The required \(F=Z^{33}\) gives \(\sum_p E_p^{\rm full}\ll Z^{49+o(1)}\), average \(E_p^{\rm full}\ll Z^{32+o(1)}\). Diagonal \(AB=Z^{28}\). The independent-uniform off-diagonal heuristic \((AB)^2/(JN)=Z^{17}\) is not a theorem or a proof input. The new point cloud is genuinely different, not a pointwise shrinking of the two old clouds. Restricting label weights to only genuine full-equation rows is mathematically legal but cannot prove a gain by itself: for them \(x\equiv-m/(Pp), z\equiv(pk-m)/p^2\), so all such rows with fixed \(p\) already lie in one constant-times joint near box, and their restricted energy is comparable to the square of their actual population.

## 3. True single-sum rotation structure and rational carriers

The full denominator satisfies the exact identity
\[
 \boxed{\sigma x+z=S/(Pp^2)\pmod1}
\]
because \(Q=P+p\sigma\). For a near pair \(\|\Delta x\|\le H_x/J,\,\|\Delta z\|\le H_z/N\), fix anchor \(x_0=x\). Then
\[
 \|(\sigma'-\sigma)x_0\|
 \ll H_z/N+B H_x/J+1/(ABp).
 \tag{3}
\]
At the cap \(B/J=1/N=Z^{-12}\) up to constants. Thus candidate \(\sigma'\asymp B\) occur in a genuine short rotation window in an interval of length \(O(B)\), not independently of the first angle. The heuristic number of sums is \(B/N=Z^3\), with concentration possible.

Represent \(r_0\equiv r\bmod Pp\) by \(0\le r_0<Pp\) and define integer
\[
 \tau=(Qr_0-S)/(Pp).
\]
Then exactly \(x=\tau/Q+S/(Pp Q)\bmod1\), and \(\sigma p^2\tau\equiv S\bmod Q\), since \(Pp\equiv-p^2\sigma\bmod Q\). The correction \(S/(PpQ)\ll1/(P Q)\) is \(Z^{-60}\) at the cap. Also \((a+p)(b+p)=Q+p^2\) determines divisor-many possible physical label pairs for fixed \(Q\). Hence first angle alone fixes a true near-rational carrier \(\tau/Q\) at denominator scale \(Q\asymp pB=Z^{32}\) and tolerance \(J^{-1}=Z^{-27}\).

For fixed actual \(\sigma\), define an integer
\[
 u=(p^2\sigma\tau-S)/Q.
\]
Then \(Q u\equiv-S\bmod p^2\sigma\) and
\[
 x=u/(p^2\sigma)+S/(p^2\sigma Q)+S/(PpQ)\pmod1.
\]
All inverses required here exist: \(Q\equiv P\bmod p\) and \(Q\equiv P\bmod\sigma\), with \(P\) unit modulo \(p\sigma\). If \(x\) is near a specified \(x_0\), \(u\bmod p^2\sigma\) lies in a short real interval of length \(O(1+H_x p^2\sigma/J)\) (centered mod \(p^2\sigma\)), preserving all actual factor masks \(Q=p\sigma+a(\sigma-a)\). This is an exact inverse-curve occupation problem. At the central benchmark the \(Q\)-interval has length \(AB=Z^{28}\), the \(u\)-interval length \(Z^{22}\), the modulus \(Z^{49}\). The expected one-power occupation per sum is \(Z^1\), but no uniform or suitable mean estimate is proved. Even modulo \(p^2\) the condition becomes \(u\equiv-S/[a(\sigma-a)+p\sigma]\) in interval length \(Z^{22}\), with \(a\)-length \(Z^{13}\) and modulus \(Z^{34}\). Controlling this genuine high inverse digit and the rotation tails (3) together remains the task. It is invalid to multiply any unproved marginal densities.

## 4. Exact coarsened first-angle collision theorem

**Proposition.** For each fixed \(p\), all composite \(p\) allowed, the number of ordered pairs with \(p x=p x'\bmod1\) is
\[
 \ll_\epsilon X^\epsilon (AB+B^2+pB)\ll_\epsilon X^\epsilon pB. \tag{4}
\]
In particular these exact collisions (with arbitrary second angle) cost at most \(Z^{32+o(1)}\) per \(p\) at the benchmark.

Proof: \(p x=r_0/P\bmod1\) has reduced denominator \(P/g,\ g=(S,P)\), since \(Q\) is a unit mod \(P\). Any second label with this coarsened angle has \(P'\) a multiple of \(P/g\). Its dyadic interval contains \(O(g)\) such products, each with \(X^{o(1)}\) possible factorizations \(a'b'=P'\). Thus the pair count is at most \(X^\epsilon\sum_{a,b}g\).

Expand \(g=\sum_{d\mid g}\varphi(d)\), with \(d=d_a d_b\), \(d_a\mid a,\ d_b\mid b\), uniquely split into coprime factors by the within-row mask. The condition \(d\mid S\) forces a common CRT system \(a\equiv0\bmod d_a,\ a\equiv-p\bmod d_b\), and \(b\) with the roles exchanged. For a fixed \(d\) and split, there are \(\ll (1+A/d)(1+B/d)\) row candidates. Sum all splits with their divisor factor and weight \(\varphi(d)\le d\). For \(d\le cA\) the sum is \(\ll X^\epsilon AB\) by the harmonic divisor bound. For \(cA<d\le c'B\) it is \(\ll X^\epsilon B^2\), choosing fixed constants to absorb the dyad endpoints. For \(d>c'B\), both row intervals have only \(O(1)\) candidates per split. Since \(S=p+O(B)\), write \(t=S/d\), a positive integer \(\ll p/B+1\). For each \(t\), possible \(d\) lie in an interval of length \(O(B/t)\) at magnitude \(O(p/t)\). Their weight sum is therefore at most
\[
 X^\epsilon\sum_{t\ll p/B+1}(B/t+1)p/t\ll_\epsilon X^\epsilon pB
\]
by \(\sum t^{-2}<\infty\), the logarithmic harmonic sum, and \(B\ge1\). This proves (4). No primality assumptions or invented inter-row unit masks are used.

The result controls exact equality only. The coarsened *near* window at the cap is \(p/J=Z^{-10}\), much larger than possible spacing between distinct rational numbers of denominators \(\asymp AB\). It is not justified to replace that window by exact equality. The exponent \(Z^{32}\) in (4) therefore does not close the new energy target.

## 5. Canonical single-circle carrier and exact rational collisions

Using the full representative \(0\le r<L\), let \(g_0=(Qr-S)/L\in\mathbb Z\) and \(\lambda_0=r/L\). Then
\[
 \lambda_0=g_0/Q+S/(LQ),\quad x=p\lambda_0,\quad z=P\lambda_0\pmod1,\quad
 p^3\sigma g_0\equiv S\bmod Q .
\]
Thus a near \(x\)-pair requires \(\lambda_0-\lambda_0'\) near one of the \(\ell/p\) branches with width \(1/(pJ)=Z^{-44}\) at the cap; the \(z\)-constraint selects only \(O(1+K)\) branches modulo \(p\) for a fixed anchor and candidate product, since \(P'\) is a unit modulo \(p\) and propagation of error \(P'/(pJ)\ll1/N\). More precisely the branch condition follows by substituting \(\lambda_0'=\lambda_0+\ell/p+O(1/(pJ))\) into \(P'\lambda_0'-P\lambda_0\). Its center depends on the moving \(P'\), so no uniform independent branch sum is available. All actual rational corrections are retained.

The reduced denominator of the exact carrier \(g_0/Q\bmod1\) is \(Q/g_Q,\ g_Q=(S,Q)\) by the displayed congruence and the unit coefficient. The same fact holds for the preceding carrier \(\tau/Q\). Exact collision of either carrier implies \(Q/g_Q\mid Q'\). Each \(Q'\asymp pB\) yields only divisor-many possible labels via \((a+p)(b+p)=Q'+p^2\). Thus exact carrier collisions cost at most \(X^\epsilon\sum_{a,b}g_Q\). This sum satisfies a sharper content estimate:
\[
 g_Q\mid a^2+ap+p^2,\qquad g_Q\mid S.
\]
Indeed modulo \(S\), \(b\equiv-p-a\) and \(Q\equiv-(a^2+ap+p^2)\). For fixed \(p,a\), expand \(g_Q\) by divisors \(d\mid a^2+ap+p^2\). Each such divisor with \(d\mid S\) has \(d\ll p\) and fixes \(b\) in one progression modulo \(d\), so the weighted count in \(b\) is \(\ll_\epsilon X^\epsilon(B+p)\). Summing \(a\) proves exact carrier collision count \(\ll_\epsilon X^\epsilon Ap\), or \(Z^{30+o(1)}\) per \(p\) at cap. Any *exact* carrier difference \(\ell/p\) forces \(\ell\equiv0\bmod p\), since both carrier denominators divide \(p\)-units \(Q,Q'\); the nonzero branch cannot be exact. For near branches this observation alone is insufficient. In particular the minimum nonzero determinant spacing of two independent rational denominators at scale \(Z^{32}\) is much below \(Z^{-44}\).

## 6. Scope and verification

The exact CRT and alias proof has independent internal audits from the root coordinator and Antigravity. The fixed-sum/hyperbola identities additionally have direct algebraic derivations above. The proposition (4) and §5’s exact rational carrier collision theorem received independent scoped PASS reviews from the root coordinator, Arithmetic and Antigravity. Antigravity’s independent integer verifier (accompanying separate file) passed 1,237 full rows, 24,740 normal congruence tests, 37,110 alias tests, 33,453 complete harmonic residues, 1,237 quotient/rotation tests, 3,080 CRT gcd splits, 2,911 exact coarsened collision checks, 1,389 exact carrier splits, and 2,079 exact carrier collision checks. Analytic Poisson and Schwartz bounds are proved symbolically above, not by finite tests. Accompanying finite arithmetic checks are diagnostics, not proof of the missing mean. A targeted index search found C3-438 to be a combined pair/triple \((q,L)\)-anchor rather than this single-row full-denominator square-phase energy; C3-550 and C3-568 use only one unsquared physical factor. No comprehensive mathematical novelty claim is made. No external peer review, universal near-pair estimate, or global exponent update is claimed.


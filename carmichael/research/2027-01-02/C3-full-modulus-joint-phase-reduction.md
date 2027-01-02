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
 \ll_\epsilon X^\epsilon Ap. \tag{4}
\]
In particular these exact collisions (with arbitrary second angle) cost at most \(Z^{30+o(1)}\) per \(p\) at the benchmark (improving the earlier \(pB\) bound).

Proof: \(p x=r_0/P\bmod1\) has reduced denominator \(P/g,\ g=(S,P)\), since \(Q\) is a unit mod \(P\). Any second label with this coarsened angle has \(P'\) a multiple of \(P/g\). Its dyadic interval contains \(O(g)\) such products, each with \(X^{o(1)}\) possible factorizations \(a'b'=P'\). Thus the pair count is at most \(X^\epsilon\sum_{a,b}g\).

Expand \(g=\sum_{d\mid g}\varphi(d)\). **Sharper fixed-\(a\) order of summation (Arithmetic).** At fixed \(p,a\), \(d=d_a d_b\) splits uniquely into coprime \(d_a\mid a,d_b\mid b\) because the actual row is coprime. Since \(d_b\mid S=a+b+p\), one also has \(d_b\mid a+p\), giving at most \(\tau(a)\tau(a+p)=X^{o(1)}\) possible splits for this fixed \(a,p\). Each split with \(d\mid S\) has \(d\ll p\), and imposes \(b\equiv-p\bmod d_a,\ b\equiv0\bmod d_b\), at most one CRT class modulo \(d\). The weighted number of \(b\)'s contributed by that split is \(\ll d(1+B/d)\ll p\). Summing over the divisor splits and then over \(a\) proves \(\sum g\ll_\epsilon X^\epsilon Ap\) and hence (4). The earlier proof averaged the whole \(a,b\) rectangle before splitting and gave the weaker \(pB\); the improvement is valid throughout the live sorted domain.

The result controls exact equality only. The coarsened *near* window at the cap is \(p/J=Z^{-10}\), much larger than possible spacing between distinct rational numbers of denominators \(\asymp AB\). It is not justified to replace that window by exact equality. The exponent \(Z^{30}\) in (4) therefore does not close the new energy target.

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


## 6. Rotation concentration and a nonvanishing divisor norm

Use the pair's first-coordinate and sum-dependent rotation constraint (3), and put
\[
 \eta=C_0(H_z/N+BH_x/J+1/(ABp))
\]
for a sufficiently large fixed constant \(C_0\) depending on dyad widths. For a fixed anchor, let \(m_x\) be the number of integers \(h\) in \(|h|\le C_1 B\) for which \(\|hx\|\le\eta\). Since \(x=\tau/Q+S/(PpQ)\), the correction in \(hx\) is \(O(B/(P Q))\); consequently each such \(h\) supplies a centered integer \(d\equiv h\tau\bmod Q\), with \(|d|\le D_0=O(1+Q\eta)\) after increasing the chosen constants. For the nontrivial short-angle regime assume \(D_0<Q/2\); outside that regime only the trivial \(O(B)\) rotation bound is asserted.

Consider the rank-two lattice \(\Lambda=\{(h,d)\in\mathbb Z^2:\ d\equiv h\tau\bmod Q\}\), with its rectangle scaled to a fixed-size box by \(B,D_0\). The scaled lattice has covolume \(\Delta=Q/(B D_0)\), up to fixed constants. If the scaled box contains two independent vectors, choose a shortest primitive vector \(v\); one box vector independent of \(v\) gives \(|v|\gg\Delta\) by the lattice determinant. Lattice lines parallel to \(v\) have perpendicular spacing \(\Delta/|v|\), and lattice points in each line are spaced \(|v|\). Hence the box contains
\[
 O((1+|v|/\Delta)(1+1/|v|))=O(1+B D_0/Q)
\]
points. If \(m_x\) exceeds a sufficiently large fixed multiple of \(1+B D_0/Q\), all box vectors have rank one. They lie among multiples of one primitive lattice vector \((h_0,d_0)\) with
\[
 0<|h_0|\ll B/m_x,\qquad |d_0|\ll D_0/m_x.
\]
The first coordinate is nonzero: every nonzero vertical lattice vector has second coordinate of magnitude at least \(Q>D_0\).

The exact carrier congruence \(p^2\sigma\tau\equiv S\bmod Q\) now gives
\[
 Q\mid(p^2 d_0-h_0)\sigma-p h_0.
\]
Eliminate the sum using \(Q=(a+p)\sigma-a^2\):
\[
 Q\mid W=(p^2 d_0-h_0)a^2-p h_0(a+p).
\]
The integer \(W\) is NONZERO on a large-scale box: its vanishing would imply \(p^2 d_0 a^2=h_0(a^2+ap+p^2)\), and the latter norm is a \(p\)-unit, forcing \(p^2\mid h_0\), impossible for \(0<|h_0|\ll B\ll p^2\). Thus fixed \(p,a,h_0,d_0\) permits divisor-many \(Q\), and \(b\) is uniquely determined from \(Q=(a+p)b+ap\). A uniform common bound \(D_* \asymp1+B p\eta\) dominates \(D_0\) across labels. It follows that for \(m\) exceeding a sufficiently large multiple of \(1+B D_*/(p B)\) (equivalently \(1+B\eta\)),
\[
 \#\{\text{anchors at fixed }p:\ m_x\ge m\}
 \ll_\epsilon X^\epsilon\min\{AB,\ A(B/m)(1+D_*/m)\}. \tag{5}
\]
The count of nonzero \(h_0\)'s uses \(O(B/m)\) with no unwanted plus-one. For arbitrary dyadic enlargements within the \(D_0<Q/2\) range the same proof applies literally, with the corresponding \(\eta\). On central windows \(\eta\asymp K/p\) if \(M\asymp AK\), giving \(D_*\asymp1+BK\). At cap (5) yields \(Z^{48+o(1)}/m^2\) for \(Z^3\ll m\lesssim B\), below total anchor mass only for \(m>Z^{10}\). An independent improvement (Antigravity) removes the fixed \(p\) enumeration when summing over the outer dyad. The carrier congruence gives \(P^2\tau\equiv \sigma S\equiv a^2+ab+b^2\bmod Q\), because \(P\equiv-p\sigma\bmod Q\). Thus
\[
 Q\mid P^2 d_0-h_0(a^2+ab+b^2).
\]
This integer is nonzero: the positive norm is coprime to \(P\), and a vanishing equality would require \(P^2\mid h_0\), impossible for \(0<|h_0|\ll B\ll P^2\) at large scales. For fixed \(a,b,h_0,d_0\), there are divisor-many \(Q\) and each yields at most one \(p=(Q-P)/\sigma\). Consequently the improved aggregate tail over \(p\asymp C\) is
\[
 \#\{\text{anchors (all }p):m_x\ge m\}
 \ll_\epsilon X^\epsilon \min\{ABC,\ AB(B/m)(1+D^*/m)\},\tag{6}
\]
where \(D^*\asymp1+BC\eta^*\) dominates \(1+Q\eta\) uniformly over the entire dyad (choose a uniform upper bound \(\eta^*\)). At the cap this improves the aggregate tail to \(Z^{63+o(1)}/m^2\) in the high-\(m\) range. The sum of rotation hits from \(m\ge Z^{14}\) is then within \(Z^{49+o(1)}\), but a full pair count would additionally multiply the number of candidate sums by their actual inverse-curve occupancy, not known to be \(X^{o(1)}\).

These are genuine large-rotation-hit tails, NOT a uniform average rotation estimate or a proof that ordinary-sized hits can be combined with the inverse-curve occupancy. Every genuine second label must satisfy the true inverse condition in §3 as well; no independence is assumed.

The same divisor norm gives a basic rational-approximation anchor bound directly: for \(0<|h|\le H\ll B,\ |d|\le D\) with \(d\equiv h\tau\bmod Q\), there are \(\ll_\epsilon X^\epsilon AH(1+D)\) possible anchors at fixed \(p\). At \(h=1,D\asymp K\) this is merely the prior \(AK\) scale for the genuine central rows. This explicitly illustrates why the lattice lemma by itself does not solve the central case.

### Large-content prefilter and rational branch spacing

The content summations have a stronger counting use. For either \(g_P=(S,P)\) or \(g_Q=(S,Q)\), fix \(p,a\). Any value \(g_P\) splits through divisors of \(a,a+p\) as in §4, while \(g_Q\) divides \(a^2+ap+p^2\). Each exact value fixes \(b\) to one CRT class modulo that value. Consequently rows with either content \(\ge G\) number at most \(X^\epsilon AC(1+B/G)\) across the outer dyad. On the live domain \(AC\le X^{1/3}\): \(B_1,V_0\) give \(\alpha+\gamma\le2\beta\), and \(B_2,V_0,\alpha\le\beta\le\gamma\) give \(\beta\le1/6\). Thus choosing \(G=\max(1,ABC/X^{1/3})\) allows deleting high-content labels directly before counting, using the bounded multiplicity of actual rows per label. This is not a bound on their unrestricted cross energy as a standalone pair family.

For the canonical rational carriers \(g_{0,i}/Q_i\), reduced denominators \(Q_i/g_{Q,i}\) are coprime to \(p\). A nonzero shifted difference by \(\ell/p\) modulo one has magnitude at least
\[
 \frac{g_{Q,1}g_{Q,2}\gcd(\ell,p)}{pQ_1Q_2};
\]
this follows just by putting the fractions over their common denominator (it need not be minimal). The negligible rational corrections \(S_i/(P_i p^2 Q_i)\) are smaller than the cap width \(1/(pJ)\). Hence a near branch with \(g_{Q,1}g_{Q,2}\gcd(\ell,p)\) larger than a sufficiently large constant times \(Q_1Q_2/J\) cannot have a nonzero shifted carrier difference. Exact equality forces \(\ell=0\bmod p\) by §5. At the cap the product threshold is \(Z^{37}\), or \(g_{Q,1}g_{Q,2}\gg Z^{20}\) on the unshifted branch \(\ell=0\). This is a restricted deletion; in particular the \(p\)-unit content, nonzero branch remains entirely uncontrolled by it.

## 7. General live boxes and the one-angle alternative

Two-dimensional Poisson in §2 used \(N\ge1\) essentially for rescaled uniform Schwartz seminorms and period summation. If \(K>p\) so \(N<1\), no claim of an automatic continuous-symbol rescaling with \(N'=1\) is made. There is instead a simple direct matching comparison, valid in all the sorted legal boxes. For each genuine solution,
\[
 x\equiv-m/(Pp),\quad z\equiv(pk-m)/p^2\pmod1.
\]
Hence they all lie in a constant-times joint near box at the origin for the scales \(J=ABp/M,\ N_{\rm eff}=\max(1,p/K)\). A pair of genuine rows contributes at least a positive constant to the corresponding positive energy with these scales. For fixed physical labels, the number of possible \(m\)'s in the actual interval is \(O(1+M/(Pp))=O(1)\) on the live domain \(M\ll Bp\), \(A\ge1\); once \(m\) is known, \(k\) is fixed by the equation. Thus if \(F_p\) is the true row count at \(p\), \(F_p^2\ll E_p^{\rm full}(J,N_{\rm eff};D)\). Summing and applying Cauchy shows the same sufficient energy target regardless of whether \(N\ge1\); this direct comparison bypasses rescaled Poisson and must not be conflated with §2's analytic argument.

An even simpler one-angle alternative ignores the \(p^2\) projection and uses just the *full* weak congruence \(m+r\equiv0\bmod Pp\). This is exact for integrality of \(k=(Qm+S)/(Pp)\), because \(Q\) is a unit and the full equation can then be solved for a positive integer \(k\). Moreover \(k\asymp M/A\) in the sorted dyads (discarding the specified narrower \(k\)-interval only enlarges the count). Ordinary one-dimensional Poisson gives for nonnegative smooth \(w\) as above:
\[
 \sum_{a,b} W_p(a,b)\sum_{m\equiv-r\ (Pp)}w(m/M)
 =\sum_{a,b} W_p(a,b)\frac{M}{Pp}
  \sum_{j\in\mathbb Z}\widehat w(-Mj/(Pp))e(j x).
\]
Extract \(1/J=M/(ABp)\), absorbing \(AB/P\asymp1\); weighted Cauchy and one-dimensional Poisson as in §2 yield the sufficient bound by the square root of the *one-angle* energy
\[
 E_p^{x}(D)=\sum_{(a,b),(a',b')} (1+J\|x-x'\|)^{-D}.
\]
No \(K\le p\) condition is needed; \(J\gg A\ge1\) (up to dyadic constants) under \(M\ll Bp\), so a harmless fixed factor can normalize the lower bound \(J\ge1\). Its target is still \(\sum_p E_p^x(D)\ll_\epsilon X^{2/3+\epsilon}/C\), unproved. A direct matching argument also gives this target without Fourier. Using \(\Omega\) is optional for sufficiency but yields the useful rotation structure (3), so the two-coordinate form may be more accessible.

For clarity about the entire inherited live domain, use logarithmic exponents \(\alpha,\beta,\gamma,\mu\) with \(A=X^\alpha,B=X^\beta,C=X^\gamma,M=X^\mu,K\asymp M/A\). On the endpoint's four-region legal domain let \(V_0=\alpha+\beta+\gamma+3\mu\le1\), \(B_1=\beta+\mu\ge1/3\), \(B_2=\alpha-\beta+2\mu\ge1/3\). Ordered labels imply \(\mu\ge1/6\), and the exact dual
\[
 \alpha+3\gamma=3V_0-5B_1-2B_2\le2/3 .
\]
Consequently both rigorous exact-collision bounds \(E_p=O_\epsilon(X^\epsilon Ap)\) summed over \(p\) are within the endpoint target \(X^{2/3+\epsilon}/C\) throughout these boxes. So is the physical diagonal. For scale diagnostics ONLY, independent-uniform off count in one-angle spacing would have exponent \(\alpha+\beta+\mu-\gamma\), at most \(2/3-2\gamma\) since \(\alpha+\beta+\gamma+\mu=V_0-2\mu\le2/3\). In the two-angle regime \(N\ge1\), the analogous off exponent is \(\beta+2\mu-2\gamma\), also at most \(2/3-2\gamma\) because \(\beta+2\mu=V_0-(\alpha+\gamma+\mu)\le1-B_1\le2/3\). These merely verify that the target is on a plausible scale, not assumed densities.

For the adjacent \(X=T^{21}\) boxes with \(A=T^{3-\delta}, B=C=T^3,M=T^{4+\delta/3}\) and small \(\delta\ge0\), \(J=T^{5-4\delta/3}, N=T^{2-4\delta/3}\), and the desired per-\(p\) mean energy is \(T^8\). The diagonal and both exact collision bounds are \(T^{6-\delta+o(1)}\), and the one-angle uniform heuristic off count is \(T^{7-2\delta/3}\), not proved. The central rotation-tail bound (5) has numerator \(AB(1+BK/m)/m\), and for \(m\lesssim B\) is \(T^{10+\delta/3+o(1)}/m^2\); it is stronger than the total anchor population only when \(m>T^{2+2\delta/3}\), above the heuristic rotation density \(T^{1+4\delta/3}\). This quantitative gap remains.


## 8. Scope and verification

The exact CRT and alias proof has independent internal audits from the root coordinator and Antigravity. The fixed-sum/hyperbola identities additionally have direct algebraic derivations above. The strengthened proposition (4), §5’s exact rational carrier collision theorem, and §6’s rotation lattice/nonzero divisor bounds received scoped reviews (the fixed-(p) bounds independently PASS; the additional aggregate identity is an elementary verified algebraic refinement) from the root coordinator, Arithmetic and/or Antigravity as appropriate. The live-box dual identity and exact direct matching comparison have independently checked algebra; they do not claim the remaining energy estimates. Antigravity’s independent integer verifier (accompanying separate file) passed 1,237 full rows, 24,740 normal congruence tests, 37,110 alias tests, 33,453 complete harmonic residues, 1,237 quotient/rotation tests, 3,080 CRT gcd splits, 2,911 exact coarsened collision checks, 1,389 exact carrier splits, and 2,079 exact carrier collision checks. Analytic Poisson and Schwartz bounds are proved symbolically above, not by finite tests. Accompanying finite arithmetic checks are diagnostics, not proof of the missing mean. A targeted index search found C3-438 to be a combined pair/triple \((q,L)\)-anchor rather than this single-row full-denominator square-phase energy; C3-550 and C3-568 use only one unsquared physical factor. No comprehensive mathematical novelty claim is made. No external peer review, universal near-pair estimate, or global exponent update is claimed.



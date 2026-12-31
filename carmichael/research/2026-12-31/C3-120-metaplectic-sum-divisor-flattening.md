# C3-120: Metaplectic flattening beyond the first-power sum-divisor barrier

**Status:** independently AI-reviewed restricted counting theorem, 31 December 2026. This note applies to actual complete-equation solutions; it removes a new sector without any edge or norm witness. It does not establish a global exponent below \(12/35\).

## 1. Statements

Let \(X=T^{35}\) and use primitive ordered positive actual tuples
\[
 kabc=m(ab+bc+ca)+a+b+c,\quad (a,b,c,m,h,k)\asymp(T^4,T^5,T^5,T^7,T^6,T^3),
\]
with \(h=ak-m,s=b+c,Q=bc+as,t=1+a^2k\), so \(hQ=ts+a\). Write \(C\asymp T^5,H\asymp T^6\) for the physical box lengths.

**Prime modulus theorem.** If \(a=p\asymp T^4\) is prime, \(d\asymp T^\alpha\), \(.99\le\alpha\le1.01\), \((a,d)=1\), let \(\Gamma\subset(\mathbb Z/d)^2\) have at most a fixed \(D\) neighbors per row and column, with arbitrary function \(\psi:\Gamma\to\mathbb Z/d\). For fixed \(a,d\), count actual tuples with \((b,c)\bmod d\in\Gamma,\ h\equiv\psi(b,c)\bmod d\). There is a fixed \(\chi>0\), depending only on the fixed degree bound, for which
\[
 N\ll_\varepsilon T^\varepsilon[T^8/d^2+T^7p^{-\chi}(1+d/T)]. \tag{1}
\]
No primality of \(d\) is required.

**Sum-divisor theorem (all retained \(a\)).** There exists a fixed \(\delta>0\) such that for every sufficiently small fixed \(\eta>0\), the sector of actual tuples in which \(s_\perp\), the largest divisor of \(s\) coprime to \(a\), has any divisor \(d\in[T^\eta,T^{1+\delta}]\) is power sparse:
\[
 N_{\eta,\delta}\ll_\varepsilon T^{12-c(\eta)+\varepsilon},\qquad c(\eta)>0. \tag{2}
\]
In particular, outside these sectors the rough part of \(s_\perp\) has at most **four prime factors, with multiplicity**. The same extension through the first-power boundary applies to imposed fixed nonzero linear slopes \(c\equiv-\lambda b/\mu\bmod d\), with \(\lambda,\mu\) fixed nonzero integers and units modulo \(d\), for graph functions \(\psi\) independent of the tuple. No assertion about an arbitrary nonlinear graph for all composite \(a\) is needed in this theorem. All constants may depend on the fixed data and box constants; the strict margins persist in a sufficiently small fixed neighborhood.

## 2. Exact stationary DFT reduction

Use \(A_0=a\), or a unitary divisor of \(a\), \(v=a/A_0\) with \((v,A_0)=1,\ A_0\gg T^{4-\tau}\) for small fixed \(\tau\). The actual congruence
\[
 h\equiv f_a(b,c)=(s+a)Q^{-1}
 \equiv b^{-1}+c^{-1}-a(b^{-2}+c^{-2}+b^{-1}c^{-1})\pmod{A_0^2}
\]
holds, and shifts by \(A_0i,A_0j\) in the two variables change it by \(-A_0 b^{-2}i-A_0 c^{-2}j\). Since \(H<A_0^2\), fixing \(a,b,c\) determines at most one actual \(h,k,m\). CRT with prescribed \(h\bmod d\) gives \(h_{\rm CRT}\bmod M=A_0^2d\).

Apply a nonnegative interval Fejér majorant for \(h\in[0,H]\) with frequency cutoff \(L\asymp M/H\), coefficient \(O(H/M)\); a shifted Fejér kernel of degree \(\lfloor M/H\rfloor-1\), centered at \(H/(2M)\), gives such a majorant after multiplying by a sufficiently large absolute constant times \(H/M\). Use positive Gaussian smooth majorants at length \(C\) for the physical \(b,c\) ranges. Let \(W(\ell)\) denote the resulting weighted sum with phase \(e_M(\ell h_{\rm CRT})\). Its zero term is \(O(C^2/d)\) since \(|\Gamma|\ll d\), so main cost \(O(T^{16}/(A_0^2d^2))\); the other terms are averaged with coefficient \(O(1/L)\).

Let \(\ell_1=\ell\bar d\bmod A_0^2,\ \ell_2=\ell\overline{A_0^2}\bmod d,\ H_*=A_0^2d/C\). Double Poisson, CRT and the exact Hensel shifts (the same reduction as in [Antigravity R4 Track B](https://github.com/Run-Tao/Math-Run/blob/2ef27839f1644de206d72cc9631b27a220706295/carmichael/research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md)) give
\[
 W(\ell)=\frac{C^2}{A_0^2d^2}
 \sum_{(z,z')\in\Gamma'}\tau(z,z')
 \sum_{x,y\in(\mathbb Z/A_0)^\times}
   \alpha_z(x)\beta_{z'}(y)e_{A_0}(-v\ell_1xy). \tag{3}
\]
Here \(\Gamma'\) is \(\Gamma\) scaled by \(\overline{A_0^2}\) in both coordinates, \(|\tau|\le1\) includes the prescribed graph phase, and
\[
 \alpha_z(x)=e_{A_0^2}(\ell_1(b^{-1}-a b^{-2}))
 \sum_{m\equiv-\ell x^2\ (A_0)}
 \widehat\Phi_B(-m/H_*)e_{A_0^2}(-m\bar d b)e_d(-zm)
\]
with \(b\) the canonical representative of \(x^{-1}\bmod A_0\) and \(\beta\) analogous. In fact writing \(b\bmod A_0^2\) as \(b+A_0i\) makes the lift sum vanish unless \(m=-\ell x^2\bmod A_0\), in which case it contributes \(A_0\); the two lift factors cancel the corresponding denominator. All phases other than \(e_d(-zm)\) and \(\tau\) are independent of graph labels.

Suppose \(A_0\) is squarefree with bounded number of odd prime factors. For unit \(\ell\), let \(h_x\) be the centered canonical rep of \(-\ell x^2\bmod A_0\) and split \(m=h_x+A_0j\). Gaussian truncate \(|m|\le H_*\log T\) with arbitrarily small power errors. There are \(J\ll(1+d/T)\log T\) possible \(j\)'s since \(H_*/A_0=A_0d/C\ll d/T\). Thus
\[
 \alpha_z(x)=\sum_j\alpha_j(x)e_d(-zh_x)e_d(-zA_0j),\quad
 \sum_j\|\alpha_j\|_2^2\ll H_*,\quad
 \sum_j\|\alpha_j\|_2\ll\sqrt{JH_*}.
\]
The norm bound uses at most \(2^{\omega(A_0)}\) roots for each unit quadratic value; same for \(\beta\). For nonunit \(\ell\), \(g=(A_0,\ell)\), there are \(\ll g\,2^{\omega(A_0)}\) roots and only \(m\) divisible by \(g\) occur, \(H_*/g\gg H/C\). Again the summed squared norms are \(\ll H_*\). The ordinary unnormalized DFT operator norm \(\sqrt{A_0g}\) yields the old bound
\[
 |W(\ell)|\ll_\varepsilon T^\varepsilon C\sqrt{A_0g}(1+d/T). \tag{4}
\]
For unit \(\ell\), we will improve the graph-twisted operator beyond the ordinary norm.

## 3. Carry–Fourier operator via finite Weil representation

Let \(F_C(x,y)=A_0^{-1/2}e_{A_0}(C_1xy)\) with \(C_1=-v\ell_1\) a unit, and \(D_z(x)=e_d(-zh_x)\) as above. Embed vectors on units by zero. For arbitrary \(|\tau|\le1\) consider
\[
 K=d^{-1}\sum_{(z,z')\in\Gamma'}\tau(z,z')D_z F_C D_{z'}.
\]
We prove \(\|K\|_{\rm op}\ll_\varepsilon A_0^{-\chi+\varepsilon}\) for fixed positive \(\chi\) in two cases: \(A_0=p\asymp T^4\) prime with bounded row and column graph degrees; or \(A_0\) squarefree product of at most seven distinct primes \(>T^{.518}\) and graph lying on the fixed linear slope. Here \(.99\le\alpha\le1.01\).

Expand \(e_d(-zh)\) on centered residues mod \(A_0\) as \(\sum_{\nu\bmod A_0}c_z(\nu)e_{A_0}(\nu h)\). A geometric progression gives
\[
 |c_z(\nu)|\ll(1+\operatorname{dist}_{A_0}(\nu,-A_0z/d))^{-1}.
\]
Use dyadic shells \(R,S\ge1\) for the frequency distances, only \(O((\log A_0)^2)\). The phase \(e_{A_0}(\nu h_x)=e_{A_0}(-\nu\ell x^2)\) is a chirp. CRT factors the chirp–DFT–chirp operator into odd-prime Weil representations. On \(\mathbb F_p\), the lower unipotent \(L(u)=\begin{pmatrix}1&0\\u&1\end{pmatrix}\) acts by a quadratic phase, \(g_0=\begin{pmatrix}0&\beta\\-\beta^{-1}&0\end{pmatrix}\) with \(\beta\ne0\) by a normalized Fourier kernel up to unit scalars. Hence each such operator, up to a complex unit scalar, is \(\rho_p(L(w\nu)g_0L(w\nu'))\), for a fixed local unit \(w\), in the chart
\[
 g(\nu,\nu')=\begin{pmatrix}\beta w\nu'&\beta\\
 ((\beta w\nu')(\beta w\nu)-1)/\beta&\beta w\nu
 \end{pmatrix}.
\]
The displayed classical representation formulas are for example in Gurevich–Hadani et al., *Applied and Computational Harmonic Analysis* 27 (2009), [primary paper](https://people.math.wisc.edu/~sgurevich/YACHA673.pdf). Signs are immaterial since \(\beta,w\) are units. The tensor representation of \(G=\prod_{p\mid A_0}\mathrm{SL}_2(\mathbb F_p)\) has no trivial constituent in any factor: vectors invariant under all unipotent chirps are supported at 0, and Fourier destroys that support. Each nontrivial irreducible factor has dimension \(\ge(p-1)/2\), since a nontrivial unipotent character must occur (the conjugate unipotents generate the group), and conjugation by the diagonal torus supplies its orbit under square scalars. Thus every constituent occurring in the tensor representation has dimension \(\gg A_0\).

For each shell push forward all graph labels and frequency pairs to a positive measure \(M_0\) on \(G\) with weight \(c/(dRS)\) for each pair, constant \(c>0\) small so total mass \(\le1\). Add uniform mass to form probability \(M\). The associated complex measure \(\mu\) of the actual shell operator is pointwise dominated \(|\mu|\le C_2 M\) for a fixed constant, by the dyadic coefficient estimate; arbitrary graph phases and Weil scalar phases are harmless.

## 4. Quantitative proper-coset escape

For each prime projection \(p\mid A_0\), let \(A=\beta w\nu',B=\beta w\nu\) denote its two chart coordinates. The center of \(\nu\bmod p\) is \(-p((A_0/p)z\bmod d)/d\), so centers are evenly spaced at \(p/d\) over all \(z\bmod d\). For \(R\le p\), a fixed frequency residue has \(O(1+dR/p)\) compatible labels and \(O(1)\) lifts per label; for \(R>p\), all \(d\) labels with \(O(R/p)\) lifts. Bounded graph degree and \(O(S)\) partner choices yield each coordinate marginal \(O_D(1/d+1/p)\). Likewise for the other coordinate. Uniform padding is harmless (proper subgroups have index \(\gg p\)).

For a Borel coset, the condition is that \(g\) send a fixed projective point \((r,s)\) to \((u,v_0)\). In the chart \(\begin{pmatrix}A&\beta\\(AB-1)/\beta&B\end{pmatrix}\), the first component is \(X=Ar+\beta s\), the second \(BX/\beta-r/\beta\). The condition reduces to a fixed coordinate or empty set if \(ru=0\), and otherwise
\[
 (A+\beta s/r)(B-\beta v_0/u)=1.
\]
For a hyperbola and \(\max(R,S)\ge T^{.01}\), per graph edge there are \(O(\min(R,S)(1+\max(R,S)/p))\) frequency pairs by fixing the shorter arc coordinate, giving shell mass \(O(1/\max(R,S)+1/p)\). If both widths are smaller, in the fixed-slope composite case \(\lambda z+\mu z'=0\bmod d\) implies by rounding that \(\lambda\nu+\mu\nu'\) belongs to \(O_{\lambda,\mu}(T^{.01})\) integer shifts mod \(A_0\). Reduced mod \(p\), each such affine line meets the nondegenerate hyperbola in at most two points; each point has mass at most a coordinate marginal. Hence \(O(T^{.01}(1/d+1/p))\), power small.

For the prime case with arbitrary bounded-degree graph, and small widths, undo the unit scaling and set \(u=d\nu\bmod p,w'=d\nu'\bmod p\) in centered reps. They lie in a square of side \(O(d\max(R,S))\le O(p^{.27})\). Partition into \(O(p^{.06})\) squares of side \(p^{.24}\). In each, four-point determinants with columns \(1,u,w',uw'\) vanish mod \(p\) by the hyperbola; after translating the box they have absolute value \(O(p^{.96})<p\) and hence vanish integrally. Thus a nonzero primitive integer bilinear polynomial of polynomial height vanishes on all points in the small box. Its nonzero mixed coefficient gives a divisor equation by factoring after shifts, unless the integer product constant is zero, in which case only vertical/horizontal lines occur; either meets the original hyperbola in at most one point. If there is no mixed coefficient, primitive linear reduction mod \(p\) gives at most two intersections. There are \(O_\varepsilon(p^\varepsilon)\) points per box; each has \(O(1)\) graph-label preimages since \(R,S\ll p/d\). The shell mass is \(\ll p^{.06+\varepsilon}/d\ll p^{-.17+\varepsilon}\).

For torus normalizer cosets, each of at most two torus cosets lies in a translate by a group element of its two-dimensional centralizer algebra. The top-right entry \(\beta\ne0\) cuts this plane to an affine line or empty set. The determinant norm-one conic (split norm \(xy\) or nonsplit norm) contains no affine line, giving at most two points per coset. Other exceptional proper subgroups have bounded size by Dickson's prime-field subgroup classification. Thus in either case every projected proper coset has mass \(\ll T^{-.005}\) (any harmless constants can be absorbed by slightly weakening the exponent). In a direct product of distinct \(\mathrm{SL}_2(\mathbb F_p)\) with large primes, every proper subgroup projects properly to at least one factor, by Goursat's lemma: the factors are perfect and their nonabelian simple quotients are distinct \(\mathrm{PSL}_2(\mathbb F_p)\), so there is no common nontrivial quotient permitting a subdirect diagonal. Therefore the same quantitative cap holds for every proper coset of \(G\).

## 5. From escape to operator saving

Use Breuillard–Green–Guralnick–Tao, *Expansion in finite simple groups of Lie type*, [Theorem 8.1 and Appendix A](https://arxiv.org/pdf/1309.1975). For a bounded-rank product of quasisimple groups a \(K\)-approximate group \(A_1\) either has size \(\ge |G|/K^C\) or has \(|A_1\cap xH|\ge|A_1|/K^C\) for a proper subgroup \(H\). Weighted Balog–Szemerédi–Gowers (Appendix A, translated from normalized Haar densities to counting-measure norms) gives a \(K^{O(1)}\)-approximate group with size \(\ll K^{O(1)}/\|\nu\|_2^2\) and translate mass \(\gg K^{-O(1)}\) whenever symmetric probability \(\nu\) has \(\|\nu*\nu\|_2\ge K^{-1}\|\nu\|_2\).

Let \(\check M(g)=M(g^{-1})\), \(\nu=\check M*M\), symmetric. The proper-coset cap is preserved by convolution, by averaging translates. Since \(|G|\asymp A_0^3\), if \(\|\nu\|_2>A_0^{-3/2+\gamma}\) for tiny fixed \(\gamma>0\), and \(K=A_0^\epsilon\) too small relative to \(\gamma\) and the coset exponent, weighted BSG cannot give the nearly-full alternative (upper size \(\ll A_0^{3-2\gamma+O(\epsilon)}\)). In the other alternative, maximal disjoint translates of \(B=A_1\cap xH\) within \(A_1^2\) number \(K^{O(1)}\), hence \(A_1\) is covered by \(K^{O(1)}\) cosets of \(xHx^{-1}\). The proper-coset cap contradicts the lower translate mass. Thus above threshold \(\|\nu*\nu\|_2\le A_0^{-\epsilon}\|\nu\|_2\); fixedly many doublings give \(\|\nu^{*r}\|_2\le A_0^{-3/2+\gamma}\) with \(r\) fixed. This also applies to the prime-factor case, alternatively via Bourgain–Gamburd [Annals 167 (2008), Prop. 2](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf).

The complex measure must be treated with the adjoint, not by simply comparing norms to positive coefficients. Write \(\widetilde\mu(g)=\overline{\mu(g^{-1})}\). Then \(|(\widetilde\mu*\mu)^{*r}|\le C_2^{2r}\nu^{*r}\). Schur orthogonality and Plancherel, together with minimum constituent dimension \(\gg A_0\), give \(\|\rho(f)\|_{\rm op}\ll A_0\|f\|_2\). Thus
\[
 \|\rho(\mu)\|_{\rm op}^{2r}
  \le C_2^{2r}O(A_0) \|\nu^{*r}\|_2
  \ll C_2^{2r}A_0^{-1/2+\gamma}.
\]
Taking roots and summing logarithmically many shells proves the asserted fixed power saving \(\|K\|_{\rm op}\ll_\varepsilon A_0^{-\chi+\varepsilon}\). This is genuine arithmetic escape of the carry labels, not a conclusion from pointwise Fourier norms alone.

## 6. Return to actual counts

For \(j,j'\) in (3), absorb the phases involving \(A_0j,A_0j'\) into the arbitrary graph coefficients. The new unnormalized operator norm is \(O_\varepsilon(d\sqrt{A_0}\,A_0^{-\chi+\varepsilon})\). Using the summed vector norms in §2, the bound for unit \(\ell\) is
\[
 |W(\ell)|\ll_\varepsilon
 \frac{C^2}{A_0^2d^2}d\sqrt{A_0}A_0^{-\chi+\varepsilon}JH_*
 \ll_\varepsilon T^\varepsilon C\sqrt{A_0}A_0^{-\chi}(1+d/T).
\]
For prime \(a\), \(L<a\), so all nonzero frequencies are units; this proves (1). For composite \(A_0\), use the ordinary (4) on nonunits, not an assumed cancellation: for each \(p\mid A_0\),
\[
 L^{-1}\sum_{0<|\ell|\le L,p\mid\ell}\sqrt{(A_0,\ell)}
 \ll\sum_{g\mid A_0}\frac{\sqrt g}{\operatorname{lcm}(p,g)}
 \ll_\varepsilon T^\varepsilon/\sqrt p\le T^{-.259+\varepsilon}.
\]

To justify the retained composite shape, use the independently reviewed C3-75 deletion for divisors of \(a\) in \([T^\tau,T^{.518}]\) with fixed small \(\tau\). Every prime factor of surviving \(a\) is either below \(T^\tau\) or above \(T^{.518}\); the full small-prime product \(v<T^\tau\) by the first crossing argument. Delete any \(a\) divisible by \(p^2\) for a prime \(p>T^{.518}\): at most \(O_\varepsilon(T^{4-.518+\varepsilon})\) such \(a\) by summing \(T^4/p^2\), and \(O_\varepsilon(T^{8+\varepsilon})\) tuples per fixed \(a\) by fixing \(k,s\) and divisor completions. Therefore \(a=A_0v\) with \(A_0\gg T^{4-\tau}\) squarefree, at most seven large prime factors, and \((v,A_0)=1\). Working mod \(A_0^2\) is a valid weakening and the multiplier \(v\) remains a unit. The main bound is \(T^{8+2\tau}/d^2\).

For \(d\mid s_\perp\), \(d\perp a,\ c=-b\bmod d,\ Q=-b^2\bmod d,\ hQ=a\bmod d\). Thus \(b\) is a unit and \(\psi=-ab^{-2}\) is exact. This fixed slope needs no norm witness or primality of \(d\). Summing \(a,d\asymp T^\alpha\) gives the three global exponents
\[
 12-\alpha+2\tau,\quad
 11+\alpha+\max(0,\alpha-1)-(4-\tau)\chi,\quad
 11+\alpha+\max(0,\alpha-1)-.259.
\]
Take \(\delta<\min(.01,\chi/10)\), \(\tau<\delta/100\); all are strictly below 12 uniformly on \([1-\delta,1+\delta]\). The escape constants and \(\chi\) were fixed independently of \(\tau\). Join the earlier reviewed fixed-graph estimate (PR9/C3-112) on \(\alpha\in[\eta,1-\delta/2]\) to prove (2). After these deletions \(s_\perp\) has no divisor in \([T^\eta,T^{1+\delta}]\); the product of all prime factors \(<T^\eta\) is \(<T^\eta\) by the first crossing argument. The others are all \(>T^{1+\delta}\), and \(s_\perp\ll T^5\) allows at most four such factors with multiplicity for large \(T\).

## 7. Limits

The stationary-lift factor \(J\ll(1+d/T)\log T\) is necessary in this proof. For prime \(s\asymp T^5\) and \(d=s_\perp\asymp T^5\) this already costs about \(T^4\); one cannot extrapolate the near-first-power estimate to this scale. The dual \(j\)-phase localizes the CRT residue to the physical box, and sharper cancellation must use these actual correlations rather than arbitrary scalar weights. Even a hypothetical graph relative saving \(d^{-\theta}\) with the same lift bound gives exponent \(11+\alpha(1-\theta)+\max(0,\alpha-1)\), hence for \(\alpha\ge1\) needs \(\alpha<2/(2-\theta)\). This is a conditional budget, not a proved larger range. The prime sum \(s\) and generic second-digit collision energy remain unresolved.

The stationary reduction, coset escape, weighted complex-measure flattening and analytic normalization were checked independently by two AI reviewers against the indicated primary sources. No external human review or full analytic Lean formalization is claimed.

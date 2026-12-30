# C3-74 — Aggregate even moments for all squarefree moduli

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** This extends the prime-modulus \(\mathrm{Sp}_4\) correlation theorem to an average over all squarefree \(h\), without factorability or a tiny-coprime-factor restriction. The proof includes local degeneracy at primes dividing \(n\), \(k\), and the exceptional frequency polynomials. The resulting dense-wing bound does not improve the hard boundary \(K=\sqrt H\). This note depends on the independently reviewed generic \(\mathrm{Sp}_4\) theorem.

## 1. Statement

Let \(L\ge2\) be fixed, \(h\asymp H\) range over squarefree positive integers, \(1\le K\ll H\), and \(n\ne0\) be fixed with \(|n|\ll R\), \(R\ge1\). All scales and frequency heights are polynomially bounded in \(X\). Let
\[
K_h(k;-n,r)=h^{-1/2}\sum_{\substack{x\bmod h\\(1+kx^2,h)=1}}
e_h\!\left(\frac{-nx}{1+kx^2}+rx\right),
\]
where the fraction denotes modular inversion. This is real by \(x\mapsto-x\). Let \(r\) range over an interval or subset of integers in \([-C R,C R]\) for a fixed constant \(C\). For the moment omit the at most three integer exceptional values
\[
r=0,\qquad r=n,\qquad n+8r=0.
\]
For arbitrary bounded coefficients \(\beta_h(r)\) and \(\gamma_h(k)\), put
\[
F_h(k)=\sum_r\beta_h(r)K_h(k;-n,r),\qquad
D_h(n)=\sum_{k\asymp K}\gamma_h(k)F_h(k).
\]
The coefficients \(\beta_h\) may depend on \(h,n\), but not on \(k\). Then
\[
\boxed{\sum_{\substack{h\asymp H\\h\ \mathrm{squarefree}}}
\sum_{k\asymp K}|F_h(k)|^{2L}
\ll_{L,\varepsilon}X^\varepsilon(HKR^L+H^{3/2}R^{2L}).}
\tag{1}
\]
Consequently
\[
\boxed{\sum_{\substack{h\asymp H\\h\ \mathrm{squarefree}}}|D_h(n)|
\ll_{L,\varepsilon}X^\varepsilon HKR
\left(R^{-L}+\frac{\sqrt H}{K}\right)^{1/(2L)}.}
\tag{2}
\]
The omitted integer axes can be restored at total cost \(O_\varepsilon(HKX^\varepsilon)\) to the left hand side of (2). Neither bound requires \(k\) to be a unit, nor \(h\) to be coprime to \(n\). The assertions also hold for an arbitrary subset of the moduli, since the proof uses upper bounds for nonnegative sums.

## 2. Local estimates and CRT

The Chinese remainder theorem factors the normalized sum over the prime factors \(p\mid h\), with \(n,r\) multiplied by the same unit depending on \(p,h\). This rescaling preserves all congruence degeneracies below. For a prime \(p\):

- If \(p\mid k\), the local trace is exactly \(\sqrt p\) if \(r\equiv n\bmod p\) and zero otherwise.
- If \(p\nmid kn\), the normalized trace is bounded by an absolute constant. For odd \(p\) this follows from the simple poles of the nontrivial rational phase; the finitely many small primes are harmless.
- If \(p\mid n,\ p\nmid k\), and \(p\nmid r\), the complete linear additive sum vanishes, and removing at most two excluded residues gives a bound \(2/\sqrt p\). If \(p\mid n,r\), the bound is \(\sqrt p\).

A product of fixed constants per prime dividing a polynomial-height integer is absorbed by \(X^\varepsilon\), with \(\varepsilon\) rescaled if necessary.

### Paired tuples, directly on the incomplete \(k\)-interval

For any fixed \(h,k\), set \(d=(h,k)\) and \(g=(h/d,n)\). Since \(h\) is squarefree, \(d,g\) are coprime. The local pointwise estimates give
\[
\sum_r |K_h(k;-n,r)|^2
\ll_\varepsilon X^\varepsilon d\sum_{e\mid g}\frac{e^2}{g}
\#\{r:e\mid r,\ r\equiv n\pmod d\}.
\]
Here the \(g\)-factor is expanded using
\(\prod_{p\mid g}(p\mathbf1_{p\mid r}+p^{-1})=
\sum_{e\mid g}(e^2/g)\mathbf1_{e\mid r}\).
The omitted integer \(r=n\) is essential: since \(e\mid n\), every counted \(r\) satisfies \(de\mid r-n\ne0\). Thus there are no such \(r\) unless \(de\ll R\), and in that case their number is \(O(R/(de))\). We obtain, uniformly,
\[
\sum_r |K_h(k;-n,r)|^2\ll_\varepsilon X^\varepsilon\frac{R}{g}\sum_{e\mid g}e
\ll_\varepsilon R X^\varepsilon.
\tag{3}
\]
Call a \(2L\)-tuple of integer frequencies *paired* if every distinct integer occurs with even multiplicity. Its absolute contribution at fixed \(k,h\) is bounded by a constant depending on \(L\) times \((\sum_r|K_h|^2)^L\), by matching equal entries into \(L\) unordered pairs. With bounded coefficients, summing over the actual \(k\)-interval and \(h\) gives \(O_\varepsilon(HK R^L X^\varepsilon)\). This avoids the usual complete-\(k\) diagonal loss.

## 3. Offpaired complete correlations averaged over moduli

For a globally offpaired tuple \(\boldsymbol r=(r_1,\ldots,r_{2L})\), define the nonzero integer
\[
D=30 n\prod_i r_i(r_i-n)(n+8r_i)
\prod_{\substack{i<j\\r_i\ne r_j}}(r_i-r_j).
\]
The excluded integer axes ensure that this is nonzero; its height is polynomially bounded in \(X\). The factor 30 incorporates primes \(2,3,5\).

For any integer \(j\), define
\[
C_h(j;\boldsymbol r)=\sum_{k\bmod h}e_h(j k)\prod_{i=1}^{2L}K_h(k;-n,r_i).
\]
If \(p\nmid D\), all local parameters are generic for the rank-four theorem and distinct integer frequencies remain distinct modulo \(p\). Some multiplicity is odd. By the independently reviewed \(\mathrm{Sp}_4\) product-monodromy theorem, the corresponding tensor has no invariants, using the central element \(-I\) on an odd tensor power. The local complete correlation is \(O_L(\sqrt p)\) for every additive twist \(j\). Indeed a nontrivial additive rank-one twist cannot produce invariants from a representation of a connected semisimple product group, and the conductors are uniformly bounded for the fixed \(L\). At \(k=0\) the local contribution vanishes, since \(p\nmid r_i-n\) for every \(i\).

For the bad primes we use only the local estimates above, not geometric monodromy. If \(p\mid D,\ p\nmid n\), the \(k\ne0\) part of the complete correlation is \(O_L(p)\); the \(k=0\) term is zero unless *all* \(r_i\equiv n\bmod p\), when it is \(p^L\). If \(p\mid n\), let
\(m_p=\#\{i:p\mid r_i\}\). The \(k\ne0\) part is at most \(O_L(p^{1+m_p-L})\); at \(k=0\) it is zero except when \(m_p=2L\), when it is \(p^L\). Thus \(O_L(p\,p^{(m_p-L)_+})\) suffices in this case.

CRT now gives the uniform, twist-independent bound
\[
|C_h(j;\boldsymbol r)|\ll_{L,\varepsilon}X^\varepsilon\sqrt h\,\sqrt{(h,D)}
\prod_{\substack{p\mid h,\ p\nmid n\\p\mid(r_i-n)\;\forall i}}p^{L-1}
\prod_{\substack{p\mid h\\p\mid n}}p^{(m_p-L)_+}.
\tag{4}
\]

We sum this over \(h\asymp H\) and over offpaired integer tuples, uniformly even if \(j\) is chosen as a function of \(h\). Expand the first extra product on the right by choosing a squarefree divisor \(g_0\) of the primes occurring there. Its weight is \(g_0^{L-1}\), and it forces \((g_0,n)=1,\ g_0\mid r_i-n\) for all \(i\). Expand the second by choosing for each involved \(p\mid n\) a subset \(J\subseteq\{1,\ldots,2L\}\) with \(|J|\ge L+1\) of indices with \(p\mid r_i\), using the majorant
\[
p^{(m_p-L)_+}
\le1+\sum_{|J|\ge L+1}p^{|J|-L}\prod_{i\in J}\mathbf1_{p\mid r_i}.
\]
The simultaneous choices give pairwise coprime squarefree \(d_J\mid n\), with weight \(\prod_J d_J^{|J|-L}\) and forcing \(D_i:=\prod_{J\ni i}d_J\mid r_i\). Put \(b=g_0\prod_J d_J\); then \(b\mid h,\ b\mid D\).

For fixed \(b\) and tuple, using squarefreeness of \(h\),
\[
\sum_{\substack{h\asymp H\\h\ \mathrm{sf}\\b\mid h}}\sqrt{(h,D)}
\le\sqrt b\sum_{e\mid\operatorname{rad}(D)/b}\sqrt e\ \#\{h\asymp H:be\mid h\}
\ll_\varepsilon H X^\varepsilon/\sqrt b.
\tag{5}
\]
The last bound follows from \(\#\{h\asymp H:be\mid h\}\le O(H/(be))\) whenever there are any such positive \(h\); \(\tau(D)\ll_\varepsilon X^\varepsilon\) uniformly for nonzero polynomial-height \(D\).

It remains to sum over tuples, after inserting (5). Their necessary integer congruences are \(r_i\equiv n\pmod{g_0}\) and \(D_i\mid r_i\). Because \(r_i\ne n\) and \(r_i\ne0\), the count is zero unless respectively \(g_0\ll R\) and \(D_i\ll R\). Under those restrictions the separate interval counts and their geometric mean give
\[
\#\{r_i\}\ll \min(R/g_0,R/D_i)\le R/(g_0D_i)^{1/2}.
\]
We intentionally do not assume equidistribution modulo \(g_0D_i\). Their product bounds the tuple count by
\(O_L(R^{2L} g_0^{-L}\prod_J d_J^{-|J|/2})\).
Combining with the expansion weights and \(b^{-1/2}\), the remaining factors are
\[
g_0^{-3/2}\prod_J d_J^{|J|/2-L-1/2}.
\]
The sum over \(g_0\) is absolutely convergent; every exponent on \(d_J\) is at most \(-1/2\), and there are at most \(O_L(1)^{\omega(n)}\ll_\varepsilon X^\varepsilon\) mutually coprime divisor assignments. Bounding over all tuples rather than just offpaired ones is permissible after (5), where the divisor factor is already bounded uniformly for the original offpaired tuples. Thus
\[
\boxed{\sum_{\substack{h\asymp H\\h\ \mathrm{sf}}}
\sum_{\boldsymbol r\ {\rm offpaired}}
|C_h(j_h;\boldsymbol r)|\ll_{L,\varepsilon}
H^{3/2}R^{2L}X^\varepsilon}
\tag{6}
\]
for arbitrary twists \(j_h\). No smoothness or factorability of the modulus is used.

## 4. Completion and the actual moment bound

Choose a fixed nonnegative smooth majorant \(\Phi(k/K)\) for the dyadic \(k\)-interval. Expanding the \(2L\)-th power (complex coefficients may be conjugated in the second half, while the traces are real) and separating paired tuples, (3) bounds the paired part directly by \(O_\varepsilon(HKR^L X^\varepsilon)\).

For offpaired tuples, the exact Poisson formula for the periodic product is
\[
\sum_k\Phi(k/K)\prod_i K_h(k;-n,r_i)
=\frac K h\sum_{j\in\mathbb Z}\widehat\Phi(jK/h)C_h(j;\boldsymbol r)
\]
up to irrelevant sign convention for \(j\). On \(h\asymp H\) the weight absolute value is bounded by
\(O_A((1+|j|K/H)^{-A})\), uniformly. As \(K\ll H\), its sum over \(j\) is \(O(H/K)\). Use (6) for each \(j\) and the factor \(K/H\) to bound the offpaired part by \(O_\varepsilon(H^{3/2}R^{2L}X^\varepsilon)\). This proves (1). Finally Hölder over the \(\ll HK\) pairs \((h,k)\) gives
\[
\sum_h |D_h(n)|\ll (HK)^{1-1/(2L)}
\left(\sum_h\sum_{k\asymp K}|F_h(k)|^{2L}\right)^{1/(2L)},
\]
which is (2).

For each omitted integer axis \(r=0,n,-n/8\), the crude bound
\(|K_h(k;-n,r)|\ll_\varepsilon X^\varepsilon\sqrt{(h,kn)}\)
follows from the local estimates. Averaging over \(h\) for fixed \(k,n\) by the divisor expansion gives \(O_\varepsilon(HX^\varepsilon)\); summing \(k\) restores the axis at \(O_\varepsilon(HKX^\varepsilon)\). This axis correction concerns (2), not the unrestricted higher moment (1).

## 5. Full joint \(n,r\) moment with arbitrary bounded coefficients

The same method admits a stronger version, with \(n\) also inside the \(k\)-sum. Let \(1\le N\ll R\), \(0<|n|\ll N,\ |r|\ll R\), and
\[
n r(r-n)(n+8r)\ne0.
\]
For an arbitrary bounded coefficient \(\zeta_h(n,r)\) supported on any subset of this box, set
\[
\mathcal F_h(k)=\sum_{n,r}\zeta_h(n,r)K_h(k;-n,r),\qquad M_0=NR.
\]
Then the following joint estimate holds:
\[
\boxed{\sum_{\substack{h\asymp H\\h\ \mathrm{sf}}}\sum_{k\asymp K}
|\mathcal F_h(k)|^{2L}
\ll_{L,\varepsilon}X^\varepsilon(HK M_0^L+H^{3/2}M_0^{2L}).}
\tag{7}
\]
Here \(N\ll R,\ K\ll H\), all heights polynomially bounded in \(X\), and \(L\ge2\) fixed. In particular, for bounded \(\gamma_h(k)\),
\[
\boxed{\sum_{h\asymp H,\mathrm{sf}}\left|\sum_{k\asymp K}\gamma_h(k)\mathcal F_h(k)\right|
\ll_{L,\varepsilon}X^\varepsilon HK M_0(M_0^{-L}+\sqrt H/K)^{1/(2L)}.}
\tag{8}
\]

**Proof.** Pair parameter tuples by their simultaneous-sign classes \((n,r)\sim(-n,-r)\); the trace is equal on each such class. The sum in (3) over \(n\) is \(O_\varepsilon(NR X^\varepsilon)\), so tuples with all class multiplicities even contribute \(O_\varepsilon(HK M_0^L X^\varepsilon)\).

For an offpaired \(2L\)-tuple \((n_i,r_i)\), define \(D\) by multiplying 30 and all its \(n_i r_i(r_i-n_i)(n_i+8r_i)\). For each two distinct simultaneous-sign classes, multiply by one nonzero integer component of \((n_i-n_j,r_i-r_j)\) and by one nonzero integer component of \((n_i+n_j,r_i+r_j)\). Both choices exist by distinctness of the classes. Then \(D\ne0\) and its height is polynomial. At every good prime \(p\nmid D\), the classes remain distinct modulo \(p\), all parameters are generic, and at least one class multiplicity is odd. The full joint \(\mathrm{Sp}_4\) theorem gives \(O_L(\sqrt p)\) for the complete product, with any additive twist.

At a bad prime \(p\mid D\), for \(k\ne0\bmod p\) the absolute product is \(O_L(p^{m_{00}/2})\), where \(m_{00}=\#\{i:p\mid n_i,r_i\}\). This uses the bounded trace for \(p\nmid n_i\), the smaller \(O(p^{-1/2})\) bound if only \(p\mid n_i\), and the \(O(\sqrt p)\) bound if both are zero. Summing \(k\ne0\) costs at most \(p\). The \(k=0\) term is zero unless \(r_i\equiv n_i\bmod p\) for every \(i\), when its size is \(p^L\). Hence, relative to the bad-prime bound \(O_L(p)\), it is enough to insert the positive extra factor
\[
1+\sum_{\varnothing\ne J\subseteq\{1,\ldots,2L\}}
p^{|J|/2}\prod_{i\in J}\mathbf1_{p\mid n_i,r_i}
+p^{L-1}\prod_i\mathbf1_{p\mid r_i-n_i}.
\]
Expand over bad primes of \(h\), choosing **at most one** of these extra terms at each prime. This assigns pairwise coprime squarefree factors \(g_0,d_J\), with \(g_0\mid r_i-n_i\) for all \(i\), and \(d_J\mid n_i,r_i\) for all \(i\in J\). Their weights are \(g_0^{L-1}\prod_J d_J^{|J|/2}\).

As before the forced squarefree product \(b=g_0\prod_Jd_J\) divides \(D\) and \(h\), so the \(h\)-average (5) supplies \(H X^\varepsilon/\sqrt b\). The extra factors remaining outside the tuple count are therefore \(g_0^{L-3/2}\prod_Jd_J^{|J|/2-1/2}\).
Put \(D_i=\prod_{J\ni i}d_J\). Necessarily \(D_i\mid n_i,r_i\), \(g_0\mid r_i-n_i\), and \((g_0,D_i)=1\). Since \(n_i\ne0\) and \(r_i-n_i\ne0\), there are no solutions unless \(D_i\ll N\) and \(D_i g_0\ll R\). Thus there are \(O(N/D_i)\) possible \(n_i\), and for each such value exactly the CRT residue class \(r_i\equiv n_i\pmod{D_i g_0}\). Its interval count is \(O(R/(D_i g_0))\), including endpoints. The total tuple count is bounded by
\[
O_L\left(M_0^{2L} g_0^{-2L}\prod_J d_J^{-2|J|}\right).
\]
Combining weights leaves
\[
g_0^{-L-3/2}\prod_J d_J^{-3|J|/2-1/2}.
\]
All exponents are strictly less than \(-1\); even sums over unrestricted positive integers converge. The number of subsets is fixed in terms of \(L\). Hence the complete offpaired correlations summed over moduli and parameter tuples are \(O_{L,\varepsilon}(H^{3/2}M_0^{2L}X^\varepsilon)\), uniformly for arbitrary \(j_h\). Smooth \(k\)-Poisson, and Hölder over \(h,k\), are exactly as in §4; this proves (7)--(8).

The exceptional integer axes may be restored to (8), at cost \(O_\varepsilon(HK N X^\varepsilon)\) for bounded coefficients, by summing the axis estimate for each \(n\). If a remaining probe weight satisfies a larger bound depending on \(w\), it is necessary to retain that factor or account for it in a weighted variant; (7)--(8) are stated for bounded weights. No smoothness of \(\zeta_h(n,r)\) is assumed.

### Arithmetic progressions in \(k\)

The proofs above apply to the progression \(k=k_0+w v\), \(v\) in an interval of length \(K'=K/w\ge1\), when \((h,w)=1\). If the argument in the trace is \(kw^2\), as in Chart I, the affine map \(v\mapsto w^2(k_0+wv)\bmod h\) is a bijection of residues. Thus the complete correlation, with an additive twist in \(v\), becomes a complete correlation in \(c=kw^2\) with a twist \(j_h\) and a phase of absolute value one. Estimate (6) and its joint version were uniform in precisely such twists. The pointwise paired bound (3) applies with \(d=(c,h)=(k,h)\).

Poisson in the progression coordinate \(v\) has prefactor \(K'/H\) and dual range \(H/K'\); its smooth Fourier weights have the same decay, including when the interval is translated. Thus replace \(K\) by \(K'\) throughout (1)--(2) and (7)--(8), as long as \(K'\ll H\). For the omitted axes on a progression the same divisor average for each individual \(k\) gives total \(O_\varepsilon(HK'X^\varepsilon)\) per \(n\) and axis.

## 6. Application and precise limitation at the Carmichael scales

In the completed Chart I, the relevant dyadic sizes are
\[
H=AM/B,\quad K=M/A,\quad R\asymp Hw/A=Mw/B,
\quad N_0\asymp AMw/(BC)\le R
\]
because \(A\le C\). Thus a fixed nonzero \(n\) in the \(N_0\)-range satisfies the lemma's size condition, and \(K\ll H\) holds throughout a neighborhood of the hard point. Bounded \(\beta,\gamma\) are exactly the weights required by the completed chart after smoothing/separating weights; a remaining \(n\)-weight \(|\alpha(n)|\ll_\varepsilon X^\varepsilon\sqrt{w(n,w)}\) is handled by summing its absolute values in \(n\). The bound above is uniform in \(n\) and the \(h\)-dependent weights. The supplied probe overheads must still be kept in the final chart estimate.

Relative to \(HKR\), (2) gives the power-saving factor
\[
R^{-1/2}+\left(\frac{A^3}{BM}\right)^{1/(4L)}.
\]
Whenever \(R\) and \(BM/A^3\) exceed a fixed power of \(X\), and the auxiliary probe/epsilon losses are chosen smaller, this is a strict gain. The lemma applies across all squarefree moduli, not only prime or factorable moduli. Even \(L=2\) already gives off-diagonal exponent \((A^3/(BM))^{1/8}\); the paired part no longer has the complete-\(k\) penalty \(H/(KR^L)\).

For a small coprime nonsquarefree part one has a weaker bounded-loss variant: write \(h=d_0h_{\rm sf}\), \((d_0,h_{\rm sf})=1\), \(h_{\rm sf}\) squarefree and \(d_0\le T^\eta\). CRT bounds each local \(d_0\)-trace by \(\sqrt{d_0}\), even without genericity. The complete \(2L\)-correlation then incurs a factor at most \(d_0^{L+1}\), and (6) with \(h_{\rm sf}\asymp H/d_0\) bounds the offpaired contribution for fixed \(d_0\) by
\(H^{3/2}d_0^{L-1/2}R^{2L}X^\varepsilon\).
Similarly (3) incurs \(d_0\) at most, so summing \(d_0\le T^\eta\) costs only \(T^{O_L(\eta)}\) in this variant. This can be combined with a separately proved large-squarepart pruning, but is not a uniform all-prime-power assertion.

At the exact hard box \(H=T^6,K=T^3,R=T^2w\), the term \(\sqrt H/K\) equals one. Therefore the new rigorous average and exceptional-prime handling enlarge the sector of valid estimates, but do **not** improve the global \(12/35\) exponent. Signed aggregate cancellation beyond this Hölder comparison remains necessary.

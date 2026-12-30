# A factorable-modulus square-sieve estimate in the critical \(T^{35}\) box

30 December 2026. Independently reviewed restricted-sector bound. No improved unrestricted exponent.

**Proposition (restricted sector).** Let \(A=T^4,\ B=C=T^5,\ M=T^7,\ K=T^3,\ H=T^6\), with fixed dyadic comparability constants. For normalized actual tuples satisfying \(t=1+ka^2,\ h=ak-m,\ Q=ab+ac+bc,\ s=b+c,\ hQ=ts+a\), assume \(a\asymp A,\ b,c\asymp B,\ m\asymp M,\ k\asymp K\), and \(h=p_1p_2\) with distinct primes \(p_1\asymp T^2,\ p_2\asymp T^4\). Their count is
\[
\boxed{O_\varepsilon(T^{12-1/100+\varepsilon}).}
\]
This estimate is only for the stated factorable sector, not all \(h\).

## 1. Complete trace input

For \(p>5\), \(N,R\in\mathbb F_p\), set
\[
K_p(k;N,R)=p^{-1/2}\sum_{\substack{x\in\mathbb F_p\\1+kx^2\ne0}}e_p(Nx/(1+kx^2)+Rx).
\]
For \(N\ne0,\ k\ne0\), Weil gives \(|K_p|\ll1\) uniformly also in \(R\); at \(k=0\) the trivial bound is \(\sqrt p\). Suppose additionally \(R\ne0,\ N+R\ne0,\ N-8R\ne0\). Then for every \(\delta\ne0,\ \lambda\in\mathbb F_p\),
\[
\sum_{k\in\mathbb F_p}K_p(k;N,R)\overline{K_p(k+\delta;N,R)}e_p(\lambda k)\ll\sqrt p. \tag{1}
\]
The two exceptional summands at \(k=0,-\delta\) individually cost at most \(O(\sqrt p)\).

For the sheaf assertion in (1), consider the degree-three map of projective lines \(\Phi(u)=Ru+Nu/(1-u^2)\). The poles \(\pm1,\infty\) are simple, hence the covering is unramified over infinity. The derivative numerator is \(Ru^4+(N-2R)u^2+(N+R)\), whose discriminant as a quadratic in \(u^2\) is \(N(N-8R)\). Thus four distinct nonzero critical points, away from the poles, have simple ramification. A nonzero critical point with \(\Phi(u)=0\) would imply \(R=-N\). The branch values are distinct, since two distinct simple ramification points over one value would require degree at least four. The connected separable degree-three cover therefore has transitive monodromy containing a transposition, namely \(S_3\). Its permutation direct image splits into the trivial part and the irreducible standard rank-two middle extension \(F\). It is tame, unramified at infinity, with a nontrivial sign quotient at each finite branch value.

On the twofold étale parameter cover \(k=-w_0^{-2}\), substitute \(x=w_0u\). The trace is the normalized additive Fourier transform of the counting function of \(\Phi\), hence of \(F\) away from \(w_0=0\), where only then the constant summand contributes. The Fourier–Deligne transform of \(F\) is geometrically irreducible and lisse on \(\mathbb G_m\). By stationary phase at infinity, the nonzero finite branch values each give the local transform of a nontrivial tame sign quotient, translated by that branch value and twisted by its Artin–Schreier phase. These have slope one; thus the Fourier transform is ramified at infinity. The original \(k\ne0\) trace family arises from relative compactly supported cohomology of this rational phase, whose pullback to the twofold étale cover is that Fourier transform. Irreducibility and lissity descend; ramification at \(k=0\) follows because an unramified sheaf would remain so after the tame pullback at \(w_0=\infty\). Its conductor is uniformly bounded. A nonzero translate cannot be geometrically isomorphic to it even after a linear Artin–Schreier twist, since the finite ramification points differ. The trace formula and Deligne's weight bounds now give (1).

Primary references: [G. Laumon, *Transformation de Fourier, constantes d'équations fonctionnelles et conjecture de Weil*, Publ. Math. IHÉS 65 (1987), §2.4](https://www.numdam.org/item/PMIHES_1987__65__131_0/); [N. M. Katz, *Travaux de Laumon*, Astérisque 161–162 (1988), Exp. 691, Theorem 2(4), Theorem 3 and local transform discussion](https://www.numdam.org/item/SB_1987-1988__30__105_0.pdf); Katz, *Exponential Sums and Differential Equations*, Annals of Math. Studies 124 (1990), §§7.4.2–7.4.4. This is a statement about the indicated specific finite-field family, not a conjectural cancellation assumption.

## 2. Poisson and square sieve

Put \(Q_0=T^{10}\). Enlarge to nonnegative smoothly weighted tuples \((a,k,h,Q)\) with the indicated scales, \(h=p_1p_2\), and \(hQ\equiv a\bmod t,\ t=1+ka^2\). Choose separate smooth majorants in \(a,k,Q\), supported on enlarged fixed dyadic intervals. The integer \(s=(hQ-a)/t\) is \(O(T^5)\); each \(a,k,s\) gives divisor-many \(h\mid ts+a>0\), so the whole enlarged set has mass \(O_\varepsilon(T^{12+\varepsilon})\). Square selection is applied to this entire nonnegative weighted set, not to an unjustified enlarged signed subsum.

Define the integer polynomial
\[
G=(hQ-a)^2+4at(hQ-a)-4t^2Q=t^2(s^2+4as-4Q).
\]
At actual points \(G=t^2(c-b)^2\) is a nonzero square. Use odd prime probes in \([P,2P]\), \(P=T^{1/100}\); the square-sieve diagonal is \(O_\varepsilon(T^{12+\varepsilon}/P)\) and the remaining bound is the mean absolute signed off-diagonal \(C(w)\), \(w=\ell r\) distinct probes. Every nonzero square \(G\) has polynomial size and only \(O(\log T/\log P)\) probe divisors. Negative or zero values in the enlarged set may stay in the squared character moments. Since \(h\)'s prime factors are much larger than \(P\), \((h,w)=1\). If a probe divides \(t\), then \(hQ\equiv a\bmod t\) gives \(G\equiv0\) modulo that prime, and the corresponding signed summand vanishes. Thus restrict to \((t,w)=1\); also \((h,t)=1\) follows from \((a,t)=1\).

Poisson in \(Q\bmod tw\) gives, with a consistent Fourier sign convention,
\[
\frac{Q_0}{tw}\sum_n\widehat W_Q(nQ_0/(tw))
\,e_t(na\overline{hw}) C_w(a,k,h,n),
\qquad C_w=\sum_{u\bmod w}\chi_w(G(u))e_w(nu\bar t).
\]
We have \(|C_w|\le w\). Reciprocity replaces the first exponential by \(e_{hw}(-na\bar t)e(na/(thw))\). The \(Q\)-transform and last tiny phase give smooth weights in \(a/A,k/K\); their fixed-order derivatives are bounded by \(O_J((Tw)^{-1}(1+|n|/(Tw))^{-J})\) including the prefactor, since \(t\asymp T^{11}\). Thus truncate \(|n|\ll TwT^\varepsilon\) with negligible error. Fourier-expand these smooth weights in the two scaled variables on a fixed compact box; coefficients with any fixed polynomial index weight are absolutely summable with the same bounds. This legitimizes separate smooth \(a,k\) weights and partial summation, at \(T^{O(\varepsilon)}\) loss.

### Zero n frequency

The polynomial \(G(u)\) is quadratic with leading coefficient \(h^2\) and discriminant \(16t^2[(t-ha)^2+ha]\). Its complete quadratic character sum modulo each probe has magnitude one unless that discriminant is zero, in which case its magnitude is at most the prime. This exception specifies at most two \(h\) residues for fixed \(a,k\); if \(a=0\) modulo the probe, it does not occur because \(t=1\). By CRT and \(H\gg w\), the absolute product of these prime-wise bounds summed over the \(h\)-interval is \(O(H)\), also an upper bound for the restricted subset. Hence the zero frequency contributes \(O_\varepsilon(T^{12+\varepsilon}/w)\).

### Nonzero n frequencies

Split \(a,k\bmod w\), costing \(w^2\); on these classes \(C_w\) and the factor modulo \(w\) of \(e_{hw}(-na\bar t)\) are constant. Complete \(a\) in its progression modulo \(h\). The Poisson prefactor is \(A/(wh)\), the dual frequency \(r_0\) runs over \(|r_0|\ll(hw/A)T^\varepsilon=T^2wT^\varepsilon\), and the complete sum factors as \(\sqrt h\,K_{p_1}(k;N_1,R_1)K_{p_2}(k;N_2,R_2)\), with \(N_i=-n\overline{wh/p_i}\), \(R_i=r_0\overline{wh/p_i}\) modulo \(p_i\), up to \(k\)-independent phase factors. Nonzero \(n\) is a unit at both primes because \(TwT^\varepsilon\ll p_1\), and both \(|n|,|r_0|\ll p_2\). At most \(O(1)\) frequencies \(r_0\) per \(n\) fail the extra genericity conditions of (1) modulo \(p_2\).

Fix generic \(n,r_0\), and each \(k\bmod w\) progression, whose length is \(J\asymp K/w\). Exclude \(k\equiv0\bmod p_1\) first: its trivial normalized contribution is at most \(O((J/p_1+1)\sqrt{p_1})\), which is dominated by the following bound. Since \(K\ll p_2\), \(k\ne0\bmod p_2\). The bounded \(p_1\)-trace is periodic in the progression index with period \(p_1\). Average shifts by \(p_1\) in this index over \(L\asymp J/p_1\asymp T/w\) shifts, remove the bounded periodic factor using Cauchy before expansion, and estimate the off-diagonal incomplete correlations of the \(p_2\)-trace by completion and (1). The shifts are nonzero modulo \(p_2\); the completion costs \(O(\sqrt{p_2}\log p_2)\) per off-diagonal, and the diagonal costs \(O(J)\). Thus
\[
|S_k|^2\ll J(J/L+\sqrt{p_2}\log p_2),\qquad
|S_k|\ll_\varepsilon T^\varepsilon(K/w)\sqrt{w/T}.
\]
This holds uniformly on subintervals and hence for the separated smooth weights by partial summation.

The generic \(r_0\)-summation cancels its prefactor \(A/(wh)\) up to \(T^\varepsilon\); the \(n\)-summation similarly cancels \(Q_0/(tw)\) using rapid decay. Combining \(\sqrt h\), the \(k\) estimate, the \(w^2\) residue classes, \(|C_w|\le w\), and at most \(O(H)\) values of \(h\) yields
\[
|C(w)|_{\rm generic}\ll_\varepsilon
T^\varepsilon H\sqrt h(K/w)\sqrt{w/T}\ w^3
=T^{23/2+\varepsilon}w^{5/2}.
\]
For the \(O(1)\) exceptional \(r_0\) per \(n\), use the trivial \(k\) bound \(O(J)\) with the \(p_1\)-zero sector handled as above. The \(r_0\)-prefactor is now not canceled by a full range, giving
\[
|C(w)|_{\rm exceptional}\ll_\varepsilon
T^\varepsilon H\sqrt h(K/w)A/(wh)\ w^3=T^{10+\varepsilon}w.
\]
Together with zero frequency,
\[
|C(w)|\ll_\varepsilon T^\varepsilon(T^{12}/w+T^{23/2}w^{5/2}+T^{10}w).
\]
At \(w\asymp P^2=T^{2/100}\) the three exponents before losses are \(11.98,11.55,10.02\). The square-sieve diagonal has exponent \(11.99\). This proves the proposition for the specified \(p_1p_2\) sector.

**Status:** independently checked CRT/Poisson normalization, all frequencies, sheaf monodromy and shift nonisomorphism, smoothing and restricted modulus hypotheses. The complementary prime and nonfactorable \(h\) sectors are not controlled by this proof. The new unrestricted upper-bound candidate remains \(12/35\); no endpoint-family estimate follows from this partial result alone.

# C3-82 — Prime-\(a\) cubic-adic Fourier bound by stationary null-support incidence

**Status:** Independent algebraic and stationary-phase verification completed. A second checked proof gives the hard-box exponent \(T^{12+\varepsilon}\) on the prime-\(a\) sector via a different route, with all nonunit dual terms smaller. It does not give a strict improvement below \(12/35\). The remaining loss is localized to a signed sum on the generic unit stationary supports.

## 1. Setting and reduction

Let \(a=p>3\) be prime. At the critical scales,
\[
B,C\asymp p^{5/4},\qquad H\asymp p^{3/2},\qquad K\asymp p^{3/4}.
\]
Write \(s=b+c,\ Q=bc+p s,\ t=1+p^2k\), with \(b,c\) units modulo \(p\). The full Korselt equation implies
\[
hQ\equiv ts+p\pmod{p^3}.
\tag{1}
\]
Before making this relaxation, actual solutions with \(p\mid h\) can be discarded at cost \(O_\varepsilon(p^{1+\varepsilon})\) per \(p\): reduction modulo \(p\) forces \(s\equiv0\bmod p\), and fixing \(p,k,s\) leaves divisor-many \(h\mid ts+p\), with \(b,c\) fixed up to interchange by the product and sum. There are \(O(K(C/p+1))=O(p)\) choices of \(k,s\). Hence assume \(h\) is a unit in the relaxed count.

Use fixed nonnegative smooth majorants \(W_B(b/B),W_C(c/C),W_H(h/H),W_K(k/K)\) for the positive dyadic ranges, with compact support in a fixed dilation. Let \(\widehat W(\xi)=\int_{\mathbb R}W(x)e(-x\xi)\,dx\), where \(e(x)=e^{2\pi i x}\). Completing \(b,c\) modulo \(p^3\) gives the exact weighted count of (1):
\[
\frac{BC}{p^6}\sum_{\substack{h,k\\p\nmid h}}W_H(h/H)W_K(k/K)\sum_{m,n\in\mathbb Z}
\widehat W_B(mB/p^3)\widehat W_C(nC/p^3) C_{h,k}(m,n).
\tag{2}
\]
Here \(C_{h,k}\) is the complete product-sum over unit \(b,c\) satisfying (1), with phase \(e_{p^3}(mb+nc)\). All Poisson sums converge absolutely.

Put \(d=t-ph\), \(A=d^2+ph\), \(u=h^{-1}\bmod p^3\). Since \(d,A\) are units, the congruence is equivalent under \(x=hb-d,\ y=hc-d\) to \(xy=A\), with \(x,y\) units. The additional unit masks \(p\nmid b c\) are equivalent to excluding the single class \(x\equiv-d\bmod p\); indeed \(xy=A\equiv d^2\bmod p\). Thus
\[
C_{h,k}(m,n)=e_{p^3}((m+n)du)
\sum_{\substack{x\bmod p^3\\p\nmid x,\ x\not\equiv-d\bmod p}}
e_{p^3}\big(u(mx+nA/x)\big).
\tag{3}
\]

## 2. Unit dual frequencies and stationary phase

Suppose \(p\nmid mn\). The stationary condition modulo \(p\) is \(x^2=n A/m\). In the nonzero square case, each root lifts uniquely modulo \(p^3\), because the derivative of the stationary equation is a unit. Let \(r^2=mn\bmod p^3\), and choose the root of \(A\) congruent to \(d\bmod p\), so the stationary point can be written \(x_*=-r\sqrt A/m\). Varying the sign of \(r\) takes both roots.

Write \(x=x_*+p y\), \(y\bmod p^2\). The linear coefficient vanishes modulo \(p^3\), the cubic and higher terms vanish, and the quadratic term \(p^2 u n A x_*^{-3}y^2\) has a unit coefficient modulo \(p\). Thus the stationary contribution has absolute amplitude \(p^{3/2}\), times a unit-modulus quadratic Gauss phase depending only on the low residues.

Define \(D=m+n-2r,\ E=m+n-r\). The admitted branch has phase \(e_{p^3}(\Phi)\), with
\[
\begin{split}
du&\equiv u-p+p^2ku\pmod{p^3},\\
\sqrt A\,u&\equiv u-p/2+p^2(ku+3/(8u))\pmod{p^3},\\
\Phi&\equiv Du-pE+p^2(kDu-3rh/4)\pmod{p^3}.
\end{split}
\tag{4}
\]
Division by two, four and eight is modular. These expansions follow by squaring and the prescribed low residue of the square root.

The unit mask is critical for the zero-frequency case. If \(D\equiv0\bmod p\), then \(m\equiv n\equiv r\bmod p\); consequently \(x_*=-r\sqrt A/m\equiv-d\bmod p\), which is the excluded class. Every admitted unit stationary branch therefore has \(D_0\ne0\) below.

### High-digit expansion

Write \(m=m_0+p m_1,\ n=n_0+p n_1,\ h=h_0+p v\), using \(m_0,n_0,h_0\in\{1,\ldots,p-1\}\). Choose the root \(r_0^2=m_0 n_0\bmod p^3\) having the specified low sign. Set \(M=m_1/m_0,\ N=n_1/n_0,\ u_0=h_0^{-1}\) in the corresponding residue rings. The exact expansion
\[
r=r_0[1+p(M+N)/2-p^2(M-N)^2/8]\pmod{p^3}
\]
gives
\[
D=D_0+pD_1+p^2D_2,\quad
D_1=(m_0-r_0)M+(n_0-r_0)N,\quad D_2=r_0(M-N)^2/4.
\]
Likewise \(E=E_0+pE_1\bmod p^2\), \(u=u_0-pu_0^2v+p^2u_0^3v^2\bmod p^3\). Substituting into (4),
\[
\begin{split}
\Phi\equiv &D_0u_0-p E_0+p^2(kD_0u_0-3r_0 h_0/4)\\
&+p(u_0 D_1-D_0u_0^2v)\\
&+p^2(u_0D_2-u_0^2D_1v+D_0u_0^3v^2-E_1)\pmod{p^3}.
\end{split}
\tag{5}
\]
For fixed \(v\), the phase in \(m_1,n_1\) consists of a linear part modulo \(p^2\) and a quadratic polynomial modulo \(p\). Its quadratic part \(u_0r_0(M-N)^2/4\) has rank one. (The full quadratic form in \(m_1,n_1,v\) has rank three when \(D_0\ne0\), but completing all three variables loses the additional incidence saving below.)

Let
\[
A_m=u_0(1-r_0/m_0)\bmod p^2,\quad A_n=u_0(1-r_0/n_0)\bmod p^2,
\]
with their integer digit decompositions \(A_m=A_{m,0}+p A_{m,1}\), \(A_n=A_{n,0}+pA_{n,1}\), \(0\le A_{m,0},A_{n,0}<p\). Absorb the high digits into the periodic quadratic phase modulo \(p\); retain the low-digit linear phases as weights modulo \(p^2\).

For fixed \(v\), the two-dimensional Fourier coefficient of this periodic quadratic phase, in dual variables \(\ell_m,\ell_n\) modulo \(p\), is zero unless
\[
m_0\ell_m+n_0\ell_n\equiv
m_0 A_{m,1}+n_0 A_{n,1}-E_0-u_0^2 D_0 v\pmod p.
\tag{6}
\]
In fact the quadratic part is invariant along the null direction
\((m_1,n_1)\mapsto(m_1+m_0 z,n_1+n_0 z)\); the linear part along that direction is the right hand side of (6). On this support the Fourier coefficient has absolute value \(p^{3/2}\), by a one-dimensional nondegenerate Gauss sum times the null-direction length \(p\).

### Exact high-digit Fourier weights

Fourier inversion of this periodic phase includes the factor \(p^{-2}\). For each \(\ell_m\), an exact Poisson identity for the remaining weight is
\[
\begin{split}
&\sum_{m_1\in\mathbb Z}
\widehat W_B((m_0+p m_1)B/p^3)
e_{p^2}(A_{m,0}m_1)e_p(\ell_m m_1)\\
&\qquad=\frac{p^2}{B}\sum_{\substack{b\in\mathbb Z\\
b\equiv A_{m,0}+p\ell_m\ (\bmod p^2)}}
W_B(b/B)e_{p^3}(-m_0 b).
\end{split}
\tag{7}
\]
This follows by ordinary Poisson summation in \(m_1\); the same formula holds for \(n_1\). Since \(B,C\ll p^{5/4}<p^2\), the sums on the right have at most one supported integer each for sufficiently large \(p\). Their supported \(\ell_m,\ell_n\) have integer representatives in intervals of lengths \(O(B/p),O(C/p)\), respectively, since the low-digit shifts have sizes \(<p\). No tail truncation in the original unit \(m,n\) sums is needed.

Combining all factors in (2), (3), (6) and (7) gives the magnitude factor
\[
\frac{BC}{p^6}\cdot p^{3/2}\cdot p^{-2}\cdot p^{3/2}\cdot\frac{p^4}{BC}
=p^{-1}
\tag{8}
\]
per supported point, apart from the \(k\)-sum and bounded smooth \(h\)-weight. We now count this null support without completing or bounding the \(v\)-sum by its full length.

## 3. Averaged incidence on the exact null support

Let \(j=D_0/h_0\bmod p\); this is nonzero by the unit mask. For fixed \(j\) and low \(m_0,n_0,r_0\), the residue \(h_0=D_0/j\) is uniquely determined. The high variable \(v\) lies in some interval of length \(O(H/p)\). Denote by \(\mathcal N\) the number of triples \((\ell_m,\ell_n,v)\) in these three short intervals satisfying (6). The intercept may depend arbitrarily on the low residues and inverse lifts.

If \(\mathcal N\ge1\), choose one point. Subtracting it from the other points injects them into nonzero difference vectors in the corresponding centered difference box. Such a vector satisfies
\[
m_0\,\delta\ell_m+n_0\,\delta\ell_n
\equiv -(j^2/D_0)\,\delta v\pmod p.
\tag{9}
\]
Parameterize the low roots by \(m_0=w,\ n_0=w\lambda^2,\ r_0=w\lambda\bmod p\), with \(w,\lambda\ne0,\ \lambda\ne1\). Hence \(D_0=w(1-\lambda)^2\bmod p\), and (9) becomes
\[
w^2(1-\lambda)^2(\delta\ell_m+\lambda^2\delta\ell_n)
\equiv-j^2\delta v\pmod p.
\tag{10}
\]
The three difference coordinates have sizes \(O(p^{1/4}),O(p^{1/4}),O(p^{1/2})\), giving \(O(p)\) vectors. Each nonzero vector has at most \(O(p)\) admissible low pairs \((w,\lambda)\), uniformly for any fixed \(j\ne0\):
- If \(\delta v\ne0\), each \(\lambda\) gives at most two \(w\), and none if the coefficient of \(w^2\) vanishes.
- If \(\delta v=0\), at least one of \(\delta\ell_m,\delta\ell_n\) is nonzero modulo \(p\), and the equation for \(\lambda^2\) has at most two solutions; \(w\) then has at most \(p-1\) choices.

Thus the number of ordered incidences of a low pair with a nonzero difference vector is \(O(p^2)\). Adding one possible initial point for each low pair,
\[
\boxed{\sum_{w,\lambda}\mathcal N(w,\lambda,j)\ll p^2\quad\text{for each }j\ne0.}
\tag{11}
\]
This is uniform in all low-dependent affine intercepts and integer interval positions; no independence of carries is assumed. It is stronger than simply completing all three high variables: the mean null-support count per low pair is \(O(1)\).

The \(k\)-sum in (5) is
\(K_j=\sum_k W_K(k/K)e_p(jk)\).
Its absolute \(\ell^1\)-norm over \(j\bmod p\) is \(O(p)\): Poisson gives rapidly decaying weights on the centered range \(p/K\), and the prefactor is \(O(K)\). Therefore, using (8) and (11), the whole unit dual-frequency contribution is
\[
\ll p^{-1}\sum_{j\ne0}|K_j| p^2\ll p^2.
\tag{12}
\]
No unproved phase cancellation is used in this estimate.

## 4. Nonunit dual frequencies

These terms are strictly smaller at the hard scales.

If exactly one of \(m,n\) is divisible by \(p\), the stationary condition modulo \(p\) has no unit root, and the complete sum (3) vanishes. Similarly, if both are divisible by \(p\) but their quotients after dividing by \(p\) have different unit status, the reduced complete sum modulo \(p^2\) vanishes. The mask is constant on the stationary lifts and does not interfere with these cancellations.

If \(m=p m'\), \(n=p n'\), both quotients units, the complete \(p^3\)-sum is \(p\) times the analogous complete sum modulo \(p^2\), of magnitude \(p\) per admitted stationary root. The total stationary factor is \(p^2\). Modulo \(p^2\) the phase is
\(D' u-p E'\), with \(r'^2=m'n'\), \(D'=m'+n'-2r'\), \(E'=m'+n'-r'\). The same unit mask excludes the branch \(D'\equiv0\bmod p\), and \(k\) no longer occurs in the phase. Writing \(h=h_0+p v\), the \(v\)-frequency is \(-D'h_0^{-2}\bmod p\). For each nonzero frequency \(j'\), there are at most two \(h_0\bmod p\) producing it. Poisson on the smooth \(v\)-sum of length \(H/p\) therefore gives an absolute total over \(h\) of \(O(p)\), uniformly for \(m',n'\): this is the same elementary \(\ell^1\) Fourier bound as above, with uniformly translated weights and at most two \(h_0\) per frequency.

Moreover the sums of absolute \(m',n'\) weights are \(O(p^2/B)\) and \(O(p^2/C)\). Consequently these terms contribute
\[
\ll (BC/p^6)\cdot p^2\cdot(p^2/B)(p^2/C)\cdot p\cdot K
=pK\asymp p^{7/4}.
\tag{13}
\]

When \(p^2\mid m,n\), nonzero such frequencies have negligible total because the weights \(\widehat W_B(mB/p^3),\widehat W_C(nC/p^3)\) are rapidly decreasing beyond the scale \(p^{7/4}\), whereas the next nonzero multiple of \(p^2\) is larger by \(p^{1/4}\). Arbitrarily strong polynomial decay covers all trivial local factors and the \(h,k\) sums. The only remaining term is \(m=n=0\), with complete count \(O(p^3)\), contributing
\[
\ll BC H K/p^3\asymp p^{7/4}.
\tag{14}
\]

## 5. Outcome and exact remaining gap

Combining (12)--(14) and the initial nonunit-\(h\) pruning yields \(O_\varepsilon(p^{2+\varepsilon})\) per prime \(a=p\) in the critical box. Summing \(p\asymp T^4\) (without requiring any prime-count asymptotics) gives \(O_\varepsilon(T^{12+\varepsilon})\) on this sector.

The argument is a new, independent dual proof at the existing hard frontier, not a strict exponent improvement. The generic branch bound is exactly saturated at the level of affine null-support incidence. Any fixed-power improvement there, or genuine signed cancellation in the weighted sum over its supports and the nonzero \(j\)'s, would give a corresponding strict saving in this prime-\(a\) sector. The quadratic Gauss phases and the remaining constant phases have been retained in the derivation; the proof of (12) took their absolute values only at the final incidence step.

One exact structural fact for further work: on the null support, (6) implies
\[
D_0/h-pE_0-m_0 b-n_0 c\equiv0\pmod{p^2}
\]
with the sign convention of (4), (7) (equivalently reverse all signs in the Fourier convention). Thus the residual phase after (7) depends on a final \(p\)-adic carry. This is not an arbitrary affine intercept, but neither does the equality alone imply cancellation. Completing more digits modulo higher powers recreates the original carry constraint. No random-carry or unproved equidistribution assumption is used.

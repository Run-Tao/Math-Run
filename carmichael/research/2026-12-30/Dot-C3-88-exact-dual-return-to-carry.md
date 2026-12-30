# Exact dual return to the middle-digit carry

**Scope.** This note strengthens the prime-\(a\) dual null-support calculation by identifying every generic stationary support and its phase exactly. It is an identity, not a new saving: it shows that after two stationary-phase transformations the signed Fourier sum is precisely the original high-digit carry Fourier sum on the middle-digit candidates. The separate null-support incidence lemma bounds their number by \(O(p^2)\) at the hard scales.

## 1. Definitions and masks

Use the notation of the independently reviewed prime-\(a\) stationary-phase proof, with \(a=p>3\) prime, \(s=b+c,\ Q=bc+p(b+c),\ t=1+p^2k,\ d=t-ph,\ A=d^2+ph,\ u=h^{-1}\pmod{p^3}\). Restrict \(h,b,c\) to units modulo \(p\), as in that proof. A *middle candidate* is a triple in the prescribed integer boxes satisfying
\[
hQ\equiv s+p\pmod{p^2}.
\tag{1}
\]
Its low reduction is \(hbc\equiv s\bmod p\); in particular \(s\) must be a unit since \(h,b,c\) are. Define the integer carry residue
\[
\kappa=\bar s\,\frac{hQ-s-p}{p^2}\pmod p,
\tag{2}
\]
where the numerator is divisible by \(p^2\) by (1), and \(\bar s\) is the inverse of \(s\bmod p\).

In the dual calculation, for unit frequencies \(m,n\), let \(r^2=mn\bmod p^3\). Choose the square root of \(A\) with low residue \(d\equiv1\). The stationary branch is \(x_*=-r\sqrt A/m\) with \(x=hb-d,\ y=hc-d\), and its phase is
\[
\Phi=(m+n)du-2r\sqrt A\,u
\equiv Du-pE+p^2(kDu-3rh/4)\pmod{p^3},
\tag{3}
\]
where \(D=m+n-2r,\ E=m+n-r\). The character sum over \(x\) excludes the low class \(x=-d\), equivalent to excluding either \(b=0\bmod p\) or \(c=0\bmod p\). For unit dual frequencies, write \(m_0=w,\ r_0=w\lambda,\ n_0=w\lambda^2\bmod p\). The branch with \(\lambda=1\) is precisely the excluded root; hence \(\lambda\ne0,1\), \(D_0=w(1-\lambda)^2\ne0\bmod p\). The low \(k\)-frequency is
\[
j=D_0/h_0\pmod p,\qquad j\ne0,
\tag{4}
\]
where \(h_0=h\bmod p\). Nonunit dual terms have no \(k\)-dependence and form the zero-frequency contribution; their separate bound was established in the preceding proof.

## 2. Bijection of null supports and middle candidates

Choose standard nonzero integer residues \(m_0,n_0,h_0<p\), fixed sign root lift \(r_0^2=m_0n_0\bmod p^3\), and write \(m=m_0+p m_1,\ n=n_0+p n_1,\ h=h_0+p v\). Put \(u_0=h_0^{-1}\bmod p^3\), \(D_0=m_0+n_0-2r_0\), \(E_0=m_0+n_0-r_0\) (now as lifted classes).

The linear mod-\(p^2\) high-frequency coefficients are
\[
A_m=u_0(1-r_0/m_0),\qquad A_n=u_0(1-r_0/n_0).
\]
Write their digits \(A_m=A_{m,0}+p A_{m,1}\), \(A_n=A_{n,0}+p A_{n,1}\bmod p^2\), with low digits in \([0,p)\). Partial Fourier completion of \(m_1,n_1\) and inverse Poisson identify supported integers \(b,c\) by
\[
b\equiv A_{m,0}+p\ell_m,\qquad c\equiv A_{n,0}+p\ell_n\pmod{p^2}.
\tag{5}
\]
These determine the dual indices modulo \(p\) uniquely. At the hard scales \(B,C<p^2\), each support contains at most one such \(b\), respectively \(c\), in the smooth integer ranges (up to the fixed harmless enlargement).

The low residues corresponding to a stationary branch are
\[
b_0=u_0(1-\lambda),\qquad c_0=u_0(1-\lambda^{-1})\pmod p.
\]
They are units, and
\[
s_0=b_0+c_0=u_0(2-\lambda-\lambda^{-1})\ne0,\quad
h_0b_0c_0=s_0,\quad \lambda=-b_0/c_0.
\tag{6}
\]
This identifies the original low-digit congruence. Conversely, given a middle candidate and any nonzero \(j\bmod p\), its low \(b_0,c_0,h_0\) satisfy (6). They determine \(\lambda=-b_0/c_0\ne0,1\) and
\[
w=jh_0/(1-\lambda)^2,\quad (m_0,n_0,r_0)\equiv(w,w\lambda^2,w\lambda)\pmod p.
\tag{7}
\]
Thus the low branch is uniquely determined for that fixed \(j\). The lifts in the Fourier proof are prescribed by these residues and the root sign. The high indices \(\ell_m,\ell_n,v\) are now determined by (5) and by the actual \(h\).

It remains to prove the exact equivalence of the rank-one Fourier support to (1). The null-direction condition from the quadratic high-frequency transform is
\[
m_0\ell_m+n_0\ell_n
\equiv m_0 A_{m,1}+n_0 A_{n,1}-E_0-u_0^2D_0v\pmod p .
\tag{8}
\]
Multiply by \(p\), use \(m_0 A_m+n_0 A_n\equiv u_0D_0\bmod p^2\), (5), and \(u\equiv u_0-pu_0^2v\bmod p^2\). We obtain the equivalent condition
\[
D_0/h-pE_0-m_0 b-n_0 c\equiv0\pmod{p^2}.
\tag{9}
\]
Divide by the unit \(m_0\), and regard \(\lambda=r_0/m_0\) here as a chosen lift modulo \(p^2\). Then (9) says
\[
\frac{(1-\lambda)^2}{h}-p(1+\lambda^2-\lambda)-b-\lambda^2c
\equiv0\pmod{p^2}.
\tag{10}
\]
Its derivative in \(\lambda\) vanishes modulo \(p\) at the low residue \(\lambda=-b/c\), because \(hbc\equiv s\) gives \((1-\lambda)/h\equiv b\) and \(\lambda c\equiv-b\). Hence the left hand side modulo \(p^2\) does not depend on which lift of that residue is used. Replace \(\lambda\) by the exact modular fraction \(-b/c\). Multiplying (10) by the unit \(h c^2\) yields
\[
s(s-hbc)-p h(b^2+bc+c^2)\equiv0\pmod{p^2}.
\tag{11}
\]
Since \(s\) is a unit and \(hbc\equiv s\bmod p\), this is equivalent to \(h(bc+p s)\equiv s+p\bmod p^2\): the difference between (11) and \(s(s-hbc-p h s+p)\) is \(p(hbc-s)\), divisible by \(p^2\). This proves exactly (1).

Thus (5)--(8) give a bijection, for each \(j\ne0\), between all admitted dual null-support points and the original middle candidates. In particular the support does not introduce an independent geometric test beyond the middle congruence. The averaged incidence proof of \(O(p^2)\) is an alternative upper bound on the cardinality of this very same support.

## 3. Both Gaussian signs and amplitudes

The first stationary-phase step has amplitude \(p^{3/2}\epsilon_p\chi(c_{\rm stat})\), where \(\chi\) is the quadratic character and \(\epsilon_p=\tau(\chi)/\sqrt p\). Its coefficient modulo \(p\) is
\[
c_{\rm stat}=u n A/x_*^3\equiv -u_0 w/\lambda ,
\]
because \(A\equiv d^2\equiv1\) and \(x_*\equiv-\lambda\).

The periodic high-\((m_1,n_1)\) Fourier phase has rank-one quadratic part in \(P=M-N\), \(M=m_1/m_0,\ N=n_1/n_0\), of coefficient
\[
c_{\rm gauss}=u_0r_0/4=u_0 w\lambda/4\bmod p.
\]
Change coordinates to \((P,N)\), a linear bijection over \(\mathbb F_p\). The second Fourier sum has amplitude \(p^{3/2}\epsilon_p\chi(c_{\rm gauss})\) on the null support: one factor \(p\) from the unconstrained null variable, one \(\sqrt p\,\epsilon_p\chi(c_{\rm gauss})\) from the nondegenerate one-dimensional Gauss sum, and the additive phase evaluated at its critical point. Its critical point modulo the null line is uniquely determined since \(c_{\rm gauss}\ne0\).

The two unit-modulus Gauss multipliers cancel exactly to \(+1\):
\[
\epsilon_p^2\,\chi(c_{\rm stat}c_{\rm gauss})
=\chi(-1)\chi(-u_0^2w^2/4)=1.
\tag{12}
\]
There is no residual quadratic-character oscillation in the low parameters.

To be explicit about representatives, the periodic quadratic-plus-linear phase is constant along its null direction once (8) holds. Hence evaluating it at any critical representative of the affine line gives precisely the same phase. This is true even when the arbitrary low inverse lifts used to define \(A_m,A_n\) are changed: the critical representative merely shifts, while the original complete sums and exact Poisson weights are unchanged.

The aggregate amplitude normalization in the original Poisson sum is
\[
(BC/p^6)\,\underbrace{p^{3/2}}_{\rm first\ stationary}
\,\underbrace{p^{-2}}_{\rm Fourier\ inversion}
\,\underbrace{p^{3/2}}_{\rm rank\ one\ Gaussian}
\,\underbrace{p^4/(BC)}_{\rm inverse\ Poisson}=p^{-1}.
\tag{13}
\]

## 4. Exact residual phase and high carry

We show the precise phase after evaluating the high Gaussian at its critical representative and including the phases \(e_{p^3}(-m_0b-n_0c)\) from the two inverse Poisson weights.

Choose any representative \(m_1,n_1\bmod p\) critical for that supported Gaussian. In terms of the corresponding \(m,n,r\) modulo \(p^3\), define the stationary predicted variables
\[
b_{\rm pred}=du-(r/m)\sqrt A\,u,\qquad
c_{\rm pred}=du-(r/n)\sqrt A\,u.
\tag{14}
\]
These are the partial derivatives of the algebraic phase \(\Phi\) in \(m,n\); this follows by differentiating \(r^2=mn\), with all units and \(2\) invertible.

The critical equations of the high Gaussian are exactly
\[
b_{\rm pred}\equiv b,\qquad c_{\rm pred}\equiv c\pmod{p^2}.
\tag{15}
\]
Indeed the mod-\(p\) quadratic in \(m_1,n_1\) comes from
\(e_{p^3}(\Phi-mb-nc)\) after the low congruences are fixed and the high Fourier indices (5) inserted. Differentiation with respect to \(m_1\), respectively \(n_1\), yields
\((b_{\rm pred}-b)/p\), respectively \((c_{\rm pred}-c)/p\), modulo \(p\). The low equalities (6) make both divisions legitimate. Equivalently, modulo \(p^2\) the ratio \(r/m\) can be varied by adding any multiple of \(p\) through the two high variables; since the derivative of \(b_{\rm pred}\) with respect to this ratio is a unit, the first equality in (15) determines the ratio lift uniquely. The compatibility with the second equality is exactly the rank-one null-support condition. This also verifies existence of the critical representative without assuming a nondegenerate two-dimensional stationary point.

Because \(\Phi\) is homogeneous of degree one in \(m,n\) on the chosen root branch, or simply by \(m(r/m)+n(r/n)=2r\), one has the exact identity
\[
\Phi=m b_{\rm pred}+n c_{\rm pred}\pmod{p^3}.
\tag{16}
\]
Let \(\delta b=b-b_{\rm pred}\), \(\delta c=c-c_{\rm pred}\), both multiples of \(p^2\) by (15). Put \(F(b,c)=hbc-d(b+c)-p=hQ-ts-p\). The predicted coordinates satisfy \(F(b_{\rm pred},c_{\rm pred})=0\mod p^3\), since
\[
(h b_{\rm pred}-d)(h c_{\rm pred}-d)
=(-r\sqrt A/m)(-r\sqrt A/n)=A=d^2+ph .
\]
Linearization modulo \(p^3\) is exact to first order because \(\delta b\,\delta c\equiv0\), giving
\[
F(b,c)\equiv(h c_{\rm pred}-d)\delta b+(h b_{\rm pred}-d)\delta c
\equiv-\lambda^{-1}\delta b-\lambda\delta c\pmod{p^3}
\tag{17}
\]
in the last expression \(\lambda=r/m\bmod p\), since the deviations are multiples of \(p^2\) and the low \(\sqrt A\equiv d\equiv1\). Multiply by \(r\), using \(r/\lambda\equiv m,\ r\lambda\equiv n\bmod p\), to conclude
\[
\Phi-mb-nc=-m\delta b-n\delta c\equiv rF(b,c)\pmod{p^3}.
\tag{18}
\]
This also establishes independence of the stationary representative and all higher lifts, since the right hand side only uses \(r\bmod p\) and the original middle triple. The phase on the left is exactly the original constant phase times the phase from the Gaussian critical evaluation and the inverse-Poisson phases: the high terms \(-p m_1 b-p n_1 c\) give precisely the linear Fourier shifts (5), and the low terms \(-m_0b-n_0c\) are supplied by the inverse Poisson weights.

By (1), (2), and \(t=1+p^2k\),
\[
F(b,c)\equiv p^2s(\kappa-k)\pmod{p^3}.
\]
Using (6), (7),
\(r_0s_0=w\lambda s_0=-j\). Hence (18) is exactly
\[
\boxed{e_{p^3}(\Phi-mb-nc)=e_p\big(j(k-\kappa)\big).}
\tag{19}
\]
The sign is compatible with (3), the \(+m b+n c\) convention in the complete Fourier sum, and the negative sign in its inverse-Poisson weights. Reversing all Fourier signs reverses both sides consistently.

## 5. The exact dual return and its limitation

Combining (12), (13) and (19), the generic unit stationary contribution at each \(j\ne0\), after summing over \(k\), is exactly
\[
p^{-1}K_j
\sum_{\substack{b,c,h\ {\rm middle}\\p\nmid b c h}}
 W_B(b/B)W_C(c/C)W_H(h/H)e_p(-j\kappa),
\qquad
K_j=\sum_k W_K(k/K)e_p(jk).
\tag{20}
\]
This is not only a correspondence of magnitudes. It is an exact return to the original high-digit carry Fourier coefficient. The proof of the null-support bound takes absolute values in (20), and gets \(O(p^2)\) through the middle-cardinality estimate and \(\sum_j |K_j|\ll p\). An exact Fourier decomposition of the original adic count enforces precisely the same congruence \(k=\kappa\bmod p\). Consequently the quadratic Gauss completions do not leave a new independent sign or a new polynomial phase free of arithmetic carries. Any strict power saving on this branch requires an actual improved bound for the signed carry Fourier sum (20), or another additional filter. Neither has been proved here.

This identity is also an explicit reason not to infer power-saving cancellation from the generic stationary phase or the two Gauss factors: both the support and the phase have returned to the primal high-carry arithmetic.

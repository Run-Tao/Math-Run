# Exact smooth autocorrelation repair of the q-only pair square: both equal-label diagonals and zero/nonzero terms removed

January 2, 2027. New rigorous repair of the same-h issue in Gemini R5 ST21. This bypasses the invalid Pólya–Vinogradov estimate on weighted physical products q=bc. It retains the true factor data and requires NO character or exponential sum estimate for the equal-frequency part. The remaining coupled cross-frequency, distinct-label signed mean is OPEN; this does not prove the endpoint.

## 1. Distinct-pair positive enlargement, not a square with repeated labels

On an inherited surviving C3-Codex-26 box put q=bc≈Q=BC, s=b+c, M<q (or M/q uniformly bounded), A≤B≤C, gcd(b,c)=1. Let \mathscr A_{b,c} consist of all actual a-labels in the dyadic a-range, distinct from b,c and with gcd(a,q)=1, with any further individual masks (independent of the Fourier mode). We may enlarge to all such a. Do not impose a pairwise low-gcd selector inside this argument: it estimates the stronger all-distinct q-only enlargement, which majorizes the desired actual low-gcd pair count.

Choose a fixed smooth nonnegative w of compact positive support, w≥1 on [1,2]. Let r_a≡−\bar a_q−\bar s_q mod q and put
\[
 W_a=\sum_{\ell\in\mathbb Z}w((r_a+\ell q)/M)
 =\frac Mq\sum_{h\in\mathbb Z}\widehat w(hM/q)e_q(h r_a).
\]
This is the exact q-only first congruence window; a true full neighbor in the original m interval contributes at least 1. Also 0≤W_a≤C_w uniformly because M/q is bounded, and the fixed support contains only O(1) lifts. For a given actual (a,b,c), M<q gives at most one original m, hence one k. Therefore the actual distinct-pair count is bounded by
\[
 P:=\sum_{(b,c)}\sum_{a_1\ne a_2\in\mathscr A_{b,c}}W_{a_1}W_{a_2}.
\]
Unlike an all-a square, this expression contains NO repeated a-label at any Fourier coordinates. It is nonnegative.

Set N_{b,c}=\sum_a W_a and P_{b,c}=\sum_{a_1\ne a_2}W_{a_1}W_{a_2}. Then
\[
 P_{b,c}=N_{b,c}^2-\sum_a W_a^2\ge N_{b,c}^2-C_w N_{b,c}.
\]
Consequently N_{b,c}≤C_w+\sqrt{P_{b,c}}, and Cauchy over O(Q) true factor pairs gives
\[
 \sum_{(b,c)}N_{b,c}\ll Q+\sqrt{Q P}.                 \tag{1}
\]
This elementary absorption step is why one need not estimate an independent large all-a q-only single-neighbor diagonal.

## 2. Zero-frequency cross terms by self-absorption

Write W_a=\mu_q+Z_a with \mu_q=(M/q)\widehat w(0)≥0, and Z_a the exact sum over h≠0. Since W_a and μ are real, Z_a is real. Expand P:
\[
 P=P_{00}+P_{0*}+P_{**},
\]
where P_{00} uses both zero modes, P_{0*} uses exactly one zero mode, and P_{**} has both h nonzero (always a1≠a2). With m_{b,c}=|\mathscr A_{b,c}|≪A,
\[
 P_{00}=\sum_{b,c}\mu_q^2 m_{b,c}(m_{b,c}-1)
 \ll A²M²/Q.
\]
For m_{b,c}=0 or 1 no cross summand occurs; otherwise
\[
 P_{0*}=2\sum_{b,c}\mu_q(m_{b,c}-1)\sum_a Z_a
 \le C(AM/Q)\sum_{b,c}N_{b,c}
 \ll AM+\frac{AM}{\sqrt Q}\sqrt P.
\]
The inequality uses Σ Z_a=N_{b,c}−μ_q m_{b,c}≤N_{b,c}. By 2ab≤ε a²+ε^{-1} b² (with a fixed ε), absorb at most half of P and conclude
\[
 P\ll AM+A²M²/Q+|P_{**}|,                            \tag{2}
\]
or keep the signed P_{**} in the upper inequality before taking absolute values. No unproved q-only single-label bound or independence is assumed.

## 3. Exact same-h autocorrelation and all-gcd difference count

Expand P_{**} with conjugation in the second W:
\[
 P_{**}=\sum_{b,c}\frac{M²}{q²}
 \sum_{a_1\ne a_2}\sum_{h_1,h_2\ne0}
 \widehat w(h_1M/q)\overline{\widehat w(h_2M/q)}
 e_q(h_1 r_{a_1}-h_2 r_{a_2}).
\]
Everything here is exact, with absolutely convergent smooth series. The same-h part has the shared s-inverse phase cancel. Put F=w*\widetilde w, with \widetilde w(x)=w(-x). Then F is nonnegative, even, bounded and compactly supported, and \widehat F=|\widehat w|². Poisson gives for ANY actual q and a1,a2
\[
 \frac{M²}{q²}\sum_{h\in\mathbb Z}|\widehat w(hM/q)|²e_q(h(r_{a_1}-r_{a_2}))
 =\frac Mq\sum_{\ell\in\mathbb Z}
 F((\bar a_{1,q}-\bar a_{2,q}+\ell q)/M).             \tag{3}
\]
This uses the exact q-dependent smooth coefficient, hence does not treat any divisor-weighted q interval as unweighted. The sign of the inverse difference is immaterial by evenness.

A nonzero summand on the right for distinct a1,a2 gives an integer d=\bar a_1−\bar a_2+\ell q with |d|≪M. It is nonzero because a_i<q and the inverses of distinct units are distinct. Thus
\[
 t=(a_1a_2 d+a_1-a_2)/q
\]
is an integer, |t|≪T=A²M/Q, and t≠0: if t=0, then |a_2−a_1|<a_1a_2 forces d=0. The necessary congruence is
\[
 q t\equiv a_1-a_2\pmod{a_1a_2}.                    \tag{4}
\]
Crucially this is ONLY the q-only pair condition; we must NOT impose the stronger full-equation modulus a_1a_2 r or require d divisible by the mutual gcd. We handle its periods independently.

Fix r=gcd(a_1,a_2), a_1=r u,a_2=r v with gcd(u,v)=1, and h_0=gcd(r,u-v). Because q is a unit at a_1a_2, (4) implies exact gcd(t,a_1a_2)=r h_0. Indeed gcd(a_1a_2,a_1−a_2)=r gcd(r u v,u-v)=r h_0. For each fixed pair:
* t has O(T/(r h_0)) possibilities by nonzero multiples of the gcd (when the interval is shorter than the gcd there are none).
* For each eligible exact-gcd t, q lies in a single residue class modulo a_1a_2/(r h_0); there are O(1+Q r h_0/A²) possible q in its dyad.
* Each q has divisor-many ordered physical positive factorizations (b,c); gcd(b,c) and all masks only reduce the count. The value d is fixed by q,t,a_1,a_2.

For exact r there are O(A²/r²) label choices, so the total ordered physical difference count is
\[
 \ll_\varepsilon X^\varepsilon\sum_r\frac{A²}{r²}
 \left(\frac{T}{r h_0}+\frac{T Q}{A²}\right)
 \ll_\varepsilon X^\varepsilon T(A²+Q)
 \asymp X^\varepsilon A²M,                            \tag{5}
\]
where in the first expression h_0 varies with each pair, and we take the uniform bound h_0≥1 before summing r. The displayed estimate includes ALL mutual gcds, including the resonant large-gcd examples that invalidate a uniform per-(a1,a2,h) Pólya–Vinogradov claim. The finite interval support in (3) and true factor masks are all retained.

Multiplying (5) by M/Q and the fixed bound for F, (3)'s total over distinct labels and actual factors is O_\varepsilon(X^\varepsilon A²M²/Q). The h=0 contribution on its left is separately nonnegative and of size at most the same bound. Consequently the actual signed h_1=h_2≠0 part of P_{**}, including all phases, is bounded IN ABSOLUTE VALUE by O_\varepsilon(X^\varepsilon A²M²/Q). This uses the triangle between the positive all-h autocorrelation and its zero mode; it does not assert every nonzero h summand is nonnegative. If desired one can truncate both exact smooth expansions at a sufficiently large X^ε multiple of Q/M with negligible tails. Arbitrary sharp h-dependent masks do not automatically enjoy (3).

## 4. Precise reduced signed estimate

Let
\[
 \mathcal C=\sum_{b,c}\frac{M²}{q²}
 \sum_{\substack{a_1,a_2\in\mathscr A_{b,c}\\a_1\ne a_2}}
 \sum_{\substack{h_1,h_2\ne0\\h_1\ne h_2}}
 \widehat w(h_1M/q)\overline{\widehat w(h_2M/q)}
 e_q(h_1 r_{a_1}-h_2 r_{a_2}).
\]
This is the actual cross-frequency, distinct-a coupled CRT phase with true q=bc,s=b+c. It is real after summing ordered conjugate pairs, though not necessarily nonnegative. Equations (1)–(5) give
\[
 P\ll_\varepsilon X^\varepsilon\left(AM+A²M²/Q+|\mathcal C|\right).
\]
Uniformly on the inherited direct endpoint domain AQM³≲X, Q≥A², M≥X^{1/6}, so AM≤X^{1/3} and AMQ≤X^{2/3}. Hence both displayed base costs fit X^{2/3}/Q. A bound for the remaining exact \mathcal C at that target would suffice for the selected actual direct low-gcd pair task via its stronger q-only all-distinct enlargement.

This genuinely removes both equality diagonals and the zero-mode cross terms without any Pólya–Vinogradov claim. It repairs, rather than inherits, the incorrect proof of the corresponding same-h statement. It does not bound \mathcal C or show all such q-only enlargements are optimally sharp. The direct endpoint itself remains unproved.

Independent mathematical audit completed.

## 5. Genuine small nonzero harmonic-difference deletion (addendum)

The same exact autocorrelation idea also removes a whole signed off-diagonal band, not merely the equality h1=h2. Fix any nonzero integer \Delta=h_1-h_2 and write h=h_2, α=M/q. Define
\[
 w_\xi(x)=w(x)e(-\xi x),\quad \xi=\Delta M/q,\qquad
 F_\xi=w_\xi*\widetilde w.
\]
Then \widehat F_\xi(\alpha h)=\widehat w(\alpha(h+\Delta))\overline{\widehat w(\alpha h)}. Uniformly in the real ξ, Fξ has support contained in the same compact support as F0 and |Fξ(x)|≤F0(x). This is exact, so the physical q-dependence of ξ does not need a separate smooth weight decomposition.

Completing the central harmonic h in the exact product gives
\[
 \frac{M²}{q²}\sum_{h\in\mathbb Z}
 \widehat w((h+\Delta)M/q)\overline{\widehat w(hM/q)}
 e_q((h+\Delta)r_{a_1}-h r_{a_2})
 =
 \frac Mq e_q(\Delta r_{a_1})
 \sum_{\ell\in\mathbb Z}F_\xi((r_{a_1}-r_{a_2}+\ell q)/M).
\]
The support is exactly the same weak inverse-difference condition as in §3; signs and all actual factor data are retained. The bound per fixed Δ for the sum over all distinct a labels and true (b,c) is thus O_\varepsilon(X^\varepsilon A²M²/Q) by (5), regardless of Δ. This is a signed sum in the central harmonic BEFORE taking absolute values, not an absolute count of the two harmonics.

In the actual cross term \mathcal C one excludes h=0 and h+\Delta=0. For each fixed Δ≠0 these are at most two terms; since \widehat w is uniformly bounded, their absolute aggregate over all physical rows and labels is also O(A²M²/Q). It follows that the portion of \mathcal C with 0<|\Delta|≤J is bounded in absolute value by
\[
 \ll_\varepsilon X^\varepsilon J A²M²/Q.
\]
For the direct target, any box-wide
\[
 J\ll X^{2/3}/(A²M²)=(X^{1/3}/(AM))²
\]
is admissible, up to fixed dyadic constants. This scale is always at least a constant since AM≤X^{1/3}; at the maximal-G cap X=Z^99, AM=Z^31, it reaches Z^4. One may freely use a fixed bounded scalar mask in Δ alone in this deletion, because each full central h sum was bounded uniformly, but not an arbitrary mask depending on h.

Therefore the exact unresolved cross term of §4 can additionally be restricted to a genuinely large harmonic difference |\Delta|>J. The remaining large differences can be as large as Q/M; the displayed bound does not cover them. Summing all Δ by exact Fourier inversion simply returns the original positive pair window, so a new arithmetic or signed cancellation mechanism is still required there.

Independent mathematical audit of §5 completed.


Independent internal mathematical cross-audit FULL PASS within the stated original actual vertex / exact smooth q-only pair scopes. The remaining generic large coupled harmonic difference has not been bounded. No global endpoint or external human peer review.

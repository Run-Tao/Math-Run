# All sign orientations of the separated broad cross-q branch

January 1, 2027. Supplement the all-positive-d scale theorem by its other signed carrier and d orientations. This proves the same selected bound on the broad separated real conormal patches of either sign, still excluding d=0 and the carrier-diagonal degeneration. It does not assert the full broad-arc estimate. All original smooth and full integer reduced q masks are retained.

Use s_d=sgn(d), d_*=|d|, and ε=±1 with signed carrier frequencies v_h=−ε v,w_h=ε w, v,w>0. In the conormal parabola the level identity uses the two positive magnitudes; reversing their signs reverses both angular dual coordinates, so the real graph coefficients are α_ε=ε α, β_ε=β with α<0 as before. The same separated condition |g_real|=|√(v w k'/k)−v|~B is required, now allowing both signs of g_real. Its positive coordinate level patch x,y has x−y uniformly separated from zero; the stationary relation a/d=x/(x−y), a'/d=y/(x−y) still holds because the derivative of εP(ε u) equals P'(εu). Thus a,a' have the same sign, aa'>0, and |a|,|a'|~d_*. If g_real is negative the signs may reverse from the earlier positive patch, but the quantities D=1+ka²,D'=1+k'a'² remain positive and the exact identities below do not require either lift to be positive.

## 1. Signed completion and reciprocity

With m_*=p d_*>0, m=pd=s_d m_* (signed), let g=(q,d_*), q0=q/g, m0=pd/g, possibly negative. For a signed modulus m, use the notation e_m(x)=e(x/m); residues and inverses are computed modulo |m|. Additive inverse reciprocity remains the elementary identity
−\overline{m0}/q0 ≡ \bar q0/m0−1/(m0 q0) (mod 1),
valid for either sign of m0. Indeed both sides arise by dividing the congruence \overline{m0}m0+\bar q0 q0≡1 modulo m0 q0 by that integer.

The complete h' phase imposes pdh≡pD+ε w mod q. Its h-lifts (all g of them) enforce also g|ε v+pD'. Thus the normalized trace has factor g/q and carrier phase
e_{q0}(−\overline{m0} \tilde v\tilde w),
\tilde v=(ε v+pD')/g, \tilde w=(ε w+pD)/g.
The finite Gaussian compensation is now exactly
−(a+dβ)²/(4dεα)= ε(√(kv)a−√(k'w)a')²/d.
The algebra and lift invariance are the same for signed d: the centered modular representative equals the true physical d when |d|≪q, and lifting a by q preserves the constraints and divided h phases. After reciprocity the real carrier terms are exactly
−pDD'/(dq)−2ε √(kk')aa'√(vw)/(dq)−vw/(pdq)−ε(v+w)/(dq).
In particular the finite k a²v,k'a'²w terms cancel exactly as in the positive theorem.

Complete the physical shifted lattice v=ε(g\tilde v−pD'),w=ε(g\tilde w−pD) over the positive modulus |m0|, numbering the dual Fourier frequencies with the signed-modulus convention u,v1 (equivalently multiply conventional dual integers by s_d). Orthogonality gives |m0| e_{m0}(−q0 u v1), so the resulting prefactor B²/(g² |m0|) exactly cancels the extra trace g as before. Its physical Fourier arguments are ε B u/m,ε B v1/m, and the shift constants are e_m(−pD' u−pD v1). The outer phase is unchanged as a signed expression e(−q u v1/m−pDD'/(dq)), i.e. s_d times the original positive-modulus outer phase. All exact q masks are still q=g r0 n with r0| |m0| and (p,g)=1, after Möbius expansion; no additional constraints survive.

For clarity write the continuous normalized x=v/B,y=w/B Fourier phase after extracting that outer phase as
s_d [ ε{B τ_*(q)√(xy)−B(x+y)/(d_*q)−B(ux+v1 y)/m_*}−B²xy/(m_*q)],
where τ_*=−2√(kk')aa'/(d_*q)<0. This keeps all finite digits and does not identify the real carrier coordinates with residues.

## 2. The only different small-mode issue, and its deletion

Set ζ=d_*/A, F=pBζ² as in the all-d theorem. The stationary target for each modular dual coordinate (after multiplication by the signed factors) is now
u=−p√(kk')aa'/q·√(y/x)−ε B y/q−p/q
and similarly for v1. For ε=+1 all terms have the same negative sign, so the original small-F argument works verbatim. For ε=−1 cancellation near F~B/q is possible; one must not assert zero-mode nonstationarity there.

Instead delete |d|/A≤T^(-7/4) by a triangle upper bound after the exact h-lift and u stationary expansion (for |d|≥T^η; smaller d were already bounded by the direct u integral at size T^{Oη}H K²B). On the actual u-stationary support each fixed a,d has carrier ratio support of width O(ρ). The congruence grid v,w≡fixed modulo g therefore has at most
O((1+B/g)(1+ρB/g))=O(ρ B²/g²)
points: fix w and use the bounded monotone ratio interval for v. Since g≤d_*≲A=ρB, additive constants are absorbed uniformly. The extra trace g costs no more than this count at g=1. There are O(d_*²) choices of a,d in a dyad, and the common u-stationary restoration is 1/(C0 B√d_*) as proved in the all-d note (all other normalization factors and all q~H, p≤C0, k,k'~K choices unchanged). Hence this dyad's raw bound is
O_ε(X^ε ρ B H K² d_*^(3/2)).
Relative to the previous raw broad area B³K⁴ρ⁴, this is
O_ε(X^ε ζ^(3/2)√A/K)
≤X^ε T^(-17/8−11δ/6)
for ζ≤T^(-7/4). It is strictly smaller than the selected stronger ratio T^(-41/20−δ/12), with balance margin 3/40. This absolute deletion handles the potentially resonant zero dual modes without any assumptions about their cancellation.

For the remaining opposite orientation ε=−1 with ζ>T^(-7/4), the target's first term dominates the quadratic correction by F/(B/q)≈pHζ²≫T^(1/2−2δ/3), and also dominates p/q. Thus the entire target is uniformly negative of magnitude ~F. If F is sufficiently small it cannot be an integer, including zero; the derivative lower bound λ=Bζ/ρ with the same uniform higher derivative bounds (the small opposing quadratic part is absorbed) gives the original nonstationary Fourier estimate. If F≳1 the original central signed dual frequency ranges u,v1<0, |u|,|v1|~F and all remote-tail arguments again apply. This covers every remaining d and F range and resolves the sign issue precisely. No hypothetical conjugation of an arc with a changed arithmetic mask is used.

## 3. Identical stationary estimates in the surviving sign orientations

On the central signed dual carrier range, put U=u+p/q,V=v1+p/q (both negative). The exact angular quadraticization has the same stationary ratio as before and its quadratic sign is simply s_d ε times the old sign. The radial phase is s_d(ε r z(q)−ε_abs(q)r²), with precisely the same z and positive ε_abs=B²/(m_*q). Consequently all scalar sizes, angular derivative bounds, radial windows (including the large-ε_abs absolute bound for ζ≤L0^(-1/2)), and q monotonicity are unchanged. The harmless constant unit Gaussian phases may differ but are included in the retained smooth coefficients.

For the larger-d signed q-B-process, since its outer phase is s_d times the old one, replace its progression mode j/(g r0) by s_d j/(g r0) when forming N=UV+p d_*ν in the positive U,V convention of the original final carrier proof. This simply permutes all j and leaves the Schwartz mode count identical. The exact final stationary action is s_d times the old action (including the two finite D,D' linear terms). The one- and two-dimensional final dual derivative estimates depend on absolute curvature/bounded derivatives, hence give identical bounds for either sign. The two-dimensional difference Hessian sign is reversed when s_d changes, preserving its nondegeneracy and zero signature; the angular-ratio support and variation arguments require only separation and aa'>0. All small-d and mid-d estimates established in the all-positive-d proof thus transfer on the above masks, with the extra raw short-d deletion paying the only possible sign-specific zero mode.

Summing the finite sign choices and all d dyads gives the same strictly saved broad selected ratio C0^(21/20) K^(-13/10) ρ^(-13/10) B^(-1/4)≤T^(-41/20−δ/12). This is an actual extension to either separated conormal sign and nonzero centered d sign, not just an informal conjugation claim. It leaves the genuine nearly diagonal conormal angular degeneration g_real→0, d=0 complete branch, other frequency/residual widths, sharp/arbitrary q masks and generic C3 unresolved.

Independent mathematical cross-check passed the signed physical completion, potentially resonant small-mode deletion, and unchanged stationary estimates. Internal AI review.

# A nonsingular swapped normal chart for the whole broad conormal angle range

January 1, 2027. The previous real-parabola normal completion required the separation |g|~B, because it used the large-frequency coordinate ell as a transverse coordinate to the conormal curve. Its transverse derivative vanishes when g=0. Swapping which Fourier coordinate is completed first avoids this singularity. The exact conormal curve has a globally regular parametrization in the other coordinate on the occupied positive-center patches, and the remaining phase is still **exactly quadratic** in that parameter. We also insert redundant physical residue masks before *any* dual partition. This gives a different, but exact, decomposition of the original broad rational-arc contribution. It controls all its positive broad carrier conormal angles (both signs, including the angle-zero neighborhood) with the previously proved single-approximant gain, and its d=0 component at endpoint scale. It does not settle the full centered covariance or any other carrier/frequency branch.

## 1. Physical residue masks, before the dual decomposition

Use the scales A=T^(3−δ), B=T³, K=T^(1+4δ/3), ρ=A/B, H=BKρ², L0=Kρ³, 0≤δ≤.1. Let q~H range over the entire fixed smooth reduced denominator dyad, 1≤p≲C0≲ρ^(-1/3), (p,q)=1, with the original smooth broad residual arc bump at width O(H^-2). The original positive labels a,a'=a−d~A, k,k'~K, h,h'~H and x-centers of size B have the fixed original smooth compact supports. The broad conormal carrier regime here is v,w~B with signed carrier frequencies v_h=−ε v, w_h=ε w, ε=±1. Other carrier heights and frequency regimes are not addressed.

In the original four-variable Fourier completion, insert a factor
\[
 \chi(a_{\rm cen}/A)\,\chi((a_{\rm cen}-d_{\rm cen})/A)
\]
on the modular sum, where centered representatives are used and χ is fixed smooth, equal to one on the physical dyadic supports and supported in a slightly enlarged positive comparable interval. Restrict d_cen to |d_cen|≲A in the same manner if necessary (or use the existing original physical d mask). This is **exactly redundant in the original discrete sum**: Fourier inversion in the completed sum restores the original weight on each residue, and every original label on that weight's support has |a|,|d|,|a'|≪q, since q~H≫A. Its centered representatives are the original labels, and the inserted factor is one for them. No original term has changed. We retain the original continuous Fourier weight, and insert this mask on the modular side before splitting Fourier frequencies into branches. Thus the new dual-branch decomposition is an exact decomposition of the same original contribution; we do not assert equality of its individual pieces with an earlier unmasked dual partition.

The mask depends only on a,d and is independent of h,h', v,w and q on the relevant centered support. Exact h,h' orthogonality is unchanged. Since the mask is one on the original physical support, it imposes no additional arithmetic condition on q. Its normalized a derivatives are bounded, including the a' mask at fixed d. All ensuing q sums retain the original full reduced denominator dyad.

## 2. A regular angular parameter even at g=0

Set \(\Lambda=\sqrt{v w k'/k},\ g=\Lambda-v\). In the existing dual angular coordinates (u,ell) the exact leading conormal level curve has parametrization
\[
 (u,\ell)=\varepsilon(g s,L(s)),\qquad
 L(s)=-\Lambda s-\frac{v}{4k}s^2,\qquad s=-2X,\quad X=h/a>0.
 \tag{1}
\]
This is the previous conormal identity \(u=-2gX,\ell=2\Lambda X-vX²/k\), with common sign ε; it remains a parametrization at g=0. On the occupied compact positive center patches \(X\asymp K\rho\) and \(L'(s)=-\Lambda+v X/k\) has magnitude comparable to B, uniformly in g. Indeed the positive physical center condition gives \(X/k<1-c\) with fixed c>0. The exact level identity
\[
 Y_0(1-X/k)=X(\Lambda/v-X/k),\qquad Y_0=h/a'>0
\]
and comparability of the positive angular coordinates imply the fixed lower bound \(\Lambda/v-X/k\gg1\). Hence as a function of s/(Kρ), L/(BKρ) has a smooth inverse with bounded derivatives on fixed enlarged compact patches, including g=0. The same is true jointly in normalized carriers v/B,w/B. For each patch, denote that signed inverse by s=s(ell), so that ell=ε L(s).

The cone angular stationary expansion leading to the real strip was uniform on the original positive angular patches: the 2D Hessian is nondegenerate there for every occupied positive level, independent of g. Its radial critical-value mismatch eta has derivative at fixed ell
\(\partial_u\eta=(A/q)x_*\), where x_* is the actual positive normalized angular coordinate. This is the derivative of the critical value (the stationary coordinate derivatives vanish), and is bounded below in magnitude by c A/q, even at g=0. Thus the normal Fourier symbol can instead be written, with the same original prefactor B^-2,
\[
 W^*\bigl(\ell/U_\theta,\, (u-\varepsilon g s(\ell))/\Delta\bigr),
 \qquad U_\theta=Bq/A,\quad \Delta=q/A .
 \tag{2}
\]
Here W* is smooth compact in its first argument and Schwartz in the second with bounded normalized derivatives, **uniformly through g=0** and jointly in v/B,w/B,q/H. To verify uniform factorization, use the exact zero of eta on (1) and integrate its u-derivative along a segment of length Δ z at fixed ell. The factor \(\Delta\partial_u\eta\) remains bounded and bounded away from zero on the enlarged positive patch. The normalized angular variation over this segment is O(|z|/B), so all its bounded fixed derivatives and radial Fourier decay follow just as in the prior normal inversion. We can restrict |z| to a small subpower enlargement with negligible tails. The smooth inverse of L(s) just verified has no division by g. Further finite-order angular stationary coefficients use the same phase and factorization. The finite digit in the real cone mismatch is retained as the usual uniformly smooth perturbation Θ/(BH); the two exact D=1+ka², D'=1+k'a'² digits remain in the modular phase.

## 3. Swap Poisson order, then the exact quadratic

After h,h' completion, let a,d be the centered modular coordinates with the physical masks in §1. For d≠0 put g_m=(q,d); the trace factor is g_m/q with the two congruences
\(\varepsilon v+pD'\equiv\varepsilon w+pD\equiv0\pmod {g_m}\)
and the same divided phase as the previous nonunit theorem. For d=0 its factor is 1 with the same two congruences modulo q (both complete h,h' sums give q). These normalizations correspond to the previous trace \(q^{-2}\mathcal U_q\).

Poisson in the integer u coordinate of (2), rather than ell, first. The r=0 term (a is centered) gives the factor Delta and the smooth normal transform
\[
 \widehat W^*_2(\ell/U_\theta,-a/A)\ e_q(\varepsilon a g s(\ell)).
\]
The other u-Poisson terms have Fourier normal arguments of magnitude ≫Delta and are negligibly small with all fixed angular derivatives. On our mask a~A they have uniform summable decay. The a residue stays physical.

Next Poisson in ell, lifting d to d−jq. Change the continuous integration variable to s via (1). Its Jacobian |L'(s)|~B and s interval of length O(Kρ) give total angular scale U_theta. The phase of this integral is **exactly**
\[
 e_q\!\left(\varepsilon[(a g-d\Lambda)s-dv s²/(4k)]\right).
 \tag{3}
\]
Here d denotes the lifted integer. For all lifts with |d|≫A, the term d(Λ+v s/(2k)) in its derivative dominates a g, since a~A, |g|≪B, and |Λ+v s/(2k)|~B on the positive patch. Repeated integration by parts in s/(Kρ) eliminates them with summable arbitrary power decay: the derivative scale is ≫|d|/ρ, all normalized symbol derivatives are bounded before any Gaussian expansion. Since q≫A, only the centered physical d lift remains. Thus any original physical d masks have been preserved, not moved to a different lifted subset.

For d≠0 the quadratic parameter of (3) after normalizing s is comparable to |d|, and its stationary point and action are
\[
 s_*=\frac{2k}{v}(a g/d-\Lambda),\qquad
 \frac{\varepsilon k(a g-d\Lambda)^2}{d v q}.
 \tag{4}
\]
The numerator of the action is precisely the previous real square compensation
\(\varepsilon(\sqrt{kv}a-\sqrt{k'w}a')^2/(dq)\).
So the exact modular carrier phase, reciprocity, finite real shifts and subsequent carrier completion are unchanged. The leading and every retained fixed-order Gaussian coefficient in (3) have the usual scalar U_theta/√|d| and the same action. The smooth normalized Jacobian and W* derivatives in s are bounded; the elementary exact quadratic Fourier expansion has arbitrary power-small total remainder when |d|≥T^η for any fixed η>0, taking sufficiently many terms. If a stationary point lies outside an enlarged occupied patch, its coefficient is zero and nonstationary tails are negligible.

On occupied coefficients (4) gives \(a g/d=\Lambda+v s_*/(2k)\asymp B\) with fixed positive margin by §2. Since both a,a'~A are enforced by the redundant masks, let \(\sigma=|g|/B\); then |d|~σ A. In particular g=0 has no occupied d≠0 stationary coefficient. The sign of d matches the sign of g (for a>0); common carrier sign ε only changes the stationary phase signature. On a σ dyad of carriers and matching physical d dyad, the normalized s_* depends on the ratio t=√(w/v) with derivative of size 1/(ρσ), since
\[
 s_*=\frac{2k}{1}\bigl((a'/d)(\Lambda/v)-a/d\bigr),\qquad \Lambda/v=\sqrt{k'/k}\,t .
\]
Its fixed support gives an angular-ratio interval of length O(ρσ), with all normalized derivative losses O((ρσ)^(-j)). Common carrier dilation leaves s_* unchanged. The other original normalized weight arguments, Jacobian factors and q/H variation are smooth, with radial/normalized q derivatives bounded after the angular derivative factors. These statements hold for each finite stationary coefficient. A smooth σ-dyadic cutoff adds no worse angular derivative losses. The nonzero σ dyads number O(log X), because nonzero k'w-kv is an integer and implies |g|≳1/K. Exact g=0 is dealt with below, not included in a nonexistent dyad.

## 4. Tiny nonzero d and the exact d=0 piece

For 1≤|d|≤T^η use (3) directly without a stationary approximation. Its normalized phase derivative shows nonstationarity outside \(|a g|\lesssim B T^{2η}\); the trivial integral bound on the enlarged support is O(U_theta), and arbitrary integrations by parts allow the discarded tail to be negligible (higher derivatives in s/(Kρ) are O(|d|)). This holds also at exact g=0. For fixed a,d and w, the remaining v carrier interval has length O(B T^{2η}/A), by monotonicity of g near zero. On a congruence grid of step g_m≤|d| the number of carrier pairs is
\[
 O((1+B/g_m)(1+B T^{2η}/(A g_m))).
\]
Multiplying by the extra trace g_m gives \(O(B+B²T^{2η}/A)\). Summing a~A and the tiny d labels costs O(B² T^{Oη}), including subpower normal tails. The original outside scalar for a nonzero-d complete trace before the normal/u-angular factors is \(A²/(H C0 B²)\). Multiplying by Delta/q=1/A and the trivial U_theta integral gives \(O(1/(C0 B))\). Sum q~H, p≲C0, k,k'~K: this tiny nonzero-d contribution is O(X^ε T^{Oη} H K² B), ratio T^{Oη}/H to the raw broad scale B³K⁴ρ⁴. For η sufficiently small it is below every selected gain considered here.

For d=0, the trace's two complete h sums impose both \(\varepsilon w+pD\equiv\varepsilon v+pD'\equiv0\bmod q\), now D=1+ka², D'=1+k'a². The integral (3) is nonstationary unless
\[
 |a g|\lesssim B\rho X^\epsilon,
\]
with arbitrary decay outside a suitably small subpower enlargement. Since the actual physical a~A, this forces |g|≲X^ε, and hence \(|k'w-kv|\ll K X^\epsilon\) by \(\Lambda^2-v²=(v/k)(k'w-kv)\). The exact two congruences give \(k'w-kv\equiv-\varepsilon p(k'-k)\bmod q\); these quantities are much smaller than q, so
\[
 k'(w+\varepsilon p)=k(v+\varepsilon p).
\]
Write g0=(k,k'), so \(w+\varepsilon p=(k/g0)n,\ v+\varepsilon p=(k'/g0)n\), for an integer n~B g0/K. The two original congruences imply q divides n+ε p g0 a² (their coefficients k/g0,k'/g0 are coprime). This is a nonzero integer of polynomial height, because a~A forces \(p g0 a²\gg B g0/K\). Thus there are divisor-many actual q for each a,n,k,k',p. The total count is O(X^ε C0 A (B/K) K²) by \(\sum_{k,k'\sim K}(k,k')\ll K²\log(2K)\). Here no primality or coprimality of q,k,k' is needed. For d=0 the trace factor is one, not 1/q; restoring Delta and U_theta gives outside scalar O(H/(C0 B)). Therefore this entire broad carrier d=0 contribution is
\[
 \boxed{O_\epsilon(X^\epsilon A K H).} \tag{5}
\]
Both ε signs, including exact g=0, are covered. The potentially zero integer n−p g0 a² from an unrestricted tiny a lift is absent because the physical residue mask is redundant in the original sum but enforces a~A here. This estimate is for the d=0 piece of the new exact decomposition.

## 5. Reciprocal completion and uniform angle-dependent scales

For |d|≥T^η on occupied coefficients, write σ~|d|/A with 0<σ≲1 and σ dyadic. Then a,a'~A, and all the exact reciprocal carrier identities from the previous sign/nonunit notes apply with signed modulus m=pd. For either sign ε the angular Gaussian action (4) is the same compensation; after exact reciprocity and physical carrier completion each gcd(q,d) class gives identical physical expression (its extra factor cancels), so union before q-Poisson leaves only (p,q)=1, as in the audited all-gcd union. No a mask survives other than the deliberately inserted smooth physical a,a' weights, independent of q throughout.

In the following sizes use |m|~pAσ, d_*=|d|, and for orientation signs use the previously audited signed phase convention (d sign multiplies the phase, ε changes angular signatures); size estimates are unaffected. The coefficient of the real product radical has size
\(|\tau|=2\sqrt{kk'}aa'/(d_*q)\asymp1/(\rho\sigma)\).
The quadratic and finite linear carrier shifts remain exact. The two dual carrier frequencies have magnitude F~pB, because the stationary target in the original Fourier gradient is \(-p\sqrt{kk'}aa'/q\) times a bounded positive ratio, with correction \(-\varepsilon By/q-p/q\), both negligible. Thus no small-F opposite-sign zero-stationary issue arises (a,a'~A). Remote modes are negligibly small by integration by parts: normalized phase derivative times the angular weight width ρσ is at least \((B/(\rho\sigma))\rho\sigma=B\).

The central exact carrier angular quadraticization uses t*=√(U_shift/V_shift) for negative dual integers with the finite shifts p/q retained. Its parameter λ~B/(ρσ), angular weight width ~ρσ, and λ(ρσ)²~Aσ=|d|≫T^η. Hence the same uniform finite stationary expansion applies with scalar √(ρσ/B). Its radial argument z(q) and explicit quadratic epsilon_abs are as in the canonical cross-q theorem, now with
\[
 z'(q)\asymp1/L_q,\quad L_q=L_0\sigma,\qquad
 \epsilon_{\rm abs}\asymp1/(p L_0\sigma).
\]
The derivative of the main −1/q term dominates as before; finite p/q shifts are tiny since F~pB. The actual angular dyad forces the integer dual carrier ratio into a window of width O(σ) around \(\sqrt{k/k'}\). The union over q has \(O(F²\sigma+F)=O(F²\sigma)\) dual pairs because Fσ~pB|d|/A≫T^η. The angular stationary support in a at fixed d and pair has width O(ρ A): the derivative in a of s_*/(Kρ) is comparable to \(\sigma/(|d|\rho)=1/(A\rho)\), and the tiny finite shift in t* adds negligible normalized variation.

## 6. Small σ absolute radial window, and the large σ signed mechanism

The common outside factor after the swapped normal and s-Gaussian is \(O(1/(C_0 B\sqrt{|d|}))\), exactly as in the separated chart. Relative to top-d separated scales, its factor is σ^-1/2; carrier completion B²/|m| gives σ^-1; carrier angular Gaussian gives σ^1/2; number of a,d pairs gives σ; number of dual pairs gives σ. The product is σ before q summation. All these scalar factors can be normalized into the same smooth weights.

If σ≤T^η/L0, use only the radial integral's nonstationary decay away from |z(q)|≪1+epsilon_abs. Its monotonicity gives O(1+L0σ+1/p) q integers with rapidly decreasing dyadic tails. This is an absolute bound; no derivative-uniform radial symbol in the large epsilon_abs case is claimed. Relative to the top-d original signed q scale √(pL0), these combined factors cost
\[
 O(\sigma(1+L_0\sigma+1/p)/\sqrt{pL_0})
 \ll T^{2\eta}L_0^{-3/2}.
\]
This is \(o(\rho^{1/2} B^{-1/4})\) by a fixed power on the live adjacent scales for small η. It therefore meets the new separated signed gain, uniformly to the tiny d sector already deleted. No σ gap remains when the q window becomes short.

If σ≥T^η/L0, then epsilon_abs≪T^-η and the exact q-B-process parameter \(p L_0\sigma\) is power-large. Use the all-gcd union before Poisson and the actual steps r0|p only; its modes ν=j/r0 have effective scale p and Schwartz decay in |ν|/p. This follows from the same q-window derivative calculation: derivative f' on the radial window is O(p(1+|z|)), and the exact q quadraticization and difference-of-roots radial formula apply with L_q=L0σ. The finite pieces in the radial argument at q* have normalized size and derivatives O(1/(B L0σ)) (both the p/q shifts and c0−1 correction, since ρH=B L0), uniformly small. Main radial ν argument after cancellation of d is comparable to ν/p; it is independent of a before those tiny finite corrections. The q stationary scalar is √(L0σ/p)/r0 and the final phase, up to d sign, remains
\[
 \Phi_\nu=(D V+D'U-2\sqrt{DD'(UV+p d_*\nu)})/d_* .
\]
Any common orientation sign of the Gaussian is a unit fixed phase. All stationary remainders remain arbitrarily small by the exact quadratic expansions, since pL0σ≥T^η on this branch.

We apply the single-approximant a,d mean on this angular dyad, with D_s=σ A the denominator range and L~ρ A the actual a-support length. The quadratic coefficient is
\[
 C(d_*)=kV+k'U-2\sqrt{kk'}\sqrt{UV+p d_*\nu}.
\]
At zero ν it is \((\sqrt{kV}-\sqrt{k'U})²\asymp pKB\sigma²\); the fixed ratio dyad of dual pairs follows from (4) and the angular stationary t*. Finite p/q shifts move this ratio by O(1/(BH)), tiny relative to σ. At nonzero ν the relative perturbation in C is \(O((|\nu|/p)\rho/(B\sigma))\), power-small on the effective mode range and σ≥T^η/L0. Thus \(C\asymp pKB\sigma²,\ |C'|\ll K|\nu|/B,\ |C''|\ll\kappa=K\nu²/(pB³)\), and \(D_s|C'|=o(C)\). Also \(C/D_s\asymp pK\sigma/\rho\gg T^\eta\). The local affine divisor theorem applies with denominator scale D_s, E0=max(1,D_s/L), and r≤√L, because all heights are polynomial, local curvature rκ≪1, and the target product ≫r C≫D_s is nonzero. It counts \(\ll X^\epsilon[\sqrt{D_s E_0}+D_s(E_0\kappa r)^{1/4}]\) actual denominators. The same proof as before (Taylor on short d-blocks and Dirichlet approximation of the real local slope) requires no lower bound on the angular separation other than these verified size conditions.

The preserved finite digit has no extra σ loss in its second a-derivative. Indeed in the exact quotient
\[
 \sqrt{DD'}-\sqrt{kk'}aa'
 =\frac{\sqrt{k/k'}a/a'+\sqrt{k'/k}a'/a+1/(\sqrt{kk'}aa')}
 {\sqrt{(1+1/(ka²))(1+1/(k'a'²))}+1},
\]
all positive-order normalized a/A derivatives are O(σ): those of a/a',a'/a are O(d_*/A)=O(σ), while the finite factors have derivatives O(1/(K A²))≪σ. Consequently ∂²_a Eν≪p/(ρ A²) even though the prefactor F/d_* contains 1/σ. Taylor-affine removal on the actual a interval of length L pays O(pρ) bounded variation; the linear term is retained exactly in the arbitrary linear coefficient. The original normalized amplitude has bounded variation there: the most sensitive stationary support depends on s_*/(Kρ), whose derivative is O(1/(ρ A)), and the fixed t* finite perturbations are negligible (their ratio movement is O(1/(BH))≪σ). Radial ν decay remains as stated; the new physical masks have no larger derivative.

Take the one Dirichlet approximant denominator r≤L to the quadratic differencing coefficient 2C(d_*)/d_*. The same uniform quadratic estimate and small-r weighted sum give
\[
 \sum_{d_*\sim D_s}|\sum_a w_d(a)e(\Phi_\nu)|
 \ll_{\epsilon,N}X^\epsilon(1+|\nu|/p)^{-N}
 D_s L^{3/4}\max(1,\sqrt{\rho/\sigma}).
 \tag{6}
\]
Explicitly, the first local-divisor term in the small-r sum is \(L^{5/4}\sqrt{D_s E_0}=D_s L^{3/4}\sqrt{L E_0/D_s}\), giving the displayed max. The curvature term relative to \(D_s L^{3/4}\) is \((E_0\kappa)^{1/4} L^{5/8}\), no larger than in the separated case because E0≤O(1/ρ); its ν/p powers are absorbed by higher Schwartz order. The large-r estimate and the independent √(L log L) term are unchanged, including moving partial intervals. This proves (6) with the exact weights, not just the phase.

Relative to the raw D_s A count its gain is \(\rho^{1/2}B^{-1/4}\max(1,\sqrt{\rho/\sigma})\). The q signed mode factor acquires \(\sqrt\sigma\) compared to top separated, and the previous five scalar/count factors give σ. Therefore the overall angular dyad relative factor is
\(\sigma^{3/2}\max(1,\sqrt{\rho/\sigma})\ll1\)
times the same improved separated scale. The exact q-mode denominators divide p independent of d, so the signed mean can be taken before the sum over all modes with total weight O(X^ε p). This is the same fixed smooth denominator partition as the original arc problem; no arbitrary q masks or prime-only selections are allowed.

## 7. Scope and aggregate

Summing the dyadic σ angles with their matched centered d dyads, both allowed carrier orientations, and all effective q modes, the d≠0 contribution in the broad v,w~B smooth conormal regime is bounded by
\[
 \boxed{O_\epsilon(X^\epsilon B^{11/4} K^{5/2}\rho^3 C_0^{3/2})}
\]
as in the single-approximant theorem, with raw broad relative gain \(B^{-1/4}K^{-3/2}\rho^{-1} C_0^{3/2}\le T^{-9/4-\delta/2}\). Small nonzero d are paid by §4; exact g=0 for larger d is nonstationary by (3), and its nearby nonzero σ angles are included all the way to the tiny d range. The separate d=0 broad carrier contribution satisfies (5), at endpoint scale. The original discrete arc sum is unchanged by the redundant physical masks, but these claims concern its *new* masked Fourier decomposition only. Other carrier heights, residual arc partitions, and generic centered covariance are not inferred, and this estimate still does not close the full broad covariance deficit. Independent mathematical cross-check passed the redundant physical mask before Fourier partition, exact swapped normal graph and quadratic, centered lift invariance, all-angle small/large-mode cases, d=0 congruence divisor bound and selected outer normalization. Internal AI review; full broad covariance remains open.
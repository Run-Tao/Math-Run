# Inverse-chirped critical Farey windows: exact additive-profile transfer and endpoint mean square
2026-12-29. New repaired statistic, NOT the original raw critical statistic. No RH or GRH is used. Analytic proof below, cross-audit requested; no publication-priority claim.

## 1. Definitions, results and boundary

Use the Fourier convention \(\widehat g(\alpha)=\int g(t)e^{i\alpha t}dt\), \(\check F(t)=(2\pi)^{-1}\int F(\alpha)e^{-it\alpha}d\alpha\).
Fix a real even smooth compactly supported \(B_0\). It may be either the original nonnegative cardinal window \(W_0\) (full spectrum) or \(W_0 f\) for a fixed real even smooth high-radial factor supported away from 0. Let \(b\) be the original even nonnegative bump, support in [-1,1], equal to 1 on [-1/2,1/2]. For fixed \(0<c\le1\), set
\[
 Q_N=\lfloor N^{1/4}\rfloor,\quad \eta_N=cN^{-1/2},\quad
 P_{Q,\eta}(\alpha)=\sum_{q\le Q}\sum_{(a,q)=1,a\in\mathbf Z} b((\alpha-2\pi a/q)/\eta),
 \qquad F_N=B_0(1-P_{Q_N,\eta_N}).
\]
All hole supports are disjoint, also simultaneously across the dyadic parameter ranges in §6. The inverse image of the **additive** kernel is defined exactly, rather than by one or finitely many curvature terms. With \(\chi\in C_c^\infty((1/2,3/2))\), real, equal to 1 on [3/4,5/4], put
\[
 h_N(t)=\chi(1+t/N)\check F_N(t),\qquad
 L_N(\nu)=\int h_N(t)\exp\{i\nu N\log(1+t/N)\}dt.                 \tag{1}
\]
Integral only over the support of \(\chi\), so the logarithm is harmless. In particular, \(L_N(-\nu)=\overline{L_N(\nu)}\). Choose a sufficiently large fixed \(C\) so that all contributing real centers and the support of \(B_0\) lie in (-C/2,C/2). Let \(v\) be real even smooth, equal to 1 on [-C,C], supported in [-2C,2C]; \(a\) real even smooth, zero for |x|≤1/4 and 1 for |x|≥1/3. Define
\[
 W_N^{\mathrm{inv}}(\nu)=a(\nu/\eta_N)v(\nu)L_N(\nu),\qquad
 Z_{\mathrm{inv}}(N)=\sum_{\gamma\gamma'>0}
 N^{\rho+\rho'-1}\frac{\Gamma(\rho)\Gamma(\rho')}{\Gamma(\rho+\rho')}
 W_N^{\mathrm{inv}}((\gamma+\gamma')/N).                           \tag{2}
\]
All actual real parts are retained, zeros with multiplicities. This is a finite same-sign sum; conjugation gives a real statistic. The cutoffs only alter superpolynomially small parts of the inverse window. No assertion of pointwise nonnegativity or literal Farey-hole support is made for the new zero-height window. "Exact" below refers to the specified additive kernel (up to negligible truncation), not to unchanged raw window.

For fixed real smooth \(V=1\) on [0,3], supported in [0,4], use the **same** \(S_X(\alpha)=\sum_{n\ge1}\Lambda(n)V(n/X)e^{in\alpha}\) for all \(X\le N\le2X\). Write \(A(\alpha)=\sum_{j\in\mathbf Z}B_0(\alpha+2\pi j)\). The transfer theorem is
\[
 \boxed{Z_{\mathrm{inv}}(N)=I_N+O_\epsilon(N^{77/130+\epsilon}+N^{1/2}\log^2(2N)),\quad
 I_N=\frac1{2\pi}\int_{-\pi}^\pi A(\alpha)(1-P_{Q_N,\eta_N}(\alpha))
 S_X(\alpha)^2e^{-iN\alpha}d\alpha.}                              \tag{IT}
\]
Uniformly on that dyadic interval. In the full cardinal case A≡1. This is a true-beta transfer theorem, valid even with the full low radial range retained (except negligible cutoff). Consequently
\[
 \boxed{\sum_{X\le N\le2X}|Z_{\mathrm{inv}}(N)|^2
 \ll_{B_0,b,c,\chi,V} X^{11/4}(\log(2X))^{11}.}                   \tag{IMS}
\]
Both estimates apply to the full spectrum and a fixed high-radial band. The exponent is attained at the genuine critical scale in the **new statistic**, without Gevrey restrictions or logarithmic backoff. It says that for each fixed positive λ, large values |Z_inv|≥λX occur at most O_λ(X^{3/4}log^{11}X) times. It does not give per-even-N positivity.

Analytic inputs: previously independently audited full-angle curvature proof R2 (full-angle-low-radial.md, curved-farey-mask.md), U16 zero-density estimate and opposite-sign bound (unconditional-minor-transfer.md, opposite-sign-minor.md), explicit distribution decomposition D=dx−ΣΛδ+E, and classical Vaughan prime-sum estimate. The new steps are the uniform inverse-warp family, its low hole, the extension of R2 to Schwartz hole tails, and their combined exact critical endpoint use.

## 2. Exact inverse warp and uniform local Schwartz geometry

Decompose F_N linearly into fixed B₀ minus its O(1+Q²) holes. Each hole is
\[
 F_\theta(\alpha)=A_{\theta,N}((\alpha-\theta)/\eta),\quad
 A_{\theta,N}(z)=B_0(\theta+\eta z)b(z),\quad
 \check F_\theta(t)=\eta e^{-i\theta t}\check A_{\theta,N}(\eta t).
\]
Here and below eta=eta_N. All A have uniform compact support and smooth seminorms; nontrivial θ lie in a fixed bounded interval. The fixed base is treated separately by the same formulas with η=1, θ=0, A=B₀.

Put \(u=N\log(1+t/N)\), \(z=\eta u\), \(e=1/(N\eta)\), \(r_e(z)=(e^{ez}-1)/e\) (r₀(z)=z). The new envelope is exactly
\[
 L_{\theta,N}(\theta+\eta\zeta)=\int H_{\theta,e}(z)e^{i\zeta z}dz,\quad
 H_{\theta,e}(z)=e^{ez}\chi(e^{ez})\check A_{\theta,N}(r_e(z))
 \exp[-i\theta(r_e(z)-z)/\eta].                                  \tag{3}
\]
The factor e^{ez}=dt/du is essential. In particular the carrier correction has the **opposite** chirp sign to the raw physical warp. On the support of χ and its derivatives, e^{ez} lies in a fixed compact subset of (0,∞), and |r_e(z)|≍|z|. The formula
\[
 r_e(z)=z\int_0^1 e^{s e z}ds,\qquad
 r_e(z)-z=e z^2\int_0^1(1-s)e^{s e z}ds
\]
shows that all fixed z derivatives of the phase and amplitude (except for the rapidly decaying check A) are bounded by fixed polynomials in |z|: e/η=1/(Nη²)=c^{-2} stays bounded, and e≤1. Thus for every k,M
\[
 \sup_z (1+|z|)^M|\partial_z^k H_{\theta,e}(z)|\ll_{k,M,c}1.         \tag{4}
\]
Outside the support the expression is zero and joins smoothly. Multiplication by any fixed power z and Fourier integration by parts give
\[
 \eta^k L_{\theta,N}^{(k)}(\theta+\eta\zeta)
   =p_{\theta,N,k}(\zeta),\qquad
 |\partial_\zeta^j p_{\theta,N,k}(\zeta)|\ll_{M,j,k}(1+|\zeta|)^{-M}. \tag{5}
\]
Constants independent of θ,N. Fixed base is uniformly Schwartz at scale 1. In particular window and scaled derivatives are uniformly bounded after summation over separated centers (distance-shell sum), not O(Q²).

For fixed nonzero θ with B₀(θ)≠0 and bounded ζ, dominated convergence in (3)-(4) gives
\[
 L_{\theta,N}(\theta+\eta\zeta)\ \longrightarrow B_0(\theta)K_{-\theta,c}(\zeta),\quad
 K_{-\theta,c}(\zeta)=\int\check b(z)e^{i\zeta z-i\theta z^2/(2c^2)}dz. \tag{6}
\]
This is the genuine inverse-chirped profile, not a small Taylor perturbation: r_e−z=e z²/2+O(e²|z|³), but dividing by η makes the quadratic contribution order one. At a fixed rational center the other distinct centers are distance ≫_{q_fixed}1/Q≫η; their tails contribute o(1). If θ≠0 and |K_{-θ,c}(0)|<1, the new minor zero window at θ approaches B₀(θ)(1−K_{-θ,c}(0))≠0 whereas the raw minor window is zero there. For instance θ=π, c≤1, the Fresnel bound |K|≤√2c/π<1, whenever B₀(π)≠0. An attempt to impose original compact and nonnegative hole shape on inverse spectrum would lose this correction.

## 3. Low/high cutoff errors, including full-spectrum central hole

The Schwartz bounds immediately make tails outside |ν|≤C negligible to arbitrary powers for nonzero as well as zero holes. At |ν|≤η/3, all nonzero centers have distance ≫1/Q and thus scaled distance ≫N^{1/4}. Their O(Q²) Schwartz tails (including each fixed scaled derivative) are O_D(N^{-D}) for arbitrary D. For a high-radial B₀ no zero hole contributes for large N.

It remains to show the fixed base and zero hole cancel at low ν in the full case. This is where a mere estimate (4) is not enough. For θ=0, treat η as fixed while varying k from 0 to e. The inverse envelope
\[
 H_k(z)=e^{kz}\chi(e^{kz})\check A(r_k(z))
\]
has all mixed derivatives \((1+|z|)^M\partial_z^j\partial_k^l H_k\) bounded independently of 0≤k≤e, by the integral representation of r_k, the bounded range of e^{kz} on cutoff, and Schwartz decay at |r_k|≍|z|. In particular its Taylor remainder of order J in k is O_J(e^J) in every fixed Schwartz seminorm. The direct t-integral expression for the same Fourier transform is
\[
 \int \chi(1+ez)\check A(z)e^{i\zeta \log(1+ez)/e}dz.
\]
At e=0 all positive-order cutoff derivatives vanish. Expanding the logarithm in e gives the coefficient of e^j, j≥1, as
\[
 \sum_{r=1}^j c_{jr}\zeta^r A^{(j+r)}(\zeta),\qquad
 c_{jr}=\frac{(-1)^j i^{-j}}{r!}
 \sum_{l_1+\cdots+l_r=j\atop l_i\ge1}\prod_{i=1}^r\frac1{l_i+1}.   \tag{7}
\]
Indeed each term of log(1+ez)/e−z is (−1)^l e^l z^{l+1}/(l+1); Fourier integration replaces z^m by i^{-m}∂^m. Differentiation at e=0 is justified by the same cutoff and polynomial-derivative/Schwartz bounds; alternatively compute fixed-order derivatives for fixed ζ then use the inverse-envelope Schwartz Taylor remainder above. The formula holds with all ζ derivatives. For physical Fθ (here θ=0), \(e^j\zeta^r A^{(j+r)}(\zeta)=N^{-j}\nu^r F_\theta^{(j+r)}(\nu)\). Thus the finite Taylor sum is a local differential operator with the same coefficients for the fixed base (η=1) and the central hole (η=c/√N). On |ν|≤η/3, these underlying frequency functions agree identically, so their differential Taylor sums, including every fixed derivative, cancel exactly. Remainders are O_J((Nη)^{-J}); multiplying derivatives by η^k still gives same bound. At |ν|≥C the base Taylor coefficients vanish because B₀ and derivatives vanish; the base remainder is O_J(N^{-J}) with all Schwartz seminorms. This treats the high cutoff for the fixed base too.

Combining, for each fixed k,M,D,
\[
 \eta^k |(1-a(\nu/\eta)v(\nu))L_N^{(k)}(\nu)|
 \ll_{k,M,D} N^{-D}(1+|\nu|)^{-M}.                               \tag{8}
\]
Here a and v are real cutoffs in (2), not derivatives of the cutoffs. In (8) only the complement support is at issue, so derivatives of L_N suffice. This proves the tiny-tail assertion, including full central hole and finite height truncation.

## 4. True-beta explicit distribution transfer and R2 with Schwartz tails

Let \(D(f)=\sum_\rho\int_0^\infty x^{\rho-1}f(x)dx\), with multiplicity. For \(h_N(x+y-N)\) each variable can be integrated by parts twice (equivalently use \((\rho(\rho+1))^{-1}\int x^{\rho+1} f''(x)dx\)); boundary terms at zero vanish since 0<Reρ<1. Compact x+y support and ∑ρ(1+|γ|)^{-2}<∞ justify absolute two-variable distribution exchange. Beta substitution gives
\[
 (D\otimes D)(h_N(x+y-N))=\sum_{\rho,\rho'} K_N(\rho,\rho')
 \int h_N(t)e^{(d+iS)\log(1+t/N)}dt,
\quad K_N=N^{\rho+\rho'-1}\frac{\Gamma(\rho)\Gamma(\rho')}{\Gamma(\rho+\rho')},
\quad S=\gamma+\gamma',\ d=\beta+\beta'-1.
\]
After u=Nlog(1+t/N), the kernel w(u)=e^{u/N}h_N(N(e^{u/N}−1)) has the hole representation (3), with carrier e^{-iθu}, and all fixed u derivatives of each hole bounded by C_M η(1+η|u|)^{-M}. These bounds hold also for fixed base with scale 1. Expand e^{du/N} into J−1 terms; |d|<1; derivatives of the Taylor remainder to order l≤J are O(N^{-l}(|u|/N)^{J−l}) on w support (and higher derivatives O(N^{-l})). Integrating by parts in u and using these bounds yields
\[
 \int h_N(t)e^{(d+iS)\log(1+t/N)}dt
 =\sum_{k<J}\frac{d^k}{k!(iN)^k}L_N^{(k)}(S/N)
 +O_{J,M}((1+Q^2)(N\eta)^{-J}(1+|S|/N)^{-M}).                  \tag{9}
\]
With crude gamma and zero count bound ∑_{ρ,ρ'}|K_N|(1+|S|/N)^{-10}≪N^6, verified in U16 §2 including all opposite signs, choose J sufficiently large. Since Nη=c√N, Q²≪√N the total error can be O(N^{-D}) for any desired fixed D. Formula (8) permits replacing L_N^{(k)} by a(S/(Nη))v(S/N)L_N^{(k)} in every term for the same negligible total cost. Note that no derivatives of the cutoff are erroneously put into Taylor (9). The zeroth same-sign term is exactly (2).

**Extension of the curvature estimate.** U16 R2 for compact hole profiles extends uniformly to the family (5). To see this, fix a smooth compactly supported partition of unity ∑_{ℓ∈Z} ψ(z−ℓ)=1. For each hole write
\[
 p_{\theta,N,k}(z)=\sum_{\ell\in\mathbf Z}
   \psi(z-\ell)p_{\theta,N,k}(z)
 =\sum_\ell B_{\theta,\ell,N,k}(z-\ell).
\]
Each new B has fixed bounded support and every fixed smooth seminorm O_M((1+|ℓ|)^{-M}), uniformly across θ,N. On a dyadic radial block S∼T, let s=S/T, h=Nη/T. For any fixed ℓ the centers Nθ/T+ℓh remain separated by ≫h; h≳_c T^{-1/2} because T≤2CN. The proof of curved-farey-mask.md applies verbatim with each compact bump replaced by the uniformly bounded (not necessarily identical) B at that center. In brief:
* At h≥1 there are O(1) bumps meeting the fixed compact s-support.
* At h<1 the O(1) bumps within O(h) of the unique stationary point are estimated by van der Corput with total variation uniformly controlled. Other bumps in the j-th shell are each O_k(Th(Th²j)^{-k}) and there are O(1) per shell. At most O(1/h) meet support; far dual frequencies use nonstationary integration by parts giving the (1+ξ²)^{-1} Fourier decay.
* Multiplying by the cuts a(Ts/(Nη))v(Ts/N) and the fixed dyadic partition does not violate the uniform s-derivative bounds: the low cut varies only for T∼Nη, otherwise constant over the block; the high cut is fixed smooth at T/N=O(1). The same reasoning covers the Gamma beta-separation amplitudes as in R2.

All constants linear in finitely many bump seminorms; choose M>2 and sum over ℓ in operator norm. The original R2 O(√T) continuous Fourier/Schur bound (and actual-unit-interval sampling logarithm) therefore persists. No factor Q, h^{-1}, or an uncontrolled number of translated bumps. This argument applies to all η^k L_N^{(k)}, all fixed k, after cutoffs. The fixed-base term is a smooth uniformly bounded multiplier directly covered by R2.

Precisely as in U16 §3, true beta weights after separation of Gamma factors and d^k have squared l² norm O_ε(N^{71/65+ε}) by actual zero density (Ingham + Guth–Maynard). The curvature block √T cancels its Gamma outer T^{-1/2}; summation over dyadic S and sampling logs is absorbed into ε. Both same signs for k≥1 thus contribute
\[
 O_\epsilon\left(N^{71/65+\epsilon}\sum_{1\le k<J}(N\eta)^{-k}\right)
 =O_\epsilon(N^{77/130+\epsilon}).
\]
Cutoff scaled derivatives are uniformly bounded by (5) and separated-center shell sum, supported in c'√N≤|S|≤2CN. The audited opposite-sign estimate of U16 §3 (including k=0) now applies by its absolute bound, O_ε(N^{71/130+ε}), with additional (Nη)^−k for k>0. It needs only this lower support and uniform supremum, not a raw hole shape. We obtain
\[
 (D\otimes D)(h_N(x+y-N))=Z_{\mathrm{inv}}(N)+O_\epsilon(N^{77/130+\epsilon}). \tag{10}
\]
This is the new unconditional real-beta and all-sign transfer; in particular (3) is not interpreted as an RH-only density identity.

## 5. Physical arithmetic transfer and its exact additive symbol

Use the audited D=B+E, B=dx−ΣΛ(n)δ_n, E compact distribution of order at most two near [0,2] and integrable density −1/[x(x²−1)] on x>2. For each h_{θ,N}=χ(1+t/N)check Fθ(t), all fixed derivatives are O_M(η(1+η|t|)^{-M}). The analogous fixed-base derivatives use scale 1. Applying the compact E pieces to x or y differentiates finitely many times and evaluates bounded regions. Then integration against dx or ΣΛ(m)δ_m of the derivative envelope costs O(log(2N)), since t=x+m−N, m≤3N/2 on support, and the translated lattice sum of η(1+η|t|)^{-M} is uniformly bounded. Integrable E tails obey the same bound uniformly in their input x; two-E terms also use finitely many derivatives (up to four) and integrable tails. Hence all E terms over O(1+Q²) pieces cost O((1+Q²)log N).

For B⊗B, the double atom term is Σ_m R(m)h_N(m−N), R(m)=Σ_{n+n'=m}Λ(n)Λ(n'). Fixed base and zero-hole terms have their exact original masses up to O_D(N^{-D}), because χ differs from 1 only at |t|≥N/4. For nonzero θ, underlying Fθ(0)=0 (the nearest nonzero rational center is ≫η). The tail of hθ at either half-axis boundary is controlled by one integration by parts of its linear carrier:
\[
 |\int_t^\infty h_{\theta,N}(s)ds|\ll_M \frac{\eta}{|\theta|}(1+\eta|t|)^{-M}\quad(t\ge0)
\]
and the analogous left tail for t≤0. The other half-axis may use the total mass, negligible. With m−N as the lower limit of a cross atom/continuous integral, and summing these tails over integer m, each nonzero center costs O(|θ|^{-1}log N). Integrating the tails for the first moment in the continuous-continuous term costs O(|θ|^{-1}). The central zero hole costs O(η^{-1}log N), and the fixed base O(log N), by ordinary nonoscillatory tails with exact mass subtracted. Since Σ_{θ≠0} |θ|^{-1}≪Q²log(2Q) by counting reduced a/q on the bounded support and summing harmonically near zero, the full arithmetic error is O((Q²+η^{-1})log²N). The **full** mass cancels because F_N(0)=0, including in full cardinal case; no estimate for ψ(N)−N needed. Thus (10) gives
\[
 Z_{\mathrm{inv}}(N)=\sum_m R(m)h_N(m-N)
     +O_\epsilon(N^{77/130+\epsilon}+(Q^2+\eta^{-1})\log^2N).       \tag{11}
\]
On h support m≤3N/2≤3X, so inserting V(n/X)V(n'/X) changes no terms. Let R_X(m) denote these weighted coefficients of S_X². We may remove χ now: m≤8X by support of V, and where χ≠1 the kernel difference is a sum of Schwartz terms at |t|≥N/4, bounded by O_D(N^{-D}); Chebyshev gives ∑_m |R_X(m)|≪X². Thus (11) has exactly Σ_m R_X(m)check F_N(m−N) as its main term, with negligible extra error. Periodization of F_N exactly equals A(α)(1−P_{Q_N,η_N}(α)); F_N is even so Fourier signs can be reversed. Ordinary Fourier inversion gives I_N in (IT). This proof does not approximate (1) by a linearized phase. Since Q²+η^{-1}≪√N, (IT) follows.

## 6. Critical endpoint variable-window maximal Parseval (no Gevrey)

For all X≤N≤2X fix Q₋=floor X^{1/4}, Q₊=floor(2X)^{1/4}, η₋=c(2X)^{-1/2}, η₊=cX^{-1/2}; let U be the circle outside every η₋/2 core for q≤Q₋. All masks for Q∈[Q₋,Q₊], η∈[η₋,η₊] have support in U. Their q-increment holes q>Q₋ lie inside U, and all η-derivative hole profiles (for any q) are supported on transition bands and also inside U. Across q, these hole supports are disjoint for the whole parameter range since 2π/Q₊²≥√2π X^{-1/2}>2η₊. This includes the zero-angle and π aliases, by circular distance.

The Dirichlet rational approximation with R=ceil(16π/η₋) gives for α∈U a reduced a/q with Q₋<q≤R, |α/(2π)−a/q|≤1/(qR)≤1/q² (mod integers). If q≤Q₋ it would be inside a forbidden core, contradiction. In particular the Vaughan inequality
\[
 |\sum_{n\le Y}\Lambda(n)e^{2\pi in\xi}|\ll (Y/\sqrt q+Y^{4/5}+\sqrt{Yq})\log^4(2Y),
\quad |\xi-a/q|\le q^{-2}
\]
followed by partial summation of V, gives sup_U|S_X|≪X^{7/8}log⁴(2X). For Y<q use the elementary bound Ylog(2Y)≤√(Yq)log(2Y); otherwise the stated Vaughan bound. Parseval and Chebyshev, Λ²(n)≤log(4X)Λ(n), show ∫|S_X|²≪Xlog(2X). Thus
\[
 E_X=\int_U|S_X(\alpha)|^4d\alpha\ll X^{11/4}\log^9(2X).
\]
A common base Fourier coefficient \(I_{Q_-,\eta}\) (with the full q≤Q₋ core removed, not the bare A) and q-increment Fourier coefficients suffice for varying Q. At fixed η each q-increment has support disjoint from the other increments and lies in U. Every q-prefix decomposes into at most L=1+ceil(log₂(Q₊+1)) dyadic blocks by binary expansion. Cauchy then Parseval, summing across disjoint blocks at each level, gives squared l² norm of the maximum over prefixes bounded by L² times the sum of individual frequency L² energies. The fixed base also has energy ≪E_X. Applying with multiplier A S_X², each bounded increment and base gives ∑_n sup_Q |I_{Q,η}(n)|²≪L² E_X.

For v=η/η₋∈[1,√2], all ∂_v I_{Q,vη₋} terms are the prefix of disjoint transition-band hole derivatives, with uniformly bounded multiplier ∂_v b((α−θ)/(vη₋))=−ζ b'(ζ)/v. They lie in U even for q≤Q₋. The same dyadic argument gives ∑_n sup_Q |∂_v I_{Q,vη₋}(n)|²≪L² E_X uniformly in v. Apply FTC then Minkowski:
\[
 \big\|\sup_{Q,v}|I_{Q,v\eta_-}(n)|\big\|_{\ell^2(n)}
 \le \big\|\sup_Q|I_{Q,\eta_-}(n)|\big\|_2
      +\int_1^{\sqrt2}\big\|\sup_Q|\partial_vI_{Q,v\eta_-}(n)|\big\|_2dv
 \ll L E_X^{1/2}.
\]
Selecting Q_N and η_N at each n=N is therefore legitimate, not an unjustified use of Parseval for N-varying masks. (IT) error squared over X integers is O_ε(X^{1+77/65+2ε}+X²log⁴X), strictly below X^{11/4} with e.g. ε=1/100. This proves (IMS) including the explicit log^{11} power (8 from squared Vaughan, 1 from L² of Λ, 2 from maximal prefix). No Gevrey derivatives of growing order are used.

## 7. Correction magnitude; raw versus inverse; remaining Goldbach obstacle

Let Z_raw(N) denote the original actual-beta same-sign statistic with window F_N, and C_N=Z_inv(N)−Z_raw(N). The independent U16 endpoint arithmetic and spectral step (T1), before replacing the nonlinear physical symbol, gives Z_raw as the physical convolution against
\[
 g_N^{raw}(t)=\frac{\chi(1+t/N)}{1+t/N}\check F_N(N\log(1+t/N))
\]
with error O_ε(N^{77/130+ε}+√Nlog²N). At the critical endpoint the earlier weighted A1 estimate, using r=(Nη²)^{-1}=c^{-2} fixed (constants may depend on c), bounds the periodized Fourier-symbol difference between this raw kernel and F_N by O(1), uniformly in α. Equivalently repeat the elementary local carrier bound: each raw scaled envelope is uniformly Schwartz by the same derivative argument but opposite chirp, and separated-center shell sum gives bounded physical symbols. Thus
\[
 |C_N|\ll N\log(2N)
\]
using ∫ |S_X|²≪Xlog X, (IT), and the raw physical identity. This does not give o(N). For fixed nonzero rational center (6) already shows order-one zero-window correction; the original compact Farey hole is not preserved.

More strongly, using the independent true raw leakage theorems endpoint-major-arc-leakage.md and full-critical-negative-leakage.md, the correction itself can be quantitatively large. For any fixed progression mod d with nonzero raw AP leakage constant, (IMS) and Cauchy give
\[
 \sum_{N\equiv r\;(d)}h(N/X)Z_{\mathrm{inv}}(N)
  =O_h(X^{15/8}d^{-1/2}\log^{11/2}(2X))=o(X^2/d),
\]
for fixed d (and uniformly for logarithmic d; h fixed smooth supported in (1,2)). In the full raw negative leakage setup, take its appropriate fixed d,r yielding arbitrary large negative normalized raw mean, or the slowly growing primorial d. Subtracting the raw mean from this negligible inverse mean proves:
* For each fixed C>0 there are infinitely many even N with C_N>C N𝔖(N).
* Under the separately proven quantitative raw leakage version there is an even N in every sufficiently large [X,2X] with C_N≥c_* N𝔖(N)logloglog X, possibly decreasing c_*>0.
* In fact the quantitative negative leakage and the new (IMS) combine into a **many-point** correction bound. For sufficiently large X, the logarithmic-modulus AP proof of the raw theorem gives
\[
 \sum_{N\equiv r(d)}h(N/X)[Z_{\rm raw}(N)+c_1 N\mathfrak S(N)\log\log\log X]
 \le-c_2 X^2 d^{-1}\log\log\log X,
\]
for suitable fixed positive c₁,c₂, d≪log^A X, r even. (Choose c₁ smaller than the margin in that proof.) On the subset where the bracket is negative, its absolute size is at most |Z_raw(N)|, since the added term is positive. The audited R2 actual-beta zeroth-order full-angle pointwise estimate says |Z_raw(N)|≪_ε X^{71/65+ε}, with Q and η at the critical endpoint. Thus the number of such N is ≫_ε X^{59/65−ε}/d times logloglog X, in particular ≫_ε X^{59/65−ε} after shrinking the ε used in the pointwise estimate and absorbing logarithms. Remove the at most O(X^{3/4}log^{11}X) values with |Z_inv(N)|≥X from (IMS). For every remaining N, use the positive absolute lower bound for 𝔖(N) on even N and N≥X. For sufficiently large X:
\[
 \boxed{C_N\ge(c_1/2)N\mathfrak S(N)\log\log\log X
 \quad\text{on at least }\gg_\epsilon X^{59/65-\epsilon}\text{ even }N\in[X,2X].}
\]
For ε<59/65−3/4 the removed exceptions have smaller order; larger ε follows by using a smaller one in the theorem. This gives a pointwise-large correction on a rigorously numerous set of actual even integers, with no required matching of numerical low-zero samples.
* Also whenever the raw AP mean is nonzero, Σ_{X≤N≤2X}|C_N|²≫X³ by Cauchy. Thus the correction is genuinely macroscopic in aggregate, not a harmless curvature error in the original spectral statistic.

These last corollaries are contingent only on the stated independent raw leakage theorem and (IMS), not on per-N Goldbach estimates. They make clear why the inverse repaired statistic cannot be substituted silently for the failed raw statistic. The full physical profile is now the **classical** critical Farey small-arc operator. Recovering a pointwise lower tail still requires genuine individual N cancellation. In addition, the classic pointwise major-arc extraction at Q=N^{1/4}, η=N^{-1/2} has a GRH error budget Q²Nη≈N (times logs) from the integrated squared errors: even adopting the earlier conditional GRH input does not automatically yield R(N)=N𝔖(N)+Z_inv+o(N) at this wider endpoint. The narrower reverse window with η=N^{-3/4} in 02_window_transfer_and_3quarters.md is a distinct conditional transfer; its RH-only absolute opposite-sign method cannot be simply combined with present all-angle U16 at that narrow width. We neither prove Goldbach nor give a new genuine Goldbach exception count.

The mechanism removes the spurious raw Fresnel leakage on the correct physical side; it does not remove the ordinary binary prime correlation obstruction. The minimal additional statement needed for a pointwise implication is a suitable one-sided bound on this true additive minor coefficient plus an o(N) singular-series extraction at a compatible scale, not additional formal Taylor terms in critical raw log geometry.

## 8. Simpler explicit inverse-quadratic-Fresnel correction (also full spectrum)

The exact inverse warp (1) can be replaced by a readily computed explicit inverse quadratic chirp, with the same quantitative transfer and endpoint theorem. Keep the full underlying F_N, and use original base B₀. For each hole define
\[
 J_{\theta,N}(\zeta)
   =\int_{\mathbb R}\check A_{\theta,N}(z)
          e^{i\zeta z-i\theta z^2/(2c^2)}dz,\qquad
 L_N^{\mathrm{Fr}}(\nu)=B_0(\nu)-
       \sum_{\theta}J_{\theta,N}((\nu-\theta)/\eta).
\]
For θ=0 the integrand has no chirp, so J_{0,N}=A_{0,N}; for θ nonzero one may also use the usual Fresnel-kernel integral against the compact A_{θ,N}. Put W_N^{Fr}=a(ν/η)v(ν)L_N^{Fr}, and let Z_Fr be the finite same-sign true-beta statistic (2) with W_N^{Fr} in place of W_N^{inv}. Reflection-conjugation holds because B₀,b are real even; the pair of centers θ,−θ and underlying A_{−θ,N}(z)=A_{θ,N}(−z) give J_{−θ,N}(−ζ)=conj(J_{θ,N}(ζ)).

**Uniform first correction bound.** For a hole keep η,e=(Nη)^{-1} and A fixed. Put r=e/η=c^{-2}, and for 0≤k≤e set
\[
 \widetilde H_k(z)=e^{kz}\chi(e^{kz})\check A_{\theta,N}(r_k(z))
       \exp\left[-i\theta r z^2\int_0^1(1-s)e^{skz}ds\right].
\]
At k=0 this is check A(z)exp(−iθz²/(2c²)); at k=e it is exactly H in (3). The constant r is held fixed in interpolation, which is why differentiating in k no longer incurs η^{-1}. The integral expressions for r_k and the phase show that every fixed mixed z and first k derivative of the non-Schwartz factors is polynomially bounded in |z| on cutoff and its derivative support; |r_k(z)|≍|z| there. Chain and product rules give sup_z (1+|z|)^M|∂_z^j∂_k \widetilde H_k|≪_{j,M,c}1. Integrate k from 0 to e: in every fixed Schwartz seminorm the difference between the exact and inverse-quadratic envelopes is O(e)=O_c(N^-1/2). For each hole the Fourier scaled profiles, including arbitrary fixed scaled derivatives, differ by O_{j,M}(e(1+|ζ|)^{-M}). The fixed base inverse transform differs from B₀ in all fixed Schwartz seminorms by O(N^-1), from the same formula with θ=0 and scale 1.

Thus the difference windows after the same cutoffs have exactly the shifted-Schwartz decomposition of §4 with an **extra factor N^-1/2** in all seminorms. Apply R2 and the actual-beta density estimate, now directly to the zeroth-order same-sign difference sum (no Taylor d terms needed):
\[
 \boxed{Z_{\mathrm{Fr}}(N)-Z_{\mathrm{inv}}(N)
      =O_\epsilon(N^{71/65-1/2+\epsilon})
      =O_\epsilon(N^{77/130+\epsilon}).}
\]
In particular both (IT) and (IMS) hold with Z_Fr. Tiny low and high cutoffs also follow immediately for L_N^{Fr}: on low core B₀−A_{0,N}(ν/η)=0, and all nonzero-center Schwartz tails are negligible; upper-frequency tails use compact base and (uniformly Schwartz) J's. The full spectrum is covered. This simplified variant is useful because the precise quadratic chirp alone captures the order-one critical contamination and the nonquadratic remainder is now of sublinear spectral size. It is not a purely perturbative first-order correction to the original raw window.

## 9. Strengthened all-b and almost-linear macroscopic correction count

Use the independently confirmed *all-b* raw theorem in full-critical-negative-leakage.md §1 and §7 (c=1, W₀ nonnegative cardinal with support in (−2π,2π)). Briefly, for B=∫b≤2 the exact positive Fresnel phase at θ=π gives Re K(π)≥B/(2π), since cos(π/4−z²/(2π))≥1/√2 for |z|≤1. Cardinality gives L_e(0)≤1/2−B/(4π), while the aliases of π/2 give L_e(π/2)≥1−B/π. Thus their gap is ≥1/2−3/(2π)>0 for **every** admissible b, forcing a negative nonzero even Fourier coefficient of L as before. The primorial amplification follows unchanged. This confirms no small-mass restriction is imposed for the following stronger corollaries.

First, the raw physical symbol itself is uniformly bounded on the circle at c=1 (every local carrier has uniformly Schwartz envelope, with separated-center shell sum). Its T1 exact physical transfer then gives |Z_raw(N)|≪Nlog(2N), by ∫|S_X|²≪XlogX; this strengthens the density-only N^{71/65+ε} pointwise bound in §7. Fix ε>0. In the independently audited logarithmic-modulus raw mean choose Y=a_ε loglog X with small fixed a_ε>0, so d=D_Y≤(log X)^ε by Chebyshev. The adjusted choice preserves log Y∼logloglog X and the negative AP average margin:
\[
 \sum_{N\equiv r(d)}h(N/X)[Z_{\rm raw}(N)+c_1N\mathfrak S(N)\log\log\log X]
 \le-c_2 X^2d^{-1}\log\log\log X .
\]
As before each negative weighted contribution is at most a constant times Xlog X, so the negative-tail set has cardinality ≫_ε X logloglog X/(log X)^{1+ε}, not just a power X^{59/65−ε}.

Remove from this set the O(X^{3/4}log^{11}X) exception integers where |Z_inv|≥X (the same bound for Z_Fr). The removed set has strictly smaller order. Using 𝔖(N) uniformly bounded below for even N, we obtain the sharp stronger quantitative implication
\[
 \boxed{Z_{\rm inv}(N)-Z_{\rm raw}(N)\ge c_3 N\mathfrak S(N)\log\log\log X}
\]
at ≫_ε X logloglog X/(log X)^{1+ε} even N in every sufficiently large [X,2X], likewise for Z_Fr (or both simultaneously, by removing both exceptional sets).

Also a uniform correction mean-square lower follows: on this progression the weighted inverse mean is o(X²/d), by §7. Therefore |∑ h(N/X) C_N|≫X² logloglog X/d there. Using ∑_{N≡r(d)}h(N/X)^2≪X/d in Cauchy–Schwarz gives
\[
 \boxed{\sum_{X\le N\le2X}|C_N|^2\gg_\epsilon
       \frac{X^3(\log\log\log X)^2}{(\log X)^\epsilon}.}
\]
These two stronger statements supersede the weaker power-count and X³-level correction bounds in §7 (and are mutually compatible with (IMS), since the latter is for the *corrected* spectrum, not the correction). The proof applies equally to any corrected real sequence with a power-saving mean square; the inverse-Fresnel construction is an explicit actual-beta zero statistic achieving this requirement.

Conditional addendum: in the separately audited Dirichlet-GRH quantitative raw theorem with d≤X^κ, any fixed κ<1/4, the same corrected AP mean is indeed o(X²/d) since its ratio is O(X^{-1/8}d^{1/2}log^{11/2}X). Its loglog X raw relative divergence and count give macroscopic correction of that order on at least ≫_κ X^{1−κ}loglog X/log X points after excluding o(X^{1−κ}) corrected exceptions (the proof of the raw AP theorem permits that choice of d). This last assertion is explicitly conditional; the all-b and near-linear triple-logarithm result above is unconditional.

Independent audit of §§2–7 (including low-core Taylor cancellation, R2 Schwartz tails, arithmetic endpoints and maximal Parseval) passed; §8 is the simpler direct consequence of the same verified operator estimates and §9 incorporates the separately independently confirmed strengthened raw theorem.

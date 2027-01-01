# Smooth intermediate self-dual transfer to the all-gap and far-gap signed radical estimates

January 1, 2027. Unified record of the exact intermediate transforms, remainders, stationary weights and scale transfer. For smooth common determinant-frequency dyads only, the all-gap result reaches U≤T^(5/2−2δ), and the genuinely far-gap result reaches U≤B K^(−1/3)ρ^(22/9) C0^(−5/3). Generic U near B and sharp dyad endpoints in the larger ranges remain unresolved.

## Part A: exact action and remainders

January 1, 2027. First component proof for the \emph{same} common smooth determinant-frequency dyad and the joint quadratic Poisson chart. It supplies the exact subsequent stationary action, all error estimates (including the initial correction), and the equal-a sector. The separated weights and application of the established all-gap radical estimates are treated by the other part of the joint proof. This note claims no new global exponent independently.

Use \(U\asymp tBH\), \(V=A^2U/B=HU/K\), \(\Lambda=UH\),
\(1\lesssim U\lesssim B\), \(P\asymp C_0H\),
\(N=UK\), \(P'=N\rho^2\). The centered target is
\(\mathcal L\rho^{-1/3}=AKH\rho^{-1/3}\).
All t dyads used here have a fixed smooth cutoff, not sharp boundaries.
Let \(d=a-a'\), \(Q=aa'\). Retain the positive stationary label ranges
\(n,n'\asymp U,\ m,m'\asymp V\) of the joint four-variable Poisson chart.
Its exact action is
\[
 \frac m{a^2}-\frac{m'}{a'^2}
 +\frac{n m'a^2-n'ma'^2-dmm'}{tQ^2}.                    \tag{1}
\]
The finite terms in this formula are never removed.

## 1. Initial stationary expansion must include its correction

In the normalized four-variable integral the quadratic Hessian has size \(\Lambda\) and uniformly nonsingular normalized matrix. Use its exact Gaussian Fourier formula through the first correction, namely the leading factor times two Taylor terms \(1+c_1/\Lambda\) in the quadratic dual exponential. More precisely, the two coefficients are smooth linear combinations of the normalized amplitude and its second derivatives at the critical point, with bounded coefficients from the Hessian inverse. The remainder is \(O(H^2K^2\Lambda^{-4})\) per central dual, by the uniform fourth Fourier moment of the smooth amplitude. Both retained weights and all fixed normalized derivatives in the remaining parameters are bounded on the fixed enlarged support; this follows also directly from the explicit critical coordinates and normalized Hessian. At a critical point outside the original compact support the retained coefficients are zero. The noncentral modes have rapidly summable integration-by-parts tails as in the original chart.

The total absolute second remainder, restoring the t width \(U/(BH)\)
and \(H/C_0\), before any further cancellation, is
\[
 O\left(A^2U^2V^2\,H^2K^2\Lambda^{-4}\frac{U}{BC_0}\right)
 =O(A^2 U/(BC_0)).
\]
Its ratio to the target is \(O(\rho^{4/3}U/(C_0 K H))\), power-small
uniformly for \(U\lesssim B\). Merely bounding the first correction
absolutely at this first step would not suffice in the upper
intermediate dyads; we carry it to the next Poisson step.

After extracting the leading normalized constant, the outside
prefactor for the remaining sum and normalized t integral is
\(K^2/(BC_0 U)\). The first correction has this same prefactor times
\(\Lambda^{-1}\) and another smooth weight.

## 2. Exact quadratic stationary integral in \(m'\) and reciprocal t

Write \(q=n a^2,\ c=n'a'^2,\ x=q-dm\).
The physical support has \(x\asymp UA^2>0\), because
\(\mathfrak x=n a^2/m-a\asymp B>0\) and \(x=m(\mathfrak x+a')\).
Poisson in \(m'\), subtracting the integer dual \(\ell m'\), gives the phase
\[
 m/a^2 + m'\bigl(x/(tQ^2)-L\bigr)-cm/(tQ^2),
 \qquad L=\ell+1/a'^2.
\]
On substituting \(s=U/(BHt)\) this is exactly a bilinear quadratic
in the normalized coordinates \(s,m'/V\) (plus linear terms).
The mixed Hessian has size \(\Lambda\), because
\(VxBH/(UQ^2)\asymp V K=\Lambda\). Its signature is zero.
Stationarity gives exactly
\[
 t_*=\frac{x}{Q^2 L},\qquad m'_*=\frac{cm}{x},\qquad
 \ell\asymp K>0,\qquad
 \psi(m)=m/a^2-\frac{L c m}{q-dm}.                      \tag{2}
\]
The stationary amplitude in these two variables is \(V/\Lambda=1/K\)
times a uniformly smooth normalized weight (including the reciprocal
t Jacobian); the per-dual remainder is \(O(V\Lambda^{-2})\).
This is again the exact bilinear Gaussian formula with a bounded
second Fourier moment, so the main weight vanishes if the stationary
point is outside the input smooth support. The noncentral \(\ell\)'s
are summably power-small by integration by parts in \(m'\): on the
positive physical support its normalized derivative is separated at
scale \(\Lambda\) for \(\ell\) outside a fixed enlarged positive K range,
and improves with the further linear displacement.

The total absolute two-variable remainder is
\[
 O\left(A^2 U^2 V K\cdot
   \frac{K^2}{BC_0 U}\cdot\frac{V}{\Lambda^2}\right)
 =O(A^2 U K/(BC_0)).
\]
Its ratio to the target is \(O(\rho^{4/3}U/(C_0H))\), a power saving.
The first correction retained in Section 1 has, after this same
stationary step, an absolute main bound of the same size: replace
\(V/\Lambda^2\) in the preceding expression by
\(\Lambda^{-1}V/\Lambda\).
Its own remainder is smaller. Thus only the leading weights need
be retained from now on. This treatment allows the whole
\(U\lesssim B\) scale, not just \(U\lesssim\sqrt K\).

The prefactor multiplying the remaining \(m\)-sum of \(e(\psi(m))\)
is consequently \(K/(BC_0 U)\).

## 3. Second B-process and its exact finite action

For nonzero \(d\), write \(G=|d|\) in a dyadic gap range. On the
stationary physical compact support, \(q,c,x\asymp UA^2\).
Poisson in \(m\) with dual \(-p\), \(p\asymp K>0\), has the equation
\[
 \psi'(m)+p=1/a^2+p-\frac{L c q}{(q-dm)^2}=0.
\]
The unique physical solution is
\[
 q-dm_*=\sqrt{\frac{L c q}{p+1/a^2}}>0.
\]
Evaluate the action, using \(m=(q-x)/d\); this gives
\[
 \psi(m_*)+p m_*
 =\frac{(\sqrt{L c}-\sqrt{(p+1/a^2)q})^2}{d}
 =\boxed{\frac{
 (\sqrt{n'(1+\ell a'^2)}-\sqrt{n(1+p a^2)})^2}{d}}.     \tag{3}
\]
In particular (3) is the exact radical a-gap action (up to orientation
and conjugation). This calculation requires the two finite terms in
(1), and hence gives the genuinely affine action, not only its
homogeneous approximation.

The second derivative is
\(\psi''(m)=-2 L c q d/(q-dm)^3\), of sign \(-d\) and absolute size
\(K G/(U A^2)\). In the \(m/V\) coordinate the stationary parameter is
\(V^2 K G/(U A^2)=P'G\). All fixed higher normalized derivatives
are \(O(P'G)\) after subtracting the linear dual; the stationary
Hessian is bounded below at this scale. This parameter grows
polynomially for every \(G\ge1\), since \(P'=UK\rho^2\gg1\).

Use a fixed enlarged physical interval for \(m/V\), preserving
\(x\asymp UA^2\) and \(\mathfrak x\asymp B>0\); the actual support
may be partitioned into a fixed number of such intervals. Within
it the derivative is monotone, with variation \(O(KG/B)\).
Dual \(p\)'s outside its derivative range enlarged from the original
compact support have derivative separation \(\gg P'G\) in the
normalized coordinate (and growing with remote displacement).
Integration by parts gives arbitrary power savings, summably over all
remote duals; there are only polynomially many other labels.
For a stationary point in the enlarged interval, the ordinary
one-dimensional expansion with smooth extension by zero gives the
leading amplitude \(V/\sqrt{P'G}\), constant signature \(e(-\operatorname{sgn}(d)/8)\),
and error \(O(V(P'G)^{-3/2})\). These bounds remain valid for a
stationary point outside the original support. Thus the leading
prefactor for the resulting radical sum is precisely
\[
 \frac{K}{BC_0 U}\cdot\frac{V}{\sqrt{P'G}}
       =\frac{H}{BC_0\sqrt{P'G}},                       \tag{4}
\]
matching the normalized original a-gap stationary action.

For the error count put \(N_1=np,\ N_2=n'\ell\), actual products with
divisor-many representations, of size \(N=UK\).
On the above enlarged stationary support,
\[
 \sqrt{n'(1+\ell a'^2)/(n(1+p a^2))}
     = x/q=1-d/(\mathfrak x+a),
\]
so after removing the relative \(O(1/(A^2K))\) finite corrections,
\(\sqrt{N_2/N_1}=(a/a')(\mathfrak x+a')/(\mathfrak x+a)
(1+O(1/(A^2K)))\).
As \(\mathfrak x\asymp B>0\), this implies
\(|N_1-N_2|\asymp NG/A\) for occupied pairs; the finite correction is
smaller than \(G/A\) even for \(G=1\).
The upper bound \(O(N^2G/A+N)\) for possible product pairs is valid
regardless of the smallness of \(NG/A\).
Together with \(O(AG)\) label pairs, the third stationary remainder
after all factors is at most
\[
 O_\epsilon\left(X^\epsilon\frac{H}{BC_0(P')^{3/2}}
      (N^2\sqrt G+A N/\sqrt G)\right).
\]
Divide by the target: the two ratios are respectively
\[
 O_\epsilon\left(X^\epsilon
 \frac{\sqrt{N G}}{A B C_0 K\rho^{8/3}}\right),\qquad
 O_\epsilon\left(X^\epsilon
 \frac1{B C_0 K\sqrt{NG}\rho^{8/3}}\right).
\]
Both are power-small uniformly for \(1\lesssim U\lesssim B,\ G\le O(A)\)
in the adjacent boxes. All nonstationary tails are smaller.

## 4. Equal labels

When \(d=0\), the phase in (2) is exactly linear in \(m\):
\[
 \psi(m)=m\left(1/a^2-(\ell+1/a^2)n'/n\right).
\]
Poisson in \(m\) with dual \(-p\) localizes its normalized derivative
to the quantity
\[
 \frac Vn\left(np-\ell n'+(n-n')/a^2\right).
\]
If \(np\ne\ell n'\), its absolute value is at least \(cV/U\), since
\(|n-n'|/a^2=O(U/A^2)=o(1)\). The scale \(V/U=A^2/B\) grows by a
fixed power, so integration by parts gives summably small terms.
The remaining exact equality \(np=\ell n'\) has
\(O_\epsilon(X^\epsilon U K)\) choices of products and factor labels,
by the divisor bound. For these the \(m\)-sum is \(O(V)\).
Including the prefactor \(K/(BC_0 U)\) and \(O(A)\) labels, the total
is \(O_\epsilon(X^\epsilon A U K H/(BC_0))\).
Its ratio to the target is \(O_\epsilon(X^\epsilon \rho^{1/3}U/(BC_0))\),
within the budget for \(U\lesssim B\).
No stationary phase in \(m\) is used in this zero-gap case.

The identities (3)--(4) and the preceding remainder analysis apply
to the exact same unmasked common t dyads. They justify transfer
to whatever signed estimates are established for the smooth
radical a-gap weights on the indicated product scale. That transfer
requires verifying those new weights in the relevant averaging
directions and retaining the exact support conditions; it does not
come from phase equality alone.

Independent mathematical cross-check passed the action, remainders and equal-label sector.


## Part B: weight verification and scope of transfer

2027-01-01. Builds on the exact stationary action and error proof in Part A, proving the derivative and transfer hypotheses needed to use the earlier all-gap lower-product and mixed far-gap results. The intermediate dyad is the exact unmasked common determinant-frequency integral with a *smooth fixed normalized t cutoff*. No sharp t enlargement is inferred from these derivative estimates.

Use \(U\asymp tBH\), \(V=A^2U/B=HU/K\), \(N=UK\), \(P'=N\rho^2\), \(P\asymp C_0 H\), \(t_0=U/(BH)\), \(1\lesssim U\lesssim B\). The centered determinant target is \(\mathcal L\rho^{-1/3}=AKH\rho^{-1/3}\). Three exact Poisson/stationary steps and their remainders are given in the Part A. They leave, for nonzero gap \(G=|a-a'|\), the action
\[
 \frac{(R_2-R_1)^2}{a-a'},\quad
 R_1=\sqrt{n(1+p a^2)},\quad R_2=\sqrt{n'(1+\ell a'^2)},
\]
with actual integers \(p,\ell\asymp K,\ n,n'\asymp U\), products \(N_1=np,\ N_2=n'\ell\asymp N\). The amplitude of this last stationary mode is
\[
 \frac{H}{BC_0\sqrt{P'G}}\times\text{smooth normalized weight}
\]
and its constant Hessian signature is fixed by the sign of the gap. The Part A independently controls the zero-gap contribution and all three stationary remainders on the entire \(U\lesssim B\) range. The comparison of this prefactor to the earlier x-stationary prefactor is *exact in scale*:
\[
 \frac{H/(BC_0\sqrt{P'G})}{(H^2/B)/\sqrt{P'G}}
 =\frac1{HC_0}\asymp\frac1P.
\]
The target is likewise \(1/P\) times the earlier squared centered density target \(PAKH\rho^{-1/3}\). This alone is not a transfer: smooth weight properties must be checked.

## 1. All normalized derivatives before the last stationary step

The first joint four-variable Gaussian expansion and its retained correction have smooth weights with all fixed-order derivatives in the requisite normalized label variables, not only at fixed a,a'. To see this, use the exact critical values:
\[
 h/H=\frac{m'/V}{(t/t_0)(a'/A)^2},\qquad
 h'/H=\frac{m/V}{(t/t_0)(a/A)^2},
\]
\[
 k/K=\frac{n'/U+(d/B)(m'/V)/(a'/A)^2-t/U}
              {(t/t_0)(a/A)^2},
 \quad
 k'/K=\frac{n/U-(d/B)(m/V)/(a/A)^2-t/U}
              {(t/t_0)(a'/A)^2},
\]
where \(d=a-a'\). Here \(t_0 K=U/A^2\), \(t_0 A^2K=U\), and all quantities substituted into the original smooth weights are in their compact normalized ranges. Denominators stay bounded away from zero. In gap coordinates \(a/A,g/G\), \(g=a'-a\), the factors \(a'/A=a/A+(G/A)g/G\) and \(d/B=-(G/B)g/G\) have uniformly bounded derivatives for \(G\lesssim A\). The normalized Hessian and its inverse have smooth bounded derivatives as well, by the nondegenerate cross-pair determinant. Extend zeros smoothly outside the occupied normalized compact region; the Part A discards the correction and its remainder absolutely after the next stationary step.

The exact reciprocal-t and m' Gaussian step's main weight is a smooth evaluation at
\[
 t_*=\frac{n a^2-dm}{a^2a'^2(\ell+1/a'^2)},\qquad
 m'_*=\frac{n'a'^2m}{n a^2-dm}.
\]
Indeed let \(L_m=(n a^2-dm)/(a^2a'^2)\) and \(\mathfrak x=na^2/m-a\). On the positive support \(L_m/(t_0 K)\asymp1\) and
\[
 \frac{L_m}{t_0 K}
 = \frac{n/U}{(a'/A)^2}
   -\frac{(d/B)(m/V)}{(a/A)^2(a'/A)^2}.
\]
Likewise \(m'_*/V\) is the smooth rational function
\[
 \frac{(n'/U)(a'/A)^2(m/V)}
 {(n/U)(a/A)^2-(d/B)(m/V)} .
\]
Both denominators have uniform positive lower bounds on the relevant support: the latter is \(m(\mathfrak x+a')/(UA^2)\). The ratio \(t_*/t_0=(L_m/(t_0K))/(\ell/K+1/(K a'^2))\), the reciprocal s Jacobian and normalized mixed Hessian determinant are all smooth in these same coordinates with bounded derivatives. The smooth input t cutoff is composed with \(t_*/t_0\), retaining smooth extension by zero. Therefore the weight in the last m B-process has uniform bounded derivatives in normalized \(a/A,g/G,n/U,n'/U,\ell/K,m/V\). No arbitrary nonsmooth mask was introduced. The finite terms are kept in its phase as in the Part A.

## 2. Derivatives of the final radical weight and exact x support

The last m stationary condition gives
\[
 q-dm_* =q\,R_2/R_1,\qquad q=n a^2.
\]
For \(d\ne0\) this implies
\[
 \mathfrak x_*=\frac{q}{m_*}-a
       =\frac{aR_2-a'R_1}{R_1-R_2},
\]
the **same exact x critical point** as in the earlier original stationary proof. In particular it is on a common compact positive B-sized interval; all stationary support conditions used there hold. The critical normalized variables simplify further to
\[
 \frac{m_*}{V}=\frac{(n/U)(a/A)^2}{\mathfrak x_*/B+\rho(a/A)},\qquad
 \frac{m'_*}{V}=\frac{(n'/U)(a'/A)^2}{\mathfrak x_*/B+\rho(a'/A)} .
\]
The normalized last Hessian is also a smooth nonvanishing function of the displayed normalized parameters: its magnitude is
\[
 |\psi''(m_*)|=\frac{2(\ell+1/a'^2)n'a'^2\, n a^2 |d|}
                    {(n a^2-dm_*)^3}.
\]
Multiplying by \(V^2/(P'G)\) leaves a positive smooth bounded factor with bounded derivatives in the above compact coordinates. Its square root inverse is likewise smooth. Thus the derivative issue reduces to \(\mathfrak x_*/B\) itself.

Write \(R_i=a_i\sqrt{N_i}+e_i\), with the exact error
\[
 e_1=\frac{n}{R_1+a\sqrt{N_1}},\qquad
 e_2=\frac{n'}{R_2+a'\sqrt{N_2}}
 =O(U/(A\sqrt N)).
\]
On stationary support the Part A verifies \(|N_1-N_2|\asymp NG/A\), with finite error negligible even at \(G=1\). Consequently the earlier quotient estimates apply literally: \((R_2-R_1)/(G\sqrt N)\asymp\rho\) (with the appropriate fixed sign), and \((aR_2-a'R_1)/(AG\sqrt N)\ll1\), both with all bounded normalized derivatives in \(a/A,g/G\) at fixed factor choices. Thus \(\mathfrak x_*/B\) is \(\rho\) times their signed ratio, and its j-th derivatives are \(O_j(\rho^{-j})\). Insert smooth cutoffs on the normalized nonvanishing denominator, equal to one on the actual critical support, as in the established derivative proof; they obey the same bound. The finite action correction from replacing exact radicals by their homogeneous parts has magnitude \(O(U/B)\lesssim1\), and its derivatives of order j are \(O_j((U/B+1)\rho^{-j})\) by the same difference-of-squares argument. It is retained as a phase factor in the weight. This proves all normalized \(a,g\) derivative hypotheses of the all-gap lower-product double-Poisson theorem, with \(D_0=C_0/\rho\) a harmless upper bound. If \(N G/A\lesssim1\), the earlier direct small-gap absolute bound applies to the same support and normalized prefactor.

For the genuinely far gap \(G\asymp A\), verify also the finer factorization derivative hypothesis of the mixed radical-fourth theorem. Use normalized independent variables \(N_i/N,\ p/K,\ell/K\). Then \(n/U=(N_1/N)/(p/K)\), \(n'/U=(N_2/N)/(\ell/K)\) are smooth with bounded derivatives. At fixed N_i, the homogeneous parts \(a_i\sqrt{N_i}\), and their homogeneous differences, do not depend on \(p/K,\ell/K\); every derivative in these latter variables of the normalized radical errors \(e_i/(G\sqrt N)\) has size \(O_j(1/(AKG))\). This remains true with additional normalized \(a,g,N_i\) derivatives on \(G\asymp A\). In differentiating the quotient for \(\mathfrak x_*/B\), each block of derivatives containing a factorization-variable derivative hits such a small error and cancels the corresponding reciprocal \(\rho\) from the denominator. Derivatives in the other normalized variables cost at most \(\rho^{-1}\) each. The direct factorization dependence through \(n/U,n'/U,p/K,\ell/K\) is smooth and bounded in the formulas of §1 and the above stationary coordinates. In the finite action correction, derivatives purely in factorization variables hit only \(e_i\), while the homogeneous radical difference remains independent of them; these derivatives cost \(O_j(U/B+1)\lesssim C_0\) per order, and each further derivative in the other normalized coordinates costs at most \(\rho^{-1}\). Thus the normalized final weight has exactly the anisotropic derivative bounds used in the earlier mixed theorem: other derivatives \((C_0/\rho)\) per order and factorization derivatives \(C_0\) per order. The later double-Poisson stationary changes, angular/radial variables, and smooth Fourier separation in that theorem preserve these bounds just as proved there. There is no claim that a divisor-weighted product coefficient is itself smooth as a function of the integer product; the factorization variables remain separate until the spacing/Hölder steps.

## 3. Transfer and quantitative scope

The leading stationary signature is constant within each gap sign. Reversing the ordered labels or conjugating the phase, as appropriate, matches the signed radical action from the previously audited x-stationary proof. Its homogeneous part modulo integer phase is the same \(a\)-quadratic translated gap action; the exact finite correction has just been kept in the new weight. The physical support relation and product factorization counts are also identical. Therefore apply:

- All-gap lower-product theorem \`2027-01-01-centered-x-all-gap-lower-product-dyads.md\`, with \(N'=N=UK,\ P'=N\rho^2\), \(D_0=C_0/\rho\). The normalized ratio is unchanged because both prefactor and target are divided by \(P\). Its cutoff \(P'\lesssim\sqrt{PA}\rho^{11/6}/\sqrt{C_0}\) becomes
\[
 \boxed{U=tBH\lesssim B K^{-1/2}\rho^{4/3}=T^{5/2-2\delta}.}
\]
This controls all a-gap dyads for those intermediate smooth t dyads, including zero gap and small \(NG/A\) sectors by the established remainders/direct bounds.
- On the genuinely far gap \(G\asymp A\), mixed ordinary/product fourth theorem \`2027-01-01-centered-x-far-gap-mixed-radical-fourth.md\`, using its checked anisotropic derivative hypotheses from §2. Its product cutoff \(P'\lesssim(P^2A)^{1/3}\rho^{25/9} C_0^{-7/3}\) becomes
\[
 \boxed{U\lesssim B K^{-1/3}\rho^{22/9} C_0^{-5/3}.}
\]
At balance these are \(T^{5/2}\) (all gaps) and \(T^{8/3}\) (far \(G\asymp A\)); at maximal adjacent \(C_0\lesssim\rho^{-1/3}\) the far bound is \(T^{8/3-31\delta/9}\). The far-gap improvement does not automatically apply to smaller intermediate \(G\), exactly as in the source theorem.

The transfer is a genuine intermediate-frequency enlargement because \(U=tBH\) is smaller than the full high product scale \(B\) over these dyads. It is also a precise self-duality barrier: for \(U\asymp B\) the same previously unresolved generic high-product signed covariance returns. The smooth t partition can be selected independently of labels, so the separately proved continuous-reference deletion for these high normalized \(UH\) frequencies applies. Sharp t boundaries were separately treated in the smaller signed sector \(U\lesssim T^{2/3+\delta/9}C_0^{2/3}\); the larger current derivative-based transfer requires fixed smooth dyad cutoffs. No full intermediate or global C3 bound is claimed.

Independent mathematical cross-check passed the normalized weights and transfer cutoffs. No full endpoint estimate follows.

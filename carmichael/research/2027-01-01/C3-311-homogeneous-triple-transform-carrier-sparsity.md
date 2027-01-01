# C3-311: Homogeneous high-dual triple transform: exact zero carriers and large common divisors

January 1, 2027. This is a restricted signed-sector result for smooth high-frequency dyads of the previously reviewed Fejér majorant. The final generic signed mean remains open. The arithmetic zero-carrier lemma concerns the auxiliary equation \(hE=Ds\), not the original equation \(hE=Ds+a\).

## 1. Two unconditional divisor completions

Fix positive integers \(a,k\) of polynomial height in \(X\), with \(a\asymp A\lesssim B\), and put \(D=1+a^2k\). Let \(b,c\asymp B\) be positive integers (coprimality is NOT imposed), let \(h>0\) be an integer of polynomial height, and set
\[
 s=b+c,\quad E=bc+a(b+c),\quad t=hE-Ds.
\]
Write
\[
 b=d b_0,\quad c=d c_0,\quad (b_0,c_0)=1,\quad
 g=(d,b_0+c_0),\quad d_1=d/g,\quad s_1=(b_0+c_0)/g,\quad w=dg.
\]
Then
\[
 (E,s)=w,\qquad s=w s_1,\qquad E=w Q,\qquad
 Q=d_1 b_0c_0+a s_1,\quad (Q,s_1)=1.
\]
Indeed \((d b_0c_0+a(b_0+c_0),b_0+c_0)=(d,b_0+c_0)\), by coprimality. Also \(w\mid t\), and writing \(T=t/w\) gives
\[
 h Q=D s_1+T.
\]
The ranges are \(Q\asymp B^2/w\), \(s_1\asymp B/w\), since \(a\lesssim B\).

### Lemma 1 (exact zero carrier)
The number of \((b,c,h)\) for fixed \(a,k\) satisfying \(hE=Ds\) is \(O_\epsilon(X^\epsilon B^{1/2})\).

Proof. The coprimality \((Q,s_1)=1\) gives \(Q\mid D\). There are divisor-many \(Q\). Fix one of them. One enumeration uses \(w\asymp B^2/Q\), with \(E=wQ\). The product \((a+b)(a+c)=E+a^2\) determines divisor-many positive \(b,c\), and \(h=Ds/E\) is forced. This costs \(O_\epsilon(X^\epsilon B^2/Q)\). A different enumeration uses \(s_1\asymp Q/B\). Since \(Q-a s_1=d_1 b_0c_0>0\), there are divisor-many positive ordered factorizations \((d_1,b_0,c_0)\). Recover \(g=(b_0+c_0)/s_1\), \(d=g d_1\), \(b=d b_0,c=d c_0\), \(h=(D/Q)s_1\), rejecting noninteger or out-of-box candidates. This costs \(O_\epsilon(X^\epsilon Q/B)\). Both ranges have a positive lower constant when the cell is occupied, so their upper bounds absorb additive 1. The minimum of the two costs is at most their geometric mean \(O_\epsilon(X^\epsilon\sqrt B)\). Sum over \(Q\mid D\). No prime-squarefree condition on \(D,h,b,c\) has been used.

### Lemma 2 (near carrier with large \(w\))
For \(1\le W\ll B\), \(U\ge1\), the number of actual integer \((b,c,h)\) satisfying \(|t|\le U\) and \((E,s)=w\ge W\) is
\[
 O_\epsilon\!\left(X^\epsilon\frac B W(1+U/W)\right).
\]
For polynomial-height \(U,W\), proof: enumerate positive \(s_1\ll B/W\) and integer \(T\) of either sign with \(|T|\le U/W\). There are \(O((B/W)(1+U/W))\) possibilities. The positive integer \(D s_1+T=hQ\) has divisor-many factorizations into \(h,Q\); reject nonpositive right sides immediately. Then \(Q-a s_1=d_1 b_0c_0>0\) has divisor-many factorizations. Recover \(g=(b_0+c_0)/s_1\) and \(d=g d_1\), and thus \(b,c\) exactly. The recovered \(w\) and \(t=wT\) are checked rather than separately enumerated. This accounts for all gcd patterns. If \(W\) exceeds the uniform upper bound for \(w\), the sector is empty. This is an ordinary nonnegative upper count; it gives no cancellation in the generic \(w=1\) sector.

## 2. Smooth high-frequency reduction, with the exact angular matrix

We record a transfer of these arithmetic counts to a *smooth* \(r\)-dyad of the reviewed stationary expansion. This supplemental analytic argument does not automatically apply to arbitrary discontinuous masks or arbitrary \(r\)-coefficients. The two arithmetic lemmas are independent of this transfer.

Use adjacent scales \(X=T^{21}\), \(A=T^{3-\delta}\), \(B=T^3\), \(K=T^{1+4\delta/3}\), \(M=AK\), \(\rho=A/B\), \(L=B\rho^{-1/3}\), \(0\le\delta\le .1\). Let \(B\ll R\lesssim L\), \(r\asymp R\), \(k\asymp K\). Write \(N=RK\), \(P=RK\rho^2\), \(H=AK\rho=BK\rho^2\); in particular \(P/H=R/B\) at the scale level. A smooth dyad means a coefficient \(L^{-1}\kappa(r/R)\) where \(\kappa\) is smooth, supported in a fixed positive compact interval, and all fixed-order derivative bounds are uniform.

For each \(a,k\), the reviewed two-dimensional stationary transform in the original \(b,c\)-variables gives, on summing this dyad,
\[
 \frac{i}{L}\frac B P
 \sum_{r,u,v} W(r/R,u/P,v/P)
 e\!\left(2\sqrt{rD}(\sqrt u+\sqrt v)-a(\sqrt u+\sqrt v)^2\right)
\]
up to a total \(O(1)\) error per \(a,k\) when \(R\lesssim L\). Here \(W\) is smooth with uniformly bounded derivatives in the listed normalized variables, compactly supported on positive rectangles. As in that reviewed transform, any factor \(P/P_r\), \(P_r=rD/B^2\asymp P\), is absorbed in \(W\). The exact stationary amplitude contains the original correction \(e(r a/E_*)\), with \(E_*\) evaluated at the original stationary point; this factor is retained. Its normalized derivatives, including in \(r/R\), are bounded since its exponent is \(O(RA/B^2)\lesssim1\). All weight smoothness assertions follow also directly from the displayed explicit stationary point and determinant in the earlier radical-chirp note. Constants may depend on fixed box and smooth-support constants. We use \(e(z)=\exp(2\pi i z)\).

Apply one-dimensional Poisson summation in \(r\). At fixed \(u,v\) and integer dual \(h\), the phase (with the appropriate Fourier sign) is
\[
 2\sqrt{rD}\,S-hr-a S^2,\qquad S=\sqrt u+\sqrt v .
\]
The possible stationary point is \(r_*=D S^2/h^2\), \(h>0\), hence \(h\asymp H\). The second derivative is negative of size \(H/R\), and the stationary action is exactly \(\lambda S^2\), where \(\lambda=D/h-a\). On the support of the resulting leading weight, \(\lambda\asymp B>0\): substituting \(r_*\) in the original stationary formulas gives the original pair \((\lambda S/\sqrt u,\lambda S/\sqrt v)\), both coordinates comparable to \(B\). Thus the leading sum per \(a,k\) is
\[
 \frac{i e(-1/8)}{L}\frac B P\sqrt{\frac R H}
 \sum_{h\asymp H}\sum_{u,v}
 W_h(u/P,v/P)e\big(\lambda(\sqrt u+\sqrt v)^2\big),
\]
with uniformly smooth compactly supported \(W_h\), identically zero unless \(\lambda\asymp B\). The standard uniform stationary expansion in \(r/R\), with parameter \(RH\), has error \(O(R(RH)^{-3/2})\) per central dual and fixed \(u,v\); outside an enlarged stationary support, integration by parts gives rapid decay. Summing \(O(H)\) central modes and \(O(P^2)\) original dual pairs, and multiplying \(B/(LP)\), gives error \(O(BP/(L\sqrt{RH}))\) per \(a,k\), which is smaller than \(B\rho^{1/3}\) on these scales. In particular this second transform has not required equating the exact phase to the leading \(n=rk\) chirp.

Now apply Poisson summation in \(u,v\). Write the two integer dual frequencies as \(b,c\) (they need not be coprime). Put \(u=P x,v=P y\) in the resulting integral, followed by
\[
 x=\tau\cos^2\theta,\qquad y=\tau\sin^2\theta,
 \quad \tau>0,\quad 0<\theta<\pi/2 .
\]
The support lies in a fixed compact rectangle of positive \(\tau\) and angles away from 0 and \(\pi/2\). The phase is exactly
\[
 P\tau\left[(\lambda-b)\cos^2\theta+
      2\lambda\cos\theta\sin\theta+(\lambda-c)\sin^2\theta\right].
\]
This is a Rayleigh quotient of the real symmetric matrix
\[
 Q_{b,c}=\begin{pmatrix}\lambda-b&\lambda\\ \lambda&\lambda-c\end{pmatrix}.
\]
For \(|b|,|c|\ll B\) its eigenvalues are
\[
 \eta_\pm=\lambda-\frac{b+c}{2}
         \ \pm\sqrt{\frac{(b-c)^2}{4}+\lambda^2}.
\]
The eigenvalue gap is comparable to \(B\). Since \(\lambda>0\), the unique stationary angular direction in the positive quadrant is the eigenvector for \(\eta_+\); the other eigendirection has opposite-signed coordinates. At the positive direction the angular second derivative is \(-2(\eta_+-\eta_-)\), multiplied in the phase by \(P\tau\). Thus a uniform one-dimensional angular stationary expansion, with parameter \(PB\), gives a leading term of size \(P^{3/2}/\sqrt B\) times a radial Fourier integral with phase \(P\tau\eta_+\). The leading weight is smooth in \(\tau\) with all derivatives bounded, including the Jacobian \(\tau\sin(2\theta)\), the factor \(\tau^{-1/2}\), and the normalized angular Hessian. The positive direction may be outside the weight support, in which case the leading coefficient vanishes and the nonstationary estimate applies; use a fixed enlargement of the angular support for the uniform expansion. Consequently each leading term is bounded by
\[
 O_J\!\left(P^{3/2} B^{-1/2}(1+P|\eta_+|)^{-J}\right)
\]
for any fixed \(J\), by repeated radial integration by parts. The leading signature is \(e(-1/8)\), cancelling the preceding two signatures \(i e(-1/8)\). This cancellation of signature factors is exact; it does not say the radial Fourier integral has nonnegative sign.

The determinant of \(Q_{b,c}\) is
\[
 \eta_+\eta_-=bc-\lambda(b+c)=\frac{hE-Ds}{h}.
\]
For central modes \(|\eta_-|\ll B\), so \(1+P|\eta_+|\) dominates a fixed constant times \(1+|hE-Ds|/U\), where \(U=HB/P\asymp B^2/R\). If the positive direction is in the weight support and \(\eta_+\) is smaller than a sufficiently small fixed multiple of \(B\), then \(b,c\asymp B\) and both are positive: the eigenvector equation gives \(b=\lambda(1+\tan\theta)-\eta_+\) and \(c=\lambda(1+\cot\theta)-\eta_+\). All other central leading modes have rapid radial decay or zero weight. For dual frequencies outside a sufficiently large central box, one of the original \(x,y\)-derivatives has magnitude \(\gg P\max(|b|,|c|)\), giving summably rapid bounds by repeated integration by parts. This justifies restricting the nonnegligible leading sum to positive \(b,c\asymp B\); it imposes no arithmetic masks.

The angular expansion error for each central \(b,c\) is \(O(P^2(PB)^{-3/2})\). Including \(O(B^2)\) central dual frequencies, the preceding factor \((B/P)\sqrt{R/H}\), and \(O(H)\) possible \(h\), the total error before \(1/L\) is
\[
 O\!\left(B^2 H\, P^2(PB)^{-3/2}(B/P)\sqrt{R/H}\right)=O(B^2),
\]
using \(P/H\asymp R/B\). The final per-\((a,k)\) error \(O(B^2/L)=O(B\rho^{1/3})\) is endpoint-compatible. Higher stationary expansion orders can make the remainder smaller if desired; the displayed first-order bound suffices here.

Putting the leading prefactors together, each weighted radial mode has magnitude
\[
 \ll_J \frac1L\,\frac B P\sqrt{\frac R H}
 \frac{P^{3/2}}{\sqrt B}(1+|hE-Ds|/U)^{-J}
 \asymp \frac{R}{L}(1+|hE-Ds|/U)^{-J}
\]
as an upper bound up to constants. The equality of scales follows from \(P/H\asymp R/B\). This is a homogeneous transform back to a signed near-Korselt carrier, with radial oscillation retained. It does not provide a nonnegative comparison for the entire new leading sum.

## 3. Restricted consequences and remaining problem

Here \(U\asymp B^2/R\), between fixed multiples of \(B\rho^{1/3}\) and \(B\). Since \(B\rho^{1/3}\gg\sqrt B\) in the named adjacent boxes, exact zero carriers \(hE=Ds\) admit \(O(X^\epsilon\sqrt B)\) modes per \(a,k\) by Lemma 1, an endpoint-compatible bound even absolutely after multiplication by \(R/L\).

For large gcd \(w=(E,s)\ge\sqrt B\), Lemma 2 bounds the modes with \(|t|\le 2^j U\) by
\[
 O_\epsilon(X^\epsilon(\sqrt B+2^j U)) .
\]
Sum these upper bounds against the radial decay \(O_J(2^{-jJ})\) for \(J>2\), with the innermost interval included, to obtain \(O_\epsilon(X^\epsilon U)\) per \(a,k\). Heights are polynomial in \(X\) in the central modes; there are only logarithmically many relevant dyadic levels, and faster decay bounds the remaining levels if extended. This cost times \(R/L\) is \(O_\epsilon(X^\epsilon B^2/L)=O_\epsilon(X^\epsilon B\rho^{1/3})\). Summing \(O(AK)=O(M)\) choices of \(a,k\) gives the adjacent endpoint budget \(O_\epsilon(X^\epsilon M B\rho^{1/3})\). Their intersection may be bounded by either absolute estimate. The smooth transform errors are endpoint-compatible for the whole dyad and are not duplicated for individual sectors.

These statements concern *sectors in the new triple-transformed representation*. They are not a decomposition of the previous radical-squareclass signed representation, and one must not combine their sectors by identifying the old and new dual indices. In particular, \(hE=Ds\) is an auxiliary homogeneous equation, not the original exact equation \(hE=Ds+a\). The nonzero carriers with \(w<\sqrt B\) give a broad signed near-Korselt mean with the radial phase/weight still present. This remains unbounded at the necessary scale. We do not claim a generic signed estimate, any full C3 endpoint, a new global exponent, or an estimate for all nonsmooth frequency masks.


## 4. Combined nonzero-carrier gcd deletion

For a nonzero carrier, \(T=t/w\ne0\), define
\[
 G_*=(hQ,D s_1)=(T,D s_1)\ge1 .
\]
Fix dyads \(w\asymp W\), \(G_*\asymp G_0\), and an upper bound \(|t|\le U_0\). Enumerate \(s_1\ll B/W\) first. Since \(G_*\mid D s_1\), there are only divisor-many possible \(G_*\) for this \(s_1\); furthermore the nonzero integer \(T\) is a multiple of \(G_*\) of absolute value \(\ll U_0/W\). There are \(O(U_0/(W G_0))\) such nonzero multiples, with no additive \(1\) because the zero carrier is excluded. Use exactly the two divisor factorizations and label recovery of Lemma 2. The result is
\[
 \#\{(b,c,h):0<|t|\le U_0,\ w\asymp W,\ G_*\asymp G_0\}
 \ll_\epsilon X^\epsilon\frac{B U_0}{W^2 G_0}.
\]
All variables have polynomial height; the nonzero-multiple bound remains valid when the allowed range is shorter than its modulus. Summing over dyads proves an \(O_\epsilon(X^\epsilon U_0)\) count for the whole sector \(0<|t|\le U_0,\ w^2 G_*\gtrsim B\). In the smooth triple transform take \(U_0=2^j U\), include the innermost window, and sum using radial decay exactly as in §3. This sector is therefore endpoint-compatible, and strictly extends the sufficient large-\(w\) condition by combining it with a common divisor. In particular \(G_*\) contains both \((Q,D)\) and \((h,s_1)\), which are coprime to one another since \((Q,s_1)=1\); the criterion handles their overlaps with other gcd factors without a separate coprimality argument. For the original positive pairwise-coprime label equation \(t=a\), one has \(w=1\) and \(G_*=(a,D s)=(a,s)\), not necessarily large. No generic original sector or complete signed mean is inferred.

## Independent audit

The independent reviewer passed the arithmetic zero-carrier and common-divisor completion, smooth r Poisson and angular stationary expansions, scale of the radial carrier window, stationary error estimates, and combined gcd sector. The coordinator independently checked the factorization and scale transfer. The auxiliary homogeneous carrier does not replace the original inhomogeneous equation; the new representation is limited to smooth dyads and does not prove the endpoint.

## 5. Exact closure of the smooth three-stage stationary transform (diagnostic)

There is a useful identity for the leading radial integral itself. It shows why the preceding change of representation alone cannot solve the generic signed carrier problem. This is an explicit calculation for the same smooth dyad, not an obstruction to arbitrary other analytical methods.

Return to unscaled positive dual variables \(u=z\cos^2\theta,\ v=z\sin^2\theta\), \(z>0\). Abbreviate \(c_\theta=\cos\theta,\ s_\theta=\sin\theta,\ f=(c_\theta+s_\theta)^2\). At the positive angular eigendirection set \(\eta=\eta_+\), \(\Gamma=\eta_+-\eta_-\). The eigenvector equation and \(\lambda>0\) give
\[
 c_\theta s_\theta=\lambda/\Gamma,\qquad
 b_*=b+\eta=\lambda(1+\tan\theta),\qquad
 c_*=c+\eta=\lambda(1+\cot\theta).
\]
Here \(b_*,c_*\) are precisely the stationary coordinates of the original first transform after the \(r\)-stationary substitution \(r_*=Dz f/h^2\). Write \(s_*=b_*+c_*=s+2\eta\), \(E_*=b_* c_*+a s_*\). Then \(b_*c_*=\lambda s_*\), \(E_*=(D/h)s_*\), \(\Gamma=s_*-2\lambda>0\), and \(f=s_*/\Gamma\).

The exact leading first-transform amplitude, after removing its signature and smooth weight, is
\[
 \frac{(r_*D)^{1/4}(\sqrt{r_*D}-a(\sqrt u+\sqrt v))^{1/2}}{2(uv)^{3/4}}
 = \frac{\sqrt{D\lambda/h}\,\sqrt z(c_\theta+s_\theta)}
 {2 z^{3/2}(c_\theta s_\theta)^{3/2}}.
\]
The \(r\)-stationary amplitude is \(\sqrt{2r_*/h}\), the polar Jacobian is \(2z c_\theta s_\theta\), and the angular stationary amplitude is \((2z\Gamma)^{-1/2}\). Their product simplifies **exactly** to
\[
 \frac{D f}{h^2}\sqrt{\frac{\lambda}{c_\theta s_\theta\Gamma}}
 =\frac{D f}{h^2}=\frac{dr_*}{dz}.
\]
The signatures multiply to one. Thus changing the remaining radial integration variable from \(z\) to \(r_*\) recovers the original \(r\)-measure, without an additional gain in the size of individual modes.

The determinant relation \(\eta(\eta-\Gamma)=t/h\) yields an exact phase identity
\[
 z\eta=\frac{r_*}{E_*}(h\eta^2-t).
\]
Including the correction \(e(r_* a/E_*)\) retained from the first transform, the combined leading mode therefore has the form
\[
 \frac1L\int_{\mathbb R_+}
 \kappa(r/R)\,\omega((b+\eta)/B,(c+\eta)/B)
 e\!\left(r\,\frac{a-t+h\eta^2}{E_*}\right)\,dr ,
\]
where \(\omega\) is the original smooth weight, and smooth cutoffs for the uniform stationary expansions may be chosen identically one on its contributing support. This expression is for positive central modes with an admissible angular stationary direction; outside these ranges the previous rapid-decay estimates apply.

For comparison, applying Poisson summation *only* in the original \(r\)-variable at the original labels \(b,c\) produces the exact leading carrier integral
\[
 \frac1L\int_{\mathbb R_+}
 \kappa(r/R)\,\omega(b/B,c/B)
 e\!\left(r\,\frac{a-t}{E}\right)\,dr ,
\]
since \((Ds+a)/E-h=(a-t)/E\). The two integrals in these representations differ by an endpoint-negligible aggregate. Indeed fix a small \(\zeta>0\) and restrict \(|t|\le X^\zeta U\); both integrals outside this window decay as prescribed powers of \(X^{-\zeta}\), by radial integration by parts (here \(a\lesssim U\), since \(A=B\rho\) and \(U\gtrsim B\rho^{1/3}\)). For reverse support, any direct positive mode with \(b,c\asymp B\) and \(|t|\le X^\zeta U\) has \(\lambda=bc/s+O(|t|/(hB))\le s/4+o(B)\). Thus the trace of the angular matrix is \(2\lambda-s\ll-B\), so \(\eta_-\asymp-B\) and the small determinant forces \(|\eta_+|\ll X^\zeta/P\). The positive shifted coordinates lie in the enlarged support; evaluating the weights there is therefore legitimate even at the original support boundary. In the window \(|\eta|\ll X^\zeta/P\), \(E_*-E=O(B|\eta|)\), and the normalized weight difference is \(O(X^\zeta/(BP))\). The phase difference on \(r\asymp R\) is at most
\[
 O\!\left(X^{2\zeta}\left(\frac{R}{B^2P}+\frac1{RH}\right)\right);
\]
this uses \(P/H\asymp R/B\), \(|a-t|\ll X^\zeta B\), and \(E,E_*\asymp B^2\). For small fixed \(\zeta\), \(X^\zeta U\ll B^2\). For each positive central \(b,c\) there are consequently only \(O(1)\) admissible \(h\) in the window, as \(t=hE-Ds\) has step \(E\asymp B^2\). There are \(O(B^2)\) such triples per fixed \(a,k\), not \(O(B^2H)\). Multiplying the differences by \(R/L\) and this sharper near-mode count gives a quantity \(O_\epsilon(X^\epsilon B^2/L)\) or smaller, after reducing \(\zeta\) relative to \(\epsilon\). The previously established stationary errors are also \(O_\epsilon(X^\epsilon B^2/L)\).

This proves a smooth-dyad closure at the endpoint error scale: the triple-transformed generic signed carrier mean is, to that precision, the original \(r\)-Poisson signed carrier mean. The identity explains why the new representation is useful for the restricted divisor sectors above but does not, by itself, bound the small-\(w\), small-\(G_*\), nonzero carriers. No conclusion is drawn for arbitrary nonsmooth masks or for other determinant/spectral strategies.

The exact closure calculation and error scale have been independently checked and verified by the coordinating reviewer. This is a structural diagnostic only.

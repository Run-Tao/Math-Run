# C3-423 — Centered native radical variance: exact reciprocal-carrier transfer and a sufficient diagonal lemma
January 2, 2027. Structural conditional reduction for the remaining large-gap native determinant band. This is not a proof of the gamma-centered variance, not a new global Carmichael bound. Its point is that the deterministic continuous mean really disappears in the *signed high-frequency energy*, but the residual pair correlation does not disappear automatically. The new transfer makes a self-referential radical estimate with a sharp sufficient weighted reciprocal-carrier diagonal theorem.

## 1. Actual measures, bandpass centering and scales
Work first at exact balance in the audited C3-412 native chart: A=B∼T³, K∼T, H=N∼B K∼T⁴, C₀ bounded, F=N/K∼A; constants of dyadic comparability are fixed. Let d∼G=σA, with the still-unresolved larger gaps K²≲G≲A, and put
 L=Nσ, X₁=A/σ, Y₁=Nσ².
Thus X₁Y₁=NG is power-large. The preceding small/medium-gap endpoint results already cover G≲K² at balance. We keep both actual product-factor labels; write n=k₁ j₁, n+h=k₂ j₂, k_i∼K, j_i∼F, n∼N, h∼L>0. Their order is fixed by the native positive-center stationary condition, or split by label reversal. Define
        y(n,h)=(sqrt(n+h)−sqrt n)²~Y₁.
A product-side weight c is a smooth compact function of the fixed normalized coordinates (n/N,h/L,k₁/K,k₂/K), with arbitrary fixed derivative seminorms and the positive factor/shape margins. For the actual original stationary coefficient families such smoothness follows from the exact formulas in C3-412: the ratio S/R=sqrt(1+h/n) has first and all fixed derivatives O(σ) in these normalized base-gap coordinates, canceling the 1/σ physical shape scaling. In the compressed shape variable z and radial v the bounds of C3-412 then remain valid after any fixed product-side derivatives. The finite digit E remains the exact phase correction in the same smooth weight; at balance its fixed mixed derivatives are bounded by the difference-of-radicals computation of C3-412 §3. Each fixed normalized label weight is genuine and factor labels have not been replaced by a random model.

For a fixed smooth nonnegative bandpass Ψ of compact support in a positive interval bounded away from zero, define the actual radical energy
  E_y(c;Ψ) = (1/X₁) ∫ Ψ(ξ/X₁) |Σ_{k₁,k₂,j₁,j₂} c(...) e(ξ y)|² dξ .
Its centered interpretation is rigorous: replacing either one of j₁,j₂ by a continuous integral (with the other actual variables fixed) is negligible in this band. For example ∂_{j₁}y has fixed magnitude ≍Kσ on positive gap support, and ξ~X₁. When normalized by the true gap-dependent j interval of length O(Fσ), the phase derivative parameter is ≍ξ Kσ Fσ=N G≫1. All support derivatives on this normalized interval are bounded, so repeated integration by parts gives arbitrarily small total error. The other continuous long coordinate is identical. Thus one may subtract the continuous pushforward reference, keeping short factors discrete, without changing E_y up to negligible error. This is not an assumption of equidistribution.

The Fourier kernel of Ψ is K₁(u)=∫ Ψ(v)e(vu)dv, a Schwartz kernel whose real Fourier transform is compactly supported away from zero. In particular ∫K₁=Ψ(0)=0 exactly. Expanding E_y yields the signed pair correlation Σ_{λ,λ′} c_λ conjugate(c_λ′) K₁(X₁(y_λ−y_λ′)). The deterministic smooth continuum density contribution is absent (by bandpass and the genuine continuous deletion above). The positive density N³σ/A in the uncentered four-root spacing is nevertheless NOT an estimate of this signed correlation after deleting its continuous mean. Controlling the residual arithmetic correlation remains a genuine problem.

## 2. First-pair fixed, true second product labels and exact CRT progression
Fix first actual product pair (n,h,k₁,k₂), let y=y(n,h)>0. In the second pair write m=c j₄, m+k=b j₃ with b,c~K, k~L>0 and m~N; the conjugated input weight is smooth in (m/N,k/L,b/K,c/K). Let g=(b,c), q=[b,c]=bc/g. Compatibility forces k=g r with r integer; then m runs in a single residue class L₀ r mod q, where choose L₀ divisible by c and L₀+g divisible by b. Conversely these are exactly the actual two factor masks. No coprimality simplification or arbitrary discarded divisibility condition is used. Different choices of CRT representative give the same progression.

For the second radical gap the exact equality-center is
        m_*(k)=(k-y)²/(4 y)=k²/(4y)−k/2+y/4.
The actual positive base m~N forces k>y with a fixed relative margin; the equality point is on a positive compact enlargement of the original m support, or else the kernel decays rapidly. Insert fixed smooth enlarged shape cutoffs for k−y and m_* where appropriate; they equal one on all principal support. Outside the enlargement, the root-gap monotonicity in positive m gives X₁|y-y(m,k)|≫NG by a fixed factor, yielding negligible tails. On the occupied shape,
       −∂_m y(m,k)|_{m=m_*}=y/sqrt(m_*(m_*+k)) ≍ σ² .
Thus the radial kernel restricts |m−m_*| to O(X^ζ/G), any fixed small ζ>0, with arbitrarily small farther tails. The scale parameter Λ=X₁ y/sqrt(m_*(m_*+k)) is positive ≍G.

Replace the exact kernel argument by Λ(m−m_*) and freeze the smooth second weight at m=m_*. This is a controlled approximation here: ∂_m² y(m,k)=O(σ²/N), so after scaling the kernel phase argument error is O(X^{Oζ}/(NG)); the smooth weight error satisfies the same bound, and all tails are rapidly decaying. The finite-digit effects in the original weight have already been retained exactly before this Taylor in the m variable; their derivative seminorms have just been accounted for. There are divisor-many actual first product factorizations, O(X^ε N L) first pairs, O(K²) second short labels, O(L) possible k, and O(1+X^ζ/G) principal integer m per choice. Even bounding all these absolutely gives total Taylor/freezing error
   O(X^{Oζ} N L · K² L · (NG)^(-1))
   = O(X^{Oζ} N² (K²/A) σ)
   = O(X^{Oζ} N² T^(-1) σ).
This is strictly power-smaller than N² for sufficiently small ζ on every named gap; far Schwartz tails can be made arbitrary power-small. The bound does not assume a centered moment or any near-spacing gain. If desired, instead keep additional Taylor terms; they have smaller factors. Smooth extension by zero preserves support-edge estimates.

Poisson in the progression m≡L₀ r mod q is now exact for the frozen linearized kernel. For f(m)=K₁(Λ(m−m_*)), the standard transform gives Λ^(-1)q^(-1) Σ_u Ψ(u/(qΛ)) e((u/q)(L₀r−m_*)). The energy is real, so take the conjugate of its entire expanded sum (conjugating first and second weights consistently and conjugating all errors), in which case the phase for retained positive u is
        Λ^(-1) q^(-1) Σ_u Ψ(u/(qΛ)) e((u/q)(m_*−L₀ r)).
Use that convention throughout the following formulas, renaming the conjugated input weights. Then p=u/q≍G and every occupied u is retained. The zero mode is exactly absent because Ψ(0)=0. This is an actual signed bandpass fact before any near-product or sign model.

## 3. Exact quadratic gap Poisson and all-gcd integer carrier parametrization
For each u,b,c, substitute k=g r into m_*. The phase is exactly
   p[g² r²/(4y)−(g/2+L₀)r+y/4].
Use Poisson in the true integer r, subtracting the integer dual v r. Set B₀=v+p(g/2+L₀). The stationary r_* and action are
      r_*=2 y B₀/(p g²),   γ y,    γ=p/4−B₀²/(p g²).
The restricted gap r∼L/g forces B₀∼A g, although the integer v itself may have a large CRT-dependent center. In the normalized coordinate r/(L/g) the exact quadratic parameter is ≍p L²/y≍NG, polynomially large. The coefficient is uniformly smooth in r/(L/g) with the previous positive compact margins. Exact quadratic Fourier inversion and sufficiently many Taylor multiplier terms give every retained coefficient with scalar ≍sqrt y/(g sqrt p), fixed orientation signature, and the same exact action γ y; each additional coefficient has bounded inverse powers of NG and smooth normalized derivatives. The noncentral v modes, after translating by their real CRT-dependent center, are summably negligible by direct normalized nonstationary integration. Thus the combined common carrier scalar from the two steps is
     (G q)^{-1} * σ sqrt(N/G)/g
          ≍ σ sqrt N/(G^{3/2} K²).                         (1)
Here qg=bc~K²; no arbitrary gcd loss is inserted. All stationary remainders can be made arbitrary power-small under the polynomial mode/label counts. This exact quadratic treatment is essential; a fictitious full saddle at integer m would not justify (1).

The key exact arithmetic is the physical CRT cancellation in the carrier:
 define positive integers x,z by
      c x=q v+u L₀,
      b z=q v+u(L₀+g).
Both right sides have the stated divisibility, since q is divisible by b,c and L₀ divisible by c while L₀+g divisible by b. Their difference is
      b z−c x=u g.
Thus
 B₀−p g/2=g x/b,  B₀+p g/2=g z/c,
 p=z/c−x/b>0,
 and
      γ=−x z/(b z−c x)
        =−(x/b)(z/c)/(z/c−x/b).                          (2)
In particular
      −1/γ=b/x−c/z .
On the actual shape x,z~A K, p=z/c−x/b~G; the positive-root margin k_*>y forces x/b>0,z/c>0 and fixed comparability, so γ is negative comparable to X₁. The exact map (u,v)↔(x,z) is bijective for fixed b,c. Indeed given positive integers x,z in the displayed region, u=(b z−c x)/g is integral; q v=c x−u L₀ is divisible by c and, since L₀≡−g mod b, also by b. It is divisible by their lcm q. This recovers the original u,v and both exact relations. The true Fourier and stationary support restrictions are now smooth restrictions in these physical rational coordinates; all gcd classes can therefore be united without extra arithmetic masks. A different choice of L₀ changes the integer v parametrization only, not the physical expression (2).

For weight separation, use first-side fixed normalized coordinates (n/N,h/L,k₁/K,k₂/K). On the reciprocal side use (x/(A b),p/G,b/K,c/K), with p=z/c−x/b and z/c determined accordingly. This only reparametrizes the actual integer labels for evaluating smooth weights; no density change is assumed. These coordinates lie in fixed compact positive ranges and avoid spurious 1/σ derivatives from varying two nearly equal long coordinates independently. The normalized quantities y/Y₁, k_*/L=y(x/b+z/c)/(p L), m_*(k_*)/N, p/G, Λ/G, all normalized Gaussian curvature/Jacobian factors and actual original input weights are smooth rational/square-root expressions on these positive compact patches, with fixed mixed derivative norms bounded. The fixed-sign Fourier support in p/Λ and the original smooth cutoffs are included. Higher Gaussian coefficients and finite inverse powers have the same property. Thus one may Fourier-expand ONLY the first-side normalized coordinates to separate the genuine product coefficient and the reciprocal-side coefficient, with rapid coefficient decay and polynomial dependence on finitely many input derivative seminorms. There is no assumed smoothness of an aggregated divisor coefficient; the integer factor labels are still independent explicit indices.
There is in fact exact preservation of the high band before any separation. At the r saddle k_*=g r_*=2 y B₀/(p g), so γ=−p(k_*²−y²)/(4y²). The positive exact center m_* satisfies sqrt(m_*(m_*+k_*))=(k_*²−y²)/(4 y). Hence Λ=4 X₁ y²/(k_*²−y²) and p/Λ=−γ/X₁ exactly. Consequently the original Ψ(p/Λ) becomes Ψ(−γ/X₁), entirely on the reciprocal side, not a new product-label mask; higher stationary coefficients use Ψ and its derivatives with the same closed support. The dual sieve can use Fourier plateaus on exactly those fixed band supports, with only harmless fixed enlargements for the smooth energy comparison. Also the exact combined leading amplitude sqrt y/(bc Λ sqrt p)=|γ|sqrt y/(bc X₁ p^(3/2)) is separated up to fixed normalized smooth coefficients. This identity retains the true signed frequency band and shows the transform did not accidentally replace the centered frequency cutoff by a low-frequency one.

## 4. Exact sufficient centered-diagonal lemma and bootstrap
Define the actual reciprocal-carrier measure, with arbitrary smooth compact amplitude b₀ in the positive coordinates just specified (and reasonable fixed enlarged shape patches),
      S_γ(η)=Σ_{b,c~K, x,z~AK, z/c−x/b~G}
                    b₀(x/(Ab),p/G,b/K,c/K) e(η γ),
      γ=−xz/(b z−c x)~−X₁.
This sum has O(A² K⁴ σ) actual pairs if the p~G restriction is counted, and at most O(A² K⁴) uniformly (indeed #x,z per b,c≪AK·GK+AK for integer intervals; in the live gaps GK≫1). The latter upper bound suffices. For high positive η comparable to Y₁, every term in which either long coordinate x,z is integrated is negligible. For example ∂_x γ=−b z²/(b z−c x)² has magnitude ≍1/(K σ²). The actual compact p support gives x width O(AKσ) at fixed z; after normalizing on that scale, η |∂_x γ| AKσ ≍NG≫1. All smooth support derivatives in this coordinate are bounded. Integrating by parts in that long coordinate proves the claim, including fixed derivative families. Hence subtracting a continuous x,z pushforward reference at each fixed b,c does not change its high-band energy. Both sides of this exact transfer really are centered in this high-frequency sense, with no model of independent signs.

The sufficient new hypothesis is the weighted centered reciprocal-carrier diagonal estimate, for every such fixed smooth amplitude and bandpass Ω (with uniform polynomial dependence on one fixed finite derivative norm as specified below), uniformly on the named balance gap dyads:
 \[
  \boxed{\displaystyle
  \frac1{Y₁}\int \Omega(\eta/Y₁)|S_\gamma(\eta)|²\,d\eta
     \ll_\epsilon X^\epsilon A²K⁴.}
                                                            \tag{CD}
 \]
The true centered reference may equivalently be subtracted inside S_γ as just shown. Do not weaken this to an arbitrary coefficient model: the proof requires precisely the smooth actual factor labels and reciprocal difference masks of (2). Conversely the stated class of smooth masks is sufficient. This remains OPEN in the generic four-distinct-shift sector. It is a close relative of the existing centered rational-comb problem (compare C3-350/359/386); we have not proved a new fourth-moment theorem.

To see that (CD) suffices, the exact transformation represents E_y(c;Ψ), with negligible errors, as (1) times a finite smooth-coefficient family of signed bilinear sums e(γ y) plus the bounded Taylor error. In each separated term, apply the ordinary double-sieve smoothing with Fourier multipliers equal to one on the opposing carrier support and supported in fixed sign bands *away from zero*. Such smooth multipliers exist because y~Y₁>0, γ~−X₁<0 with fixed margins. The same bilinear smoothing identity as C3-412 is valid; its convolution norm is now precisely bounded by the **signed high-band** energies E_y and E_γ, rather than the positive pair count. The tails are negligible since X₁Y₁=NG grows by a power, all actual label ranges polynomial, and the fixed norm kernels Schwartz. This is the exact place the continuous references vanish without pretending that the absolute density shell disappears. For a separated term the bound is
     sqrt(X₁Y₁ E_y(first weight) E_γ(second weight)).
Insert (CD) and scalar (1); the prefactor simplifying in every σ is
     [σ sqrt N/(G^{3/2} K²)] · sqrt(A Nσ · A²K⁴) = N.
So one obtains the self-referential form E_y ≪ X^ε N sqrt(E_y) (within smooth weight families), giving the desired diagonal scale. We spell out a finite-derivative bookkeeping argument rather than silently use the same unknown seminorm on both sides.

For an integer r≥0 let M(r) be the supremum of E_y across the fixed normalized product-base/gap weight class of C^r norm at most one, with the finitely enlarged fixed high frequency bands needed for the smoothing. If later iterations need constant additional enlargement, use that finite family from the outset for the chosen number of steps; all comparisons are independent of scale. A crude global positive root-spacing upper bound is M(0)≪X^ε(N²+N³/A), even with the actual factors after divisor multiplicity; this is established. Fix the finite derivative order r_γ in hypothesis (CD). Given first-side norm order r, choose a sufficiently larger finite input order R. In the transformed separated Fourier family from §3, the product-sided coefficient is the original c times a normalized Fourier modulation indexed by ℓ; its C^r norm is O((1+|ℓ|)^r). By the verified mixed smoothness and repeated differentiation in the first normalized coordinates, the reciprocal-side separated coefficient has C^{r_γ} norm bounded by O((1+|ℓ|)^(-M)) for any chosen fixed M if R is taken sufficiently large. The input C^R norm one suffices uniformly; no derivative-loss circularity is assumed. Choose M greater than r plus the fixed Fourier dimension and sum. Absolute Taylor and stationary errors are at most O(N²) here. This proves
       M(R)≪_{r,R,ε} X^ε N sqrt(M(r)) + O(N²).             (3)
If desired, include finitely many enlarged band cutoffs in each M(r) and apply the bound in descending order of band enlargements; for J iterations only finitely many fixed enlargements are required. One may use smooth positive cutoffs covering slightly larger compact positive bands, with constants depending on J. Start from the crude positive M(0), choose a finite chain of increasing norm orders r_j, and iterate (3). Relative to N², the initial N/A grows by a fixed power; each iteration halves this power loss, and the ε losses can be apportioned across the finitely many stages. For any desired ε>0 a fixed finite number of iterations proves E_y(c;Ψ)≪_ε X^ε N² for input weights with sufficiently many fixed normalized derivatives. The actual C3-412 weights and their Fourier derivative families have those derivatives. In particular (CD) would close the missing centered radical energy and the balanced native-band endpoint for the present larger gaps, without pretending to prove the full global covariance. No infinite smoothness uniformity assumption or exchange of sup and derivative orders occurs.

## 5. Why continuum subtraction is not an unconditional solution
At balance with σ bounded below, the actual positive product-pair list has ≍N² indexed choices on suitable fixed compact subpatches, and y range O(N). Binning y into intervals of width 1/X₁~1/A gives a positive near-pair lower bound ≳N³/A by elementary Cauchy. This is the known C3-394-type positive density, not a signed centered-energy lower bound. The reciprocal transfer is not easier by absolute spacing: on suitable compact positive ratio subpatches at σ~1, the list (b,c,x,z) has ≍A² K⁴ actual integer labels, γ range O(A), and bins of width 1/Y₁~1/N. It therefore has a genuine positive near-pair lower bound
      ≳ A³ K⁸/N,
which exceeds A² K⁴ by A K⁴/N (at balance ≍K³). The exact bijection in §3 ensures this is not an artificial freely chosen rational list. Both lower bounds concern positive counts only; the smooth bandpass signs may cancel their deterministic density components, but there is no proof here that the remaining arithmetic fluctuations satisfy the diagonal hypothesis (CD). In particular, neither a uniform bound on divisor multiplicity nor a single full-period/subfield square-root trace estimate automatically bounds the incomplete weighted signed correlation. The true problem has been converted to a centered reciprocal-carrier diagonal lemma with exact masks, and a closed conditional self-improvement mechanism on the radical side. No full centered native-band bound or global exponent result follows absent (CD).
Independent review of §§1–5: PASS for the conditional structural reduction. Reviewer independently checked continuous deletion, band-pass kernel, exact positive equality center and Taylor error, CRT progression and sign, quadratic gap Poisson, all-gcd integer carrier bijection, exact p/Λ=−γ/X₁, smooth normalized weights, centered Fourier plateau double sieve, finite derivative recursion and both positive-density diagnostics. Hypothesis (CD) is to be understood strictly as uniform with polynomial dependence on ONE fixed finite derivative norm order shared across the stated weight class (mere assertions for each individually chosen amplitude without uniform finite-seminorm control are insufficient for the recursion). This remains conditional, not a proved diagonal γ bound for generic large gaps.


Root review: PASS for the stated **conditional** centered transfer, exact CRT bijection, preserved band and finite derivative-norm recursion. CD is precisely the additional unproved estimate; deterministic continuum subtraction alone is insufficient. No unconditional centered reciprocal diagonal or global bound is claimed.


## 6. Reverse signed chart and an unconditional centered reciprocal-carrier saving
This additional reverse transform clarifies the strength/limitation of the conditional hypothesis (CD). It actually proves a nontrivial centered reciprocal-carrier variance using the known uncentered radical pair spacing, but falls short of its generic diagonal. In particular, simply cycling the two exact Poisson transforms is no substitute for a new signed estimate.

We can use the same balance scales A∼B∼T³, K∼T, F∼A, N∼A K and the same positive native gap parameter 1≤G≤c' A (with fixed comparability margins, allowing also bounded-fraction top gaps), σ=G/A, X₁=A/σ, Y₁=Nσ². Both the forward and reverse expansion estimates remain valid even for the smaller positive G: in §§2–3 a principal m window now may have O(X^ζ) rather than O(1) integer points if G=O(1), which is already absorbed in the displayed X^{Oζ} power-small Taylor error; L=N G/A≫1 and NG power-large uniformly. Thus the conditional transfer was only needed in larger gaps, but its estimates and this reverse calculation apply all the way down to G=1.

### 6.1 Linearized equality center and true bandpass Poisson in z
For a genuine smooth reciprocal-side amplitude β on the actual normalized coordinates of §4, denote by E_γ(β;Ω) its normalized high-band mean-square with smooth nonnegative Ω supported on a fixed compact positive η/Y₁ interval. Subtracting the continuous x/z pushforward at fixed short b,c is negligible by the high-frequency derivative check of §4. Expand this signed energy; let γ₀=−C<0 (C~X₁) be the first fixed actual carrier. For the second carrier γ(x,z)=−xz/(b z-c x) with b,c~K, actual x,z~AK and p=z/c−x/b~G>0, the exact positive equality-center is
          z_*(x)=c C x/(b C−x).
The physical comparability of x/b,z/c and p/G implies x/(b C)≍σ and is separated below 1 by a fixed positive margin. Work on fixed smooth enlarged positive margins where this holds and z_*~AK, or the high-band kernel rapidly decays. In these regions the implicit positive center is unique and the derivative ∂z γ=c x²/(b z−c x)² has fixed positive magnitude ≍1/(Kσ²). Hence the second carrier must be within |z−z_*|≪X^ζ/F for the kernel to be principal, since Y₁∂z γ≍N/K=F.

Set Λ_z=Y₁∂z γ(x,z_*)~F, and let K₂(u)=∫ Ω(v)e(vu)dv be the signed bandpass kernel. Replace the principal kernel by K₂(−Λ_z(z−z_*)), freezing the actual smooth second weight at z_*. This approximation costs X^{Oζ}/(NG) per candidate: the genuine second derivative of γ on the enlarged principal shape is O(1/(A K² σ³)), and Y₁ times this derivative times (X^ζ/F)² is O(X^{Oζ}/(NG)); a smooth amplitude derivative in z costs at most 1/(K G), so its freezing error has the same size. The first actual carrier list has O(A G K⁴) labels (fix b,c,x and the z/c−x/b interval), the second short labels K², the second x interval AK and O(1) principal z. The crude absolute accumulated error is thus
       O(X^{Oζ} A² G K⁷/(NG))
       =O(X^{Oζ} A K⁶)
       =O(X^{Oζ}(A²K⁴)(K²/A)),
strictly power-smaller than the reciprocal diagonal scale A²K⁴ at balance. All further tails can be made arbitrary power-small by Schwartz decay.

Now ordinary Poisson in the full integer z is exact after freezing. By the Fourier convention above, K₂(−Λ_z(z−z_*)) has frequency support of negative dual sign; writing that dual as −m with m>0 gives
         Λ_z^(-1) Σ_m Ω(m/Λ_z) e(m z_*(x)),
with m~F, times the frozen normalized weight. The zero mode is exactly absent. No integer modulus restriction on z is present because these are the physical long labels of the transformed reciprocal chart.

### 6.2 Exact inverse stationary action in x and reciprocal band preservation
Poisson in x, subtracting integer n x. Put u=b C−x>0. The phase is exactly
      m z_*(x)−n x
      =−C(m c+n b)+n u + m c b C²/u .
Its stationary point is u_*=C sqrt(m c b/n) and
       x_*=b C−u_*,
       z_*=c C(sqrt(n b/(m c))−1).
On any occupied physical shape n>0, n~F, n b>m c, both products positive comparable N and their gap comparable to Nσ. Indeed x_*/(b C)=1−sqrt(m c/(n b)) ≍σ with positive compact margin, by the physical x support; the z expression gives the same positive ratio condition. Central n modes not obeying this enlarged shape have zero coefficients, and noncentral tails are summably negligible by nonstationary integration. The exact stationary action is
       −C(m c+n b)+2 C sqrt(m n b c)
       =γ₀ y_*,   y_*=(sqrt(n b)−sqrt(m c))².
No finite product-label replacement is made.

The exact phase difference from stationarity is n(u−u_*)²/u. Substituting (u−u_*)/sqrt(u u_*) and scaling this by σ gives an exactly quadratic phase of parameter n u_* σ² ≍N G, with bounded normalized weight derivatives (x intervals O(AK), u comparable AK/σ). All finite stationary coefficients have common scalar AK/sqrt(NG)~sqrt(K/σ), same fixed signature and same action. Their extra bounded inverse powers and all mixed normalized weight derivatives are harmless; taking enough terms makes the aggregate errors power-small. Smooth extension by zero handles absent saddle points as in the forward transformation. Hence combining with the z-Poisson scalar gives
             S_rev ≍ sqrt(K/σ)/F ≍ sqrt K/(A sqrt σ).      (4)

There is exact reverse preservation of the original band too. At z=z_*, one has b z_*−c x=c x²/(b C−x), hence ∂z γ=u²/(c x²). Evaluate at x=x_*:
    m/Λ_z = m c x_*²/(Y₁ u_*²)
          = (sqrt(n b)−sqrt(m c))²/Y₁ = y_*/Y₁ .
Thus Ω becomes Ω(y_*/Y₁) exactly, with all higher differentiated stationary coefficient supports in its fixed closed band. The transformed second-side labels are exactly the ordinary product pairs (n b,m c), with their true short b,c arbitrary original integers; there is no missing arithmetic residue, and their necessary positive gap is retained.

For smooth weight separation retain first-side coordinates (x/(A b),p/G,b/K,c/K) of the fixed carrier and second-side coordinates (m c/N,(n b−m c)/L,b/K,c/K). Use separately named first and second short factors in these groups. C/X₁ and y_*/Y₁ have bounded positive derivatives. The ratios x_*/(A b)=C/A·(1−sqrt(m c/(n b))) and z_*/(A c)=C/A·(sqrt(n b/(m c))−1) are smooth with all normalized derivatives bounded since the bracket factors have the scale σ. The physical p_*/G=(C/G)(sqrt(n b/(m c))+sqrt(m c/(n b))−2) has bracket and derivatives O(σ²), canceling C/G~σ^{-2}. Likewise Λ_z/F, the x Gaussian curvature and normalized Jacobian factors have bounded derivatives on the compact shapes after extracting their explicit powers. Original smooth weights, fixed enlarged support, bandpass factors, and higher stationary coefficients preserve these properties. Thus separating only the first-side normalized coordinates by ordinary Fourier expansion, with arbitrarily rapid fixed-order decay and mixed derivative control on the second product-side coefficients, is legitimate just as in §3. Actual b,c factors and all true integer product labels remain explicit.

### 6.3 Unconditional consequence and exact normalized reciprocity
Apply the same signed high-band double-smoothing sieve to the transformed expression of E_γ(β;Ω). Its fundamental scalar times sqrt(X₁Y₁) is
          S_rev sqrt(X₁Y₁) ≍ sqrt K/(A sqrtσ) · sqrt(A N σ) ≍ K.
Thus after normalized smooth separation the useful reverse inequality is
       E_γ(β;Ω) ≲ K sqrt(E_γ(first weight) E_y(second weight))
with the actual finite Fourier coefficient family handled by the finite-derivative recursion below, and an additive O(A²K⁴) error. Both smoothed energies may be genuinely centered, by the mixed continuous deletion and the signed bandplateaus; alternatively the radical side may be upper bounded by its absolute root-spacing pair energy. The exact forward identity in §4 has factor 1/K times this same double-sieve square-root product before inserting any radical or reciprocal diagonal hypothesis (because S_forward sqrt(X₁Y₁)=1/K), so the two normalized variances are paired at their natural diagonal scales.

Unconditionally, the earlier global Robert–Sargos root spacing bounds E_y for every smooth genuine product weight on this band by
         R_y≪X^ε (N²+N³/A) ≪ X^ε N² K.
In restricted gaps one can use the better C3-394 retained-gap bound instead. Let r→R be finite derivative orders for a supremum M_γ(r) of reciprocal centered energies in our fixed smooth class and compact band ranges. Smooth separation as just verified, Cauchy and summable Fourier-modulation derivative losses prove
       M_γ(R) ≪ X^ε K sqrt(M_γ(r) R_y) + O(A²K⁴),
choosing R large enough relative to r and the fixed product-side derivative norms. The additive error here includes the rigorously power-small Taylor remainder, stationary errors and smoothing tails. This is the same finite derivative bookkeeping of §4, with roles reversed. Starting at any trivial polynomial-height positive bound for M_γ(0), iterate the inequality a finite number of times for each desired ε, since upon normalizing by A²K⁴ it reads
       M̃_γ(R) ≪ X^ε sqrt(M̃_γ(r) · (R_y/N²)) + O(1).
The limits of the exponents are given by R_y/N², with no assumption of a diagonal reciprocal variance and no infinite iteration in seminorms.

Consequently at balance we have the **unconditional signed reciprocal-carrier bound**
 \[
      E_\gamma(\beta;\Omega)
         \ll_\epsilon X^\epsilon A²K⁴\,(R_y/N²)
         \ll_\epsilon X^\epsilon A² K⁵.                    (5)
 \]
In the medium/small gaps G≲K², C3-394 §2's retained root-pair bound gives R_y≪X^ε N² (put L=NG/A≲A), so in that sector **(CD) holds for the actual smooth reciprocal list**. At larger gaps the generic signed reciprocal variance (5) still has a factor K above its diagonal target. For G~A its positive uncentered density lower bound A³K⁸/N=A²K⁷ is two powers of K larger than (5). Thus (5) is a genuine centered cancellation result in the reciprocal carrier, not deduced from a positive spacing bound on that list. It does NOT improve the radical high-gap bound: applying forward and reverse inequalities without a further signed estimate only compares the two normalized variances, and cannot give a contraction. If a diagonal estimate on either side is established uniformly in the finite derivative class, the other follows by the corresponding finite recursion. The exact balance scales, actual smooth gap supports and all product/rational masks are required; no general arbitrary-weight or global C3 conclusion is claimed. 
## 7. Explicit deterministic reference densities
To make the centered issue quantitative, compute the actual smooth continuous long-coordinate references while retaining the short integer factor labels.

For the radical list, at fixed n=k₁ j₁ and k₁,k₂, replace the second long coordinate by integration, using
     j₂(y)=(sqrt n+sqrt y)²/k₂,   dj₂/dy=(sqrt n+sqrt y)/(k₂ sqrt y)≍1/(Kσ).
Then integrating the first long j₁ over its O(F) interval and summing the K² possible short labels gives a continuous pushforward density f_y(y) with every fixed derivative bounded by
      |f_y^(r)|≪_r (N/σ) Y₁^{-r}
on its compact y-support of size O(Y₁). The exact normalized h/L=(2 sqrt(ny)+y)/L, both normalized long coordinates and all smooth weights have bounded derivatives in y/Y₁ before these estimates, so no hidden derivatives of the factor count are assumed. In particular its total variation/mass is O(N²σ). For an admissible nonnegative smooth subpatch weight, the density is also of this order pointwise on a fixed inner y interval, so its square-mean is ≍ N³. Thus an ordinary positive local averaging kernel of width 1/X₁ and nonzero integral would produce the deterministic continuum term of size
       X₁^{-1} ∫ |f_y|² ≍ N³ σ/A,
precisely the density scale in the earlier uncentered root-pair count (for σ~1 this is N³/A).

For the reciprocal list, write C=−γ, use the exact z_*(x)=c C x/(b C−x) at fixed x,b,c. Its continuous Jacobian is
      |∂z_*/∂C|= c x²/(b C−x)² ≍ Kσ².
Integrating x over O(AK) and summing b,c over O(K²) genuine short labels gives continuous density f_γ(C) with
     |f_γ^(r)|≪_r A K⁴ σ² X₁^{-r}
on size O(X₁), because the normalized p/G=(x/b)²/((C−x/b)G) and other shape parameters vary smoothly in C/X₁. Its total mass is O(A² K⁴ σ); on suitable nonnegative subpatches it has square-mean ≍ A³ K⁸ σ³. Thus the nonzero-mean positive kernel of width 1/Y₁ would yield
        Y₁^{-1} ∫ |f_γ|² ≍ A³ K⁸ σ/N,
the same scale as the elementary binning lower bound for suitable positive actual reciprocal-label boxes. These are actual smooth-reference computations, not generic iid density assumptions.

In the actual proof, however, both high-frequency kernels are bandpass: their Fourier transforms vanish on a neighborhood of zero. Therefore their real-space integrals, and indeed every fixed polynomial moment, are exactly zero (each is a constant multiple of a derivative of the Fourier transform at zero). Equivalently repeated smooth IBP gives
       |f̂_y(ξ)|≪_J N²σ·(X₁Y₁)^{-J} for ξ≍X₁,
       |f̂_γ(η)|≪_J A²K⁴σ·(X₁Y₁)^{-J} for η≍Y₁.
Together with the mixed continuous-label deletion already checked, this proves the deterministic smooth continuum contribution, including the leading density scale and all fixed Taylor orders, disappears in the *actual signed centered frequency energies*. The result does not prove that the arithmetic discrete correlation equals this smooth continuum plus a diagonal-sized fluctuation. Such a claim would be exactly the still-open signed generic large-gap estimate. This explicit calculation distinguishes the successful continuum subtraction from the unresolved arithmetic correlation.
Independent review §§6–7: FULL PASS for the reverse exact band-preserving transfer, unconditional centered Eγ≪X^ε A²K⁵ (and diagonal ≤A²K⁴ in G≤K² from the retained root-pair bound) at balance, and explicit continuum-reference density calculations. Checked the positive equality-center and Taylor remainder AK⁶, Poisson signs, compressed reciprocal Gaussian, actual β/y physical supports, exact reverse band factor, scale and finite derivative recursion. This is a real signed reciprocal carrier energy gain beyond its generic positive density, but it does not improve the remaining generic high radical bound. No unconditional CD at larger gaps or global C3 proof.
## 8. Exact connection of (CD) to the weighted reciprocal comb
For the hardest σ comparable to one at balance, there is an exact link to the high weighted short-product CRT problem rather than an assumption that their frequency partitions coincide. In fact the following kernel identity works at every σ, with the caveat on shrinking separated bands below.

Let λ₁=b/x, λ₂=c/z, r=λ₁−λ₂>0 (write r′ for a second actual pair), γ=−1/r. Set s=X₁ r, s′=X₁ r′, so s,s′ range in fixed compact positive intervals. Put T₀=Y₁ X₁²=N A², independently of σ. In the expanded γ high-band energy the exact kernel identity is
 \[
   K_2(Y₁(\gamma-\gamma')) =
        K_2\!\left(\frac{T₀(r-r')}{ss'}\right)
      =ss'\int_{\mathbb R}\Omega(w ss')\,e(w T₀(r-r'))\,dw.       \tag{6}
 \]
This follows simply by change of variable in the defining Fourier integral of K₂. There is NO freezing or Taylor error here. The smooth joint weight in w,s,s′ is compactly supported with w bounded away from zero because Ω is a compact positive band and s,s′ are positive comparable.

The actual reciprocal-side weight can be extended smoothly to the independent normalized variables
    t₁=Aλ₁, t₂=Aλ₂, s=X₁(λ₁−λ₂), b/K,c/K.
Indeed x/(A b)=1/t₁ and p/G=s/(t₁ t₂), so normalized derivatives of the original true coefficient remain bounded uniformly in these independent coordinates. Keep fixed enclosing compact cutoffs, with t₁,t₂ positive comparable and s supported away from zero. Evaluate the extended amplitude only at its actual labels, where the s identity holds. No frequency band or arithmetic gap is discarded. Do the same for the primed list. Fourier-expand the full smooth coefficient of (6), including Ω(wss′), in these independent variables and w on a fixed larger periodic rectangle. Coefficients have rapid decay of all required fixed seminorms. The mode in s produces exactly e(m X₁(λ₁−λ₂)/c₀) for a fixed period constant c₀, and the mode in s′ similarly. Thus each separated term of the expanded energy is a bounded smooth integral over t=wT₀ of a product
   [D₁(t+m X₁/c₀) conjugate(D₂(t+m X₁/c₀))]
     · conjugate([D₁′(t+m′ X₁/c₀) conjugate(D₂′(t+m′ X₁/c₀))])
up to a harmless unit Fourier modulation in t and the overall 1/T₀ normalization. Here each D_i is an actual weighted rational comb
        D_i(t)=Σ_{b~K,x~AK} smooth_normalized_weight(b/K,x/(AK)) e(t b/x).
The t_i=A b/x Fourier modulations are smooth bounded factors in these same individual normalized labels. The actual kinematic gap support originally encoded by s and s′ is represented exactly by the Fourier expansion; no arbitrary sharp subset of fraction labels is used. Since T₀/X₁=NG is polynomially large, on all retained subpower Fourier modes the shifted t variables remain in the same fixed comparable positive T₀ band. The remote Fourier indices are negligible by their rapid decay and polynomial label bounds.

Cauchy in t gives a product of two mixed fourth reciprocal comb norms. Thus the following uniform smooth-weight mixed fourth bound (with harmless fixed band enlargements and finite seminorm dependence) suffices for (CD):
 \[
    \frac1{T₀}\int_{t\asymp T₀}
       |D_1(t)/K|² |D_2(t)/K|²\,dt
         \ll_\epsilon X^\epsilon A².                       \tag{7}
 \]
At σ comparable to one the actual λ₁,λ₂ ranges can be covered by finitely many fixed normalized interval pairs separated by ≫1/A, since s is bounded away from zero. Insert that finite partition before the expansion. On each such pair the individual weights keep those disjoint frequency bands. Cross terms among the finitely many partitions are bounded by the energy L² triangle inequality. Thus in these largest gaps (7) needs only the **actual separated mixed weighted two-product reciprocal comb**, not a fully unrestricted fourth moment. Its scales T₀=N A², short numerators K, denominators A K and coefficient normalization 1/K coincide with the underlying genuine rectangular short-product comb of C3-350/359 at their corresponding balanced high scale. This is precisely why their unresolved four-distinct-shift signed correlation remains relevant. At smaller σ the frequency separation is only σ/A; a separate quantitative treatment of shrinking band partitions/derivative losses is needed if importing a theorem stated only for fixed separated bands, while an unrestricted uniform weighted fourth estimate would suffice directly by the exact expansion above.

This identity is a structural connection, not permission to insert a later arbitrary α arc selection from another proof: the exact mask on those arcs must first be transferred through (6) and all t shifts. It is also not a proof of (7). The reverse theorem §6 gives a genuine upper bound for the corresponding nonlinear centered γ energy, not automatically the exact reciprocal comb fourth moment in the other direction. The generic high large-gap CD hypothesis and thus the missing native balanced endpoint remain unresolved. 
The same connection is actually two-way for the true **gap-retained** reciprocal pair sum P(t)=Σ_{actual λ} β(...) e(t r), with β a smooth weight on the stated actual compact shape and p/G gap coordinates (do not replace it by unrestricted independent factor masks at small σ). For a fixed smooth positive high cutoff W, its normalized energy at T₀ is expanded with kernel K_W(T₀(r-r′)). Since T₀(r-r′)=Y₁ s s′ (γ−γ′), the inverse exact identity is
 \[
 K_W(T₀(r-r'))=(ss')^{-1}\int W(w/(ss'))\, e(wY₁(\gamma-\gamma'))\,dw.
 \]
Here again w is in a fixed compact band away from zero. Smooth Fourier separation in s,s′,w (and true weights) produces cross high-band γ energies with permissible smooth modulations e(m s) on the γ side; s=X₁ r is a smooth uniformly normalized function of (x/(Ab),p/G,b/K,c/K), so their fixed derivative norms grow only polynomially in the mode and are absorbed by Fourier decay. Applying Cauchy and the already proved unconditional reverse bound (5) gives
        T₀^{-1}∫ W(t/T₀)|P(t)|² dt ≪ X^ε A² K⁵,
and in G≲K² the bound is instead X^ε A²K⁴ by the verified diagonal CD there. If P is the separated product of two individual rational combs (hard σ~1, fixed nonzero band separation), normalization P/K² gives the corresponding mixed fourth bound X^ε A² K, not the desired X^ε A². For small G this statement with P/K² retains the actual smooth gap mask and must not be asserted for a full unrestricted product. This gives exact equivalence of the diagonal CD hypothesis to the genuine smooth gap-retained reciprocal-comb diagonal class (in the same finite derivative sense), and a conditional implication from the fixed separated mixed fourth at the largest gaps. It does not claim a stronger published reciprocal-comb exponent than earlier root/comb transforms; the value is the direct two-way identification of the actual centered weights and bands.

**Independent audit of §8: PASS within exact smooth gap-retained scope.** The two kernel substitutions and Jacobians, uniform derivatives, band-preserving frequency shifts, and weighted Cauchy estimates have been checked. The resulting equivalence is not an unconditional diagonal bound in the largest gaps, and no global upper exponent is changed. This is an internal AI cross-audit, not human peer review.


## 9. Independent smooth-factor transference to twisted full divisor short-band moments
This is a separate conditional arithmetic route, not an assertion that a full divisor moment bounds a rectangular signed moment by positivity. It uses the actual normalized smooth rectangle weights and can thus preserve their high-frequency support exactly. It identifies a familiar but still difficult analytic sufficient input for CD.

At balance the short rectangular comb has T₀=X₀=N A²=A³K, short pulse width A=X₀^{3/10}, factors Q=A K and J=X₀/Q=A². A genuine smooth reciprocal comb D_i(t)/K after Poisson in its short integer numerator b has the centered pulse representation
     Σ_{q~Q} Σ_m Φ_{q/Q,t/X₀}((q m−t)/A),
with all exact labels retained, bounded normalized smooth q,t derivatives and uniformly Schwartz pulse kernel whose Fourier support lies in a fixed compact band separated from zero. This is the earlier audited short-product representation (C3-350/359). Smooth Fourier separation in q/Q,t/X₀ and using an enlarged m/J weight equal to one on the principal product range reduces by absolute summable coefficient norms and L² triangle to rectangle sums
       \mathcal D_W(x)=Σ_{a,b\in Z_{>0}} W(a/Q,b/J) φ((ab−x)/A)
on x~X₀, with W fixed compact smooth in positive factors, φ Schwartz and its Fourier support away from zero. Terms outside the principal product range have negligible tails; no factor mask on genuine products is dropped. In mixed fourth estimates the two frequency bands can be retained in their respective kernels.

Define the true weighted product coefficient
       C_W(n)=Σ_{ab=n} W(a/Q,b/J).
Write u=n/X₀ and v=a/Q. On fixed positive normalized supports its weight is
       \widetilde W(u,v)= W(v,u/v).
Take Mellin/Fourier inversion in log v, and smooth periodic Fourier expansion in u on a fixed enlarged rectangle:
       \widetilde W(u,v)=∫_\mathbb R Σ_{\ell\in Z}
                       c_\ell(η) e(\ell u/c_*) v^{iη}\,dη
with the harmless convention constant included in c. The coefficients are rapidly decreasing in both η and ℓ by repeated derivatives of the fixed smooth compact weight; smooth exterior cutoffs in u can be put equal to one on the principal positive n/X₀ range. This is exact Mellin inversion on the real log-support and exact Fourier expansion on the enlarged fixed interval, not a replacement of the rectangle by an unweighted all-divisor sum. Therefore
       C_W(n)=∫ Σ_\ell c_\ell(η) Q^{-iη} e(\ell n/(c_* X₀))
                          σ_{iη}(n)\,dη,
where σ_{iη}(n)=Σ_{a|n} a^{iη} is the classical twisted divisor coefficient. The formula is used on the principal compact n/X₀ range; outside, retain the harmless exterior cutoff (or use the rapidly small pulse tails). All identities and exchanges are first finite label sums; the absolutely summable coefficient seminorms justify the integral/sum interchanges.

Inside the short pulse,
       e(\ell n/(c_* X₀))=
       e(\ell x/(c_* X₀)) e((\ell A/(c_* X₀)) ((n−x)/A)).
The first factor has unit modulus (and is harmless in a mixed product norm); the second simply modulates φ by frequency \ell A/(c_*X₀). On effective subpower ℓ this tends to zero, so compact Fourier bands stay away from zero and separated bands remain separated; the remote Fourier tails are arbitrarily negligible by smoothness. The smooth exterior cutoff in n/X₀ may be frozen at x/X₀ with error O(X^{Oζ} A/X₀) per nearby n, harmless by divisor bounds; or leave it in the twisted short-sum theorem. The number of nearby n is O(X^ζ A), coefficients divisor-bounded (|σ_{iη}(n)|≤d(n) uniformly for real η), so this error is much smaller than diagonal amplitude. For Mellin twists restrict |η| to an arbitrary small subpower enlargement using coefficient decay and divisor bounds; alternatively use a theorem with polynomial dependence on |η|.

Consequently a sufficient classical-type signed theorem is the following, uniformly for real η and ψ (or with polynomial dependence on them and on fixed kernel seminorms), fixed smooth cutoffs and fixed separated nonzero bandpass kernels at h=A, x~X₀:
 \[
 \frac1{X₀}\int W_0(x/X₀)
       \left|\sum_n σ_{iη}(n)\phi((n-x)/h)\right|²
       \left|\sum_m σ_{iψ}(m)\phi'((m-x)/h)\right|² dx
       \ll_\epsilon X₀^\epsilon h².                       \tag{8}
 \]
At the exact C3 normalized scales this would imply the required mixed weighted reciprocal comb fourth and hence CD, via L² triangle for the two factors, the exact Mellin/Fourier decomposition above, and the audited §8 kernel transfer. An individual fourth bound of that size for all such twists would suffice by Cauchy as well. The smooth finite derivative uniformity must be strong enough to sum the Mellin/Fourier coefficients; an arbitrary pointwise assertion for each kernel without uniform seminorms is insufficient.

No theorem (8) is claimed here. This is a connection to bandpass twisted-divisor short-interval fourth moments, not a license to use a positive full-d(n) bound for actual centered rectangle weights. A targeted check of Tanigawa–Zhai, *On the fourth power moment of Δ(x) and E(x) in short intervals*, arXiv:0805.1525, shows their Theorem 1 assumes h≫X₀^{3/7}, whereas the native pulse h=X₀^{3/10}; it also concerns a different unweighted sharp difference. It does not provide (8). The broader recent almost-all-interval uniformity theorem arXiv:2411.05770 supplies o(h times logarithmic size) for standard full divisor sums, not the h² signed fourth of these actual twisted kernels. These targeted incompatibility checks are not exhaustive novelty claims. The normalized smooth rectangle has genuinely been used to preserve all its masks as an exact Mellin superposition, but the required high-band diagonal remains unproved. Therefore no generic contraction or global exponent follows.

**Independent audit of §9: PASS for conditional transference only.** The simultaneous Mellin/Fourier reconstruction, cutoff, smooth band-preserving modulation, finite seminorm dependence, and mixed norm triangle have been checked. Equation (8) is a still-unproved sufficient signed theorem at h=X0^(3/10); ordinary published divisor increment bounds at larger scales do not prove it. No new CD bound or global endpoint. Internal AI audit, not human peer review.

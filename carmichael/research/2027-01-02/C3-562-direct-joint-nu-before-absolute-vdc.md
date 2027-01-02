# Direct single-row joint companion–nu–residue averaging before absolute values

January 2, 2027. Candidate genuinely coupled signed improvement of the C3-550 direct vertex projection. Use squared p=A (smallest), remaining r=B and moving physical companion x=q0=C (largest). Ordinary shifts in x, global Cauchy/van der Corput, then summation over the actual ν harmonic BEFORE absolute values produce a saving from an elementary affine HIGH-digit map in r. Works for arbitrary composite physical labels, no Weil or powerful deletion needed. Cap result Z41 versus earlier one-shift Z43.5, still far above target Z33/known BM at cap. No global endpoint.

## 1. Exact positive original expression and weights

Use C3-550 exact necessary projection m−V k+Ψ(r)+sbar≡0 mod P=x p² (q=x p,s=x+p), on physical pairwise coprime r,p,x. Original m,k smooth compact nonnegative weights cover actual ranges; retain smooth bounded dyadic label weights (primality and other omitted masks may be dropped only positively before expansion). As in that reviewed note, use n=xν+p j with centered ν mod p. At cap p~P_s=Z13,r~R=Z15,x~C=Z17,M=Z18,K=Z5, actual
  J=Q0 P_s/M+Q0/K ≍Z12, N=P_s/K≍Z8, Q0=C.
After ordinary Poisson, original principal weight times normalization is
  MK/(x p²) what(−M j/(x p)−Mν/p²) vhat(Kν/p).
All aliases and tails negligible with arbitrary small fixed X^η loss on |j|≲J X^η, |ν|≲N X^η, by uniform Schwartz estimates and polynomial population as in C3-550. Centered reps automatic there. Use smooth fixed truncations at these enlarged dyadic widths if desired (not sharp moving centers), so the same ranges/tails work for each shifted x in its actual support. Factor a single dyadic normalization MK/(C P_s²) out of the total, and include bounded varying C P_s²/(x p²) in the weight. No replacing x by constant inside inverses or harmonic selectors.

The exact regrouped phase previously checked for the largest moving companion is
  e_(p²)(ν overline(r+p)) 
  × e_r(−j pbar_r xbar_r)
  e_(p²)(A_p overline(x+p))
  × e(j/(r p x)+j/(x p²)),
  A_p=(ν−j)−pν rbar_p (mod p²).                               (1)
All inverse masks actual units. The first factor is frozen in x. Include the last tiny exact real term in the weight (it depends j but not ν).

For each fixed p,r,j,ν let F_{p,r,j,ν}(x) denote its summand including the actual x weight and unit masks, zero outside O(C) support. It is bounded X^epsilon uniformly, with all fixed ν derivatives of the *nonmodular weight* bounded on scale N: M/p² ≍1/N since p≍M/K, and K/p=1/N. For a shifted correlation weight (product of weights at x+h and x), with both x and x+h on actual dyad, these bounds persist. More precisely the ν weight has L1 norm O(X^epsilon N) and r-th derivative L1 O(X^epsilon N^(1−r)) for any fixed order r; original Schwartz in ν/N and the harmless truncations ensure this uniformly j in the actual padded support. The real correction has no ν dependence. These are direct analytic symbol bounds; the modular coefficients themselves are not differentiated.

## 2. Global Cauchy/ordinary-shift inequality with phase retained until ν average

Let S_total=Σ_{p,r,j,ν} Σ_x F_{p,r,j,ν}(x) after factoring the constant normalization. Outer population ≤X^epsilon P_s R J N. Cauchy in these four actual outer labels gives
  |S_total|² ≤ X^epsilon P_s R J N Σ_{p,r,j,ν} |Σ_x F_{p,r,j,ν}(x)|².
Now for every outer tuple use shift averaging by ORDINARY integer h, H≈C with small fixed H≤C/2. Since all x supports and their shifts are in the same length O(C) interval, the Cauchy constant in the standard van der Corput inequality is uniform. Sum that inequality over all outer tuples BEFORE taking absolute values of off correlations: expanding the square gives a real weighted sum of correlations, with weights depending only on h,H. Thus
 Σ_outer |Σ_x F(x)|² ≪ X^epsilon[
  P_s R J N C²/H
  +(C/H) Σ_{1≤h<H} |Σ_{p,r,j,ν,x} F_{p,r,j,ν}(x+h) overline(F_{p,r,j,ν}(x))|
 ].
This is the crucial distinction from applying triangle separately in each ν or r. The first term follows from ordinary diagonal mass, uniform bounded weights. In every off term, both x and x+h must belong to the actual original dyad and be p,r units; we never evaluate inverses when that domain is absent. No modulus shift of length exceeding the physical interval is used.

On an occupied shifted domain, let D=overline((x+p)(x+h+p))_(p²), unit modulo p². Frozen phase in (1) cancels exactly. The p² inverse difference is −hD modulo p², so the resulting phase is linear in j,ν. Its ν coefficient, independent of j, is
  β_r≡−h D(1−p rbar_p)/p² (mod 1).                            (2)
The r-modulus piece e_r(−j pbar_r[overline{x+h}_r−xbar_r]) and the remainder from A_p are entirely linear in j only. No need to assume that coefficient is a unit; it is irrelevant when bounding after ν summation. The real phase difference depends on j only. For fixed p,h,x,r,j, ordinary Poisson (or discrete summation by parts) on the ACTUAL smooth ν correlation weight therefore gives
  |Σ_ν weight e(ν β_r)| ≪_D X^epsilon N(1+N||β_r||)^(-D)
for every fixed decay order D. Namely derivatives in ν of order d have L1 O(X^epsilon N^(1−d)); Fourier transform at all integer aliases yields this estimate on the circle. The old j-dependent selector remains in that weight with uniform ν derivatives. Then sum the O(X^η J) actual j integers by absolute magnitude. Only after this ν cancellation and j bound take triangle over p,h,x,r. This does not discard a varying r phase before the ν operation.

## 3. Exact low/high digit count over the actual r intervals, all composite p

For fixed p,h,x with x,x+h p-units, put w=h D modulo p², d_h=gcd(h,p)=gcd(w,p), since D is a unit. As y=rbar_p runs over unit residues, the numerator w(1−p y) of (2) has a CONSTANT low digit w modulo p. Its high digit modulo p is an affine function of y with multiplier −w; image step d_h and at most d_h preimages per value, valid on a composite ring as well (restricting y to units only reduces counts).

For a centered residue interval of length O(Λ p K), i.e. ||β_r||≲Λ/N with actual N~p/K, count those high digits in it. The fixed low digit restricts to at most O(1+Λ K) consecutive high-digit values (split a wrapping arc into at most two). In one image class modulo d_h, O(1+Λ K/d_h) such values, each with at most d_h solutions. Thus at most O(Λ K+d_h) inverse unit residues y. Taking inverse gives the same number of r residues mod p. Each r class has O(1+R/p) physical positive representatives in its actual dyad, no free averaging. Other r-unit masks involving x,x+h may be dropped positively only NOW in this bound after ν cancellation. Consequently dyadic summation in the Schwartz tail above gives
  Σ_{r~R, actual units} (1+N||β_r||)^(-D)
   ≪ (1+R/p)(K+d_h)
for fixed sufficiently large D, uniform all composite p (the letter D in decay is not the fixed inverse above). This also covers intervals wider than the circle by an upper bound; no assumed equidistribution of the high digits. If x or x+h not unit p, its original domain contributes zero instead of invoking a nonexistent inverse.

Average over the nonzero ordinary shifts using
  Σ_{1≤h<H} gcd(h,p) ≤ Σ_{d|p} φ(d) floor((H−1)/d) ≪ H τ(p).
Zero shift was already the diagonal term and is not included. Thus when summing all off correlations, after the ν cancellation:
 (C/H) Σ_{h≠0}|combined correlation|
   ≪ X^epsilon P_s J N C² (1+R/P_s)(K+1).
Here x count ≤O(C), number p≤O(P_s), actual r bound as above, and j count ≤X^epsilon J. No Weil, prime power stationary phase, artificial shift-domain enlargement, or independent ν,r densities. The low/high digit relation is exactly why their joint average saves.

## 4. Cap aggregate and precise limitation

Combine the global Cauchy and vdc inequalities to obtain
 |S_total| ≪ X^epsilon P_s R J N C
   [H^(-1)+(1+R/P_s)(K+1)/R]^(1/2).
At cap H~C=Z17,R=B=Z15,P_s=A=Z13,K=Z5, second term ≍K/P_s=Z^(−8), dominates. Restoring dyadic normalization MK/(C P_s²) gives raw factor
 P_s R J N C * MK/(C P_s²) ≍P_s R C=ABC=Z45
because J≈Q0 P_s/M and N≈P_s/K at cap. Therefore actual entire positive projected count has rigorous candidate upper bound
  ≪ X^epsilon Z^(45−4)=X^epsilon Z41.
This is a genuine JOINT signed average over the largest physical companion x, ν and remaining label r (enabling low/high high-digit count), not independent multiplication of one-variable savings. It handles arbitrary composite physical labels, keeps coprimality in each actual phase, and controls both positive axes and nonzero terms together. It improves the previous one-shift modulus-lowering attenuation but is still eight powers above the direct Z33 target (and worse than known BM cap tie); no new global exponent. In other boxes retain literal J,N,H and ratio (1+R/P_s)(K+1)/R, and the actual ν derivative M/p² vs K/p; the cap equivalence p≍M/K was used for that uniform ν scale. No uniform neighboring endpoint claim.

Independent mathematical AI cross-check passed Sections 1–4, including actual joint frequency order, shift mask, composite gcd average and normalization. Further frequency cancellation must retain the exact same coupled residuals. The direct target and neighboring-box transfer remain open; no external peer review is claimed.

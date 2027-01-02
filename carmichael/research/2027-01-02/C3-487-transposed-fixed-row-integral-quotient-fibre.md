# Transposed integral quotient graph: a pointwise full-neighbour cap at fixed actual (b,c)

January 2, 2027. Independently cross-checked research result. This is a structural transfer of the existing internally reviewed PR14 integral surface and arithmetic quotient circular-free determinant arguments to the opposite physical fibre. It does not assume the conjectural 1/3 endpoint, and does not prove the remaining direct pair target. It gives a new pointwise bound strictly stronger than the elementary fixed-k cap in the cap neighbourhood. It is conditional on the validity of the same PR14 analytical determinant ingredients (including the repaired complementary-minor quotient and smooth prime-pool arguments), rather than a claim of external peer verification.

## 1. Exact full graph with a horizontal and q² modulus

Fix actual pairwise coprime b,c, q=bc, s=b+c, and a positive full neighbour a,m,k, where (a,q)=1 and
  k a q = m(q+a s)+a+s.
As a consequence of the full equation, a divides m q+s. Put
  Q=q+a s, R=(m q+s)/a, D=q², E=s²−q, y=k.
Then direct substitution (multiply the full equation by q and use m q=aR−s) gives the exact integer graph
  Q R = D y+E.                                         (1)
Conversely, an integer graph point with the original unit, integrality, sign and interval masks recovers m=(aR−s)/q and k=y. We retain those masks; no relaxed point is called a true neighbour.

Here E>0 and gcd(s,D)=gcd(E,D)=gcd(Q,D)=1. The first two follow from gcd(q,s)=1 and E≡s² mod q; the last follows from Q≡a s mod q. At fixed y, (1) gives only divisor-many Q, hence a,R,m; at fixed a, the genuine q-only residue m mod q is unique in an interval of length M<q, then k,R are fixed. Thus both fixed-coordinate divisor caps are valid, uniformly.

Write logs to base X:
  α=log A, β=log B, γ=log C, μ=log M,
  B₀=β+γ, D₀=2 B₀, K=μ−α, J=B₀+K.
Assume A≤B≤C, M<BC, K>0, α>0, and choose a horizontal block width X^u with 0<u<α. On actual dyads Q≈q, because a s≲q, and R≈q M/A. With an integer block centre a₀≈A, x=a−a₀, Q_c=q+s a₀, we have |x|≲X^u, Q=Q_c+s x, gcd(Q_c,s)=1, and |R|≲X^J. All constants and E/D=O(1) are uniform. Notice the scale of the rational x-basepoint is X^β (q/s), not X^α; this asymmetric distinction is essential.

## 2. Surface/quotient determinant transfer, with correct asymmetric basepoint heights

The exact PR14 integral surface determinant uses only Q_c+s x, QR=D y+E, the displayed units at primes of D, integer coordinates x,R, and the scales B₀,D₀,K,J,u. Thus for a positive fixed θ, with
  c_x=(θ²+θ+1/3)/2, c_f=c_x+θ/2+1/6,
  R_s=max(0,[c_x u+(θ/2+1/3)J−(θ/2+1/6)D₀]/c_f),
its arithmetic groups and disjoint factorial supports give the same root degree X^{R_s+o(1)}. Refinement prime steps coprime to D, and the Bézout cost for nonpersistent factors, apply verbatim. All leaf factor degrees are bounded with constants independent of the row. The number of horizontal blocks per row is O(1+X^{α−u}). Hence if every persistent bounded-degree curve has point cap X^{P_c+o(1)}, the pointwise full-neighbour count satisfies
  n(b,c) ≪ X^{ε+α−u+R_s+max(R_s,P_c)}.                  (2)
This is the prior exact degree-refinement count; no new assumption about a uniform global factorization is used.

The basepoint for each block is
  (x_*,y_*)=(-Q_c/s,−E/D)=(-a₀−q/s,−E/q²).
Both corresponding denominators are in lowest terms, as gcd(Q_c,s)=gcd(E,D)=1. Nonpersistent factors have divisor-many points by the same nonzero evaluation at this basepoint. Persistent primitive absolutely irreducible factors G of partial degrees i,j≥1 and multiplicity r≤min(i,j) transform to the exact integral quotient
  F=D^j G(x,(QR−E)/D)/Q^r.
The PR14 proof of its degree and weight, arithmetic complementary minors, and archimedean scaled-height bound uses only these graph data. In particular E/(D X^K)=O(X^{-K}) is uniformly bounded; the leading R coefficient of the scaled substitution at x=0 is bounded away from zero. At any p∤D, the substitution of the nonzero polynomial Q mod p is injective, so F is nonzero mod p (no global primitive F assumption at primes of D is necessary). The prior repaired smooth-point prime-pool argument uses bounded degree and polynomial height. Consequently its curve cap is
  P(G) = [((2p−1)ℓ+j p²)u+(ℓ+j)J−ℓ D₀
           −(2p−1)(H+(j−r)B₀−jK)]/(ℓ+jp)²,             (3)
where ℓ=i−r, p>1 is a fixed ordinary rational shape parameter, and H is a lower logarithmic height bound of G(X^u x,X^K y). The count is ≪X^{max(0,P(G))+ε}.

We give the changes to the height proof explicitly. Write G=ΣP_f(x)y^f; let f be the degree after specializing x=x_*, so r≤f≤j, and n₀=deg P_f. The elementary integrality and rational-root divisibility bounds are unchanged:
  H≥max(iu, jK+1_{f<j}B₀, fK+rD₀−i(B₀−u)).             (4)
Indeed Q divides P_j if f<j; the rational root −E/D of multiplicity r gives D^r | s^{n₀} P_f(x_*). Evaluation with |x_*|≈q/s≈X^β costs at most n₀(B₀−u) after clearing s. In particular, besides (4), add fK to the following lower bounds for the coefficient norm of P_f:
  n₀<2r: B₀+(2r−1)u;
  n₀>2r: (2r+1)u.                                      (5)
For n₀=2r write its height as 2ru+η, leading coefficient p₀, and ζ=s^{2r}P_f(x_*)/q^{2r}, a nonzero integer. Since Q_c≡q mod s and gcd(s,q)=1,
  ζ≡p₀ (mod s), |ζ|+|p₀|≲X^η.                         (6)
Thus the distinct case gives η≥γ−o(1). In the equal case, P_f(x_*)=p₀(q/s)^{2r}. As a₀≈A≤q/s up to fixed constants, the leading difference
  (a₀+q/s)^{2r}−(q/s)^{2r} ≍ a₀(q/s)^{2r−1}
is positive, and lower terms have size O(X^{η+u+(2r−1)β}). Since |p₀|≥1, η≥α−u−o(1), not β−u. The latter replacement would be false in this asymmetric graph.

If f=j, the repeated Taylor derivative divisibilities D^{r−h}|P_j^{[h]}(x_*) in the localization away from s follow by the same multiplicity rational-root argument. If η<γ with a fixed margin, (6) gives equality. Hence
  P_j=p₀ a^{2r}+Q P^{(1)}, a=a₀+x,
with integral quotient degree at most 2r−2, and the same derivative divisibilities with r replaced by r−1. For the latter, each Hasse coefficient of a^{2r} at a=−q/s contains the required q^{2(r−h)} power; division by primitive Q=s(x−x_*) shifts the Taylor index. In the larger X^β-radius coefficient norm, the t-th quotient has size O(X^{2(r−t)β+η+t(β−γ)}). This follows using norm equivalence and polynomial division in bounded degree: Q scaled at radius X^β has constant and linear coefficients comparable with q, and the uniform inverse multiplication norm is O(1/q). Since β≤γ, the bounds for the corresponding evaluation-congruent integers at every step are O(X^η), preserving the strict margin for equality. If an iterated quotient drops below degree 2(r−t), the same rational evaluation divisibility either forces its norm to be at least X^{2(r−t)β+γ}, contradicting the strict η<γ margin, or the quotient is zero and the iteration terminates with remaining coefficients zero. This iterates to
  P_j=Q^r V(a²/Q), V∈Z[Y], degree r, lc V=p₀≠0.
On the positive a-block, (a²/Q)'=a(2q+s a)/Q²≈A/q. A block of length comparable to X^u maps to an interval of length ≳A X^u/q, and a polynomial with a nonzero integer leading coefficient has supremum ≳_r the r-th power of this length (finite differences). Multiplying by Q^r gives coefficient-height lower bound r(α+u)=2ru+r(α−u). Let the strict margin shrink. Thus the valid n₀=2r bound (to be added to fK) is
  2ru+min(γ, (r if f=j, otherwise 1)(α−u)).              (7)
This is a direct transposed version of PR14's iterated-height mechanism; it does NOT import its original ordered a,b,c scale inequalities.

For j=1 the original resultant alternative is valid: if the rational y-graph has nonconstant denominator, its nonzero resultant gives divisor-many points. For constant denominator d₀ in G=P(x)+d₀y, the basepoint gives D|d₀ and s|lc P, exactly by reduction modulo s after clearing denominators. Local interpolation at primes of d₀ (primitive G) gives the same stride ≥|d₀|^{1/n}, n=deg P, and real interval length O((|d₀|X^K/|lc P|)^{1/n}), so P_c≤max(0,K−γ). Curves of total degree at least 22 may alternatively use the ordinary fixed-degree cap max(u,K)/22; this avoids any need for unbounded-degree uniformity. Vertical/horizontal and non-rational components have the prior divisor/finite-intersection costs.

Equations (2)–(7) are a uniform pointwise graph theorem for all specified dyads, with the finite type maximum (i,j≤21 etc.) supplying P_c if the large-degree tail is used. They require no prime assumption on b,c, only their actual coprimality, and retain the genuine normalized full equations. The elementary caps n(b,c)≪X^ε min(K,1+√T) remain available independently.

## 3. Analytic cap certificate in the hardest benchmark box; no large finite enumeration needed

In X=Z^99 units at the cap let
  (α,β,γ,μ)=(13,15,17,18), B₀=32, D₀=64, K=5, J=37.
Take u=12, θ=4/5, and p=3/2 in (3). (All displayed exponents in this paragraph are measured in Z units.) Then c_x=133/150, c_f=109/75, and R_s=113/109. For j≥2 the curve expression simplifies exactly to
  P(G)=(64r+10j−3ℓ−2H)/(ℓ+3j/2)².                    (8)
We claim P(G)≤22/25 for every degree type, using only (4)–(7). Here are the direct inequalities, including all three coefficient-degree cases.

If f=j:
- For n₀<2r, (5) gives numerator ≤16r−40−3ℓ. For positive values use j≥r and maximize (16r−40)/(9r²/4) over r>0; it is at most 32/45.
- For n₀>2r, ℓ≥r+1 and numerator ≤16r−24−3ℓ≤13r−27. If positive, r≥3, and divide by (5r/2+1)², giving ≤13/(25r/4)≤52/75.
- For n₀=2r, ℓ≥r and numerator ≤16r−2min(17,r)−3ℓ. If 2≤r≤17, this is ≤11r and denominator ≥25r²/4, so ≤44/(25r)≤22/25. If r=1, use j≥2 and ℓ≥1 to obtain ≤11/16. If r>17, numerator ≤13r−34 and denominator ≥25r²/4, giving <22/25.

If f<j, lower f to r in all height bounds, with j≥r+1:
- For n₀<2r, numerator ≤6r+10j−40−3ℓ≤16j−46. Positive values divided by 9j²/4 give ≤256/(9·46) <22/25, by elementary quadratic maximization.
- For n₀>2r, ℓ≥r+1 gives numerator ≤3r+10j−27≤13j−30 and denominator ≥(2+3j/2)². This ratio is <22/25 for all j≥2 (expand the desired quadratic inequality, whose discriminant is negative).
- For n₀=2r, ℓ≥r gives numerator ≤6r+10j−2−3ℓ≤3r+10j−2. If r=1, the independent H≥5j+32 from (4) makes the numerator nonpositive. If r≥2, the ratio (3r+10j−2)/(r+3j/2)² decreases in r at fixed j, so ≤(10j+4)/(2+3j/2)² with j≥3. This decreases in j for j≥3, giving ≤136/169<22/25. All these bounds apply to positive parts; a negative numerator needs no estimate.

The horizontal/vertical/linear-y caps are zero in exponent, and the large-degree tail is 12/22<22/25. Thus P_c≤22/25<R_s with a strict margin. The number of blocks is ≪Z^{13−12}; (2) yields
  n(b,c) ≪ X^ε Z^{1+2·113/109}=X^ε Z^{335/109}.       (9)
Since 335/109≈3.0734<5, this genuinely improves the prior fixed-k divisor cap K=Z⁵ (and is stronger than ST33's Z⁶). No new global pair endpoint is claimed. With the inherited positive full first-neighbour bound N₁≪BM=Z³³, the direct ordered pair contribution is at most
  X^ε Z^{33+335/109}=X^ε Z^{3932/109},
approximately Z^{36.0734}, leaving about 2.0734 powers of Z above the direct target Z³⁴. The gain is an actual fibre arithmetic-determinant mechanism, not merely an altered target number. The uniform pointwise expression (2) also applies on neighbouring boxes; by the finite-type/large-degree cap and strict inequalities at the benchmark, the strict improvement over K survives on an open neighbourhood of the benchmark logs. No all-box endpoint or global exponent propagation is inferred.

Two independent internal reviews (arithmetic-proof and geometry-proof audits) passed Sections 1–3, including the graph reconstruction, asymmetric basepoint, iterated height gain α−u, quotient transfer, and exact curve-type inequalities. This is a structural selected-fibre improvement under the inherited PR14 analytical chain; not externally peer reviewed or a global exponent claim.

## 4. Local-block near-label deletion, preserving genuine full pair weights

A useful stronger consequence of the same proof keeps each horizontal block separate: for every fixed actual (b,c) and interval of a values of width O(X^u) inside its dyad,
  n_block(b,c) ≪ X^{ε+R_s+max(R_s,P_c)}.               (10)
There is no X^{α−u} factor in this statement. Partition the physical a interval into fixed half-open blocks of width comparable to X^u. For any genuine first full neighbour, all genuine second labels with |a₂−a₁|≲X^u lie in O(1) of these blocks. The uniform (10), summed over first full neighbours using N₁≪X^ε BM, therefore proves the actual ordered distinct-pair bound, for all mutual gcds,
  L₂(|a₂−a₁|≲X^u) ≪ X^ε BM · X^{R_s+max(R_s,P_c)}.    (11)
Physical pair masks (including low gcd) can only reduce this positive bound. It uses the full equations at both neighbours, not the necessary weak difference or q-only relaxed graph, and is not a signed Fourier truncation.

In the cap Z units choose u=10, θ=4/5, p=3/2. The surface numerator is strictly negative: c_x u+(θ/2+1/3)J−(θ/2+1/6)D₀=−4/15. Hence R_s=0. Formula (3) now becomes
  P(G)=[64r+(11/2)j−7ℓ−2H]/(ℓ+3j/2)².               (12)
Here ℓ=i−r. We verify P_c≤169/176<1 by elementary inequalities, with u=10 and α−u=3 in (4)–(7).

For f=j:
- n₀<2r: H≥5j+20r+22; the numerator is ≤24r−44−(9/2)j−7ℓ≤(39/2)r−44. Positive values divided by 9r²/4 have supremum (39/2)²/(9·44)=169/176.
- n₀>2r: H≥5j+20r+10, ℓ≥r+1, so numerator ≤(25/2)r−27. Positive values require r≥3 and denominator ≥(5r/2+1)², giving ≤2/r≤2/3.
- n₀=2r: H≥5j+20r+min(17,3r), ℓ≥r, hence numerator ≤(25/2)r−2min(17,3r). For 2≤r≤5, ratio ≤26/(25r)≤13/25; for r≥6 use ≤2/r≤1/3. For r=1 use actual j≥2 and ℓ≥1 to get numerator at most 2 and denominator at least 16.

For f<j lower f to r and use j≥r+1:
- n₀<2r: H≥25r+22 gives numerator ≤14r+(11/2)j−44−7ℓ≤(39/2)j−58. Positive values divided by 9j²/4 have maximum (39/2)²/(9·58)<169/176.
- n₀>2r: H≥25r+10, ℓ≥r+1, so numerator ≤7r+(11/2)j−27≤(25/2)j−34 and denominator ≥(2+3j/2)². The ratio is <169/176 for j≥2, as follows by expanding the quadratic inequality (negative discriminant).
- n₀=2r: H≥25r+3, ℓ≥r gives numerator ≤7r+(11/2)j−6. If r=1, the independent H≥5j+32 from (4) makes the numerator nonpositive. For r≥2 the ratio (7r+(11/2)j−6)/(r+3j/2)² decreases in r at fixed j (derivative sign −7r−j/2+12<0). Set r=2, j≥3, and use the decreasing ratio ((11/2)j+8)/(2+3j/2)²; its value at j=3 is 98/169<169/176.

The separate linear-y and fixed-coordinate cap is zero, and the ordinary high-degree cap 10/22 is smaller. Thus (10) gives n_block≪X^ε Z^{169/176}. At the benchmark BM=Z³³ and the target is Z³⁴. Equation (11) proves
  L₂(|a₂−a₁|≲Z^{10}) ≪ X^ε Z^{33+169/176}
      = X^ε Z^{5977/176} ≪ X^ε Z^{34−7/176}.
This is a substantial true near-label deletion at the cap (previous positive short-slope scale Z³), not an optimization of the global target. All labels whose loss remains are separated by gaps beyond this scale; no cancellation in that far complement follows. The strict surface margin (−4/15), strict persistent and target margins, and finite-type/large-degree bound show that the same width u=10/99 in X logs closes the corresponding near-label sector on an open neighbourhood of the benchmark. On other dyadic boxes (10)–(11) give the exact scale-adaptive criterion to check; no all-box assertion is made here.

Independent internal hostile audit passed the local-block transfer and all six exact degree-type inequalities. This is a broad near-label deletion on the inherited PR14 analytical chain; far-label pairs remain open.

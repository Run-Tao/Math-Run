# Actual conic incidence family: all-composite Gram bound and first-anchor projection with the true inverse-square h window

2027-01-02. Independently cross-checked internal research note (Sections 1–5 passed a separate mathematical audit). Goal is C3-448 direct low-gcd actual pair target X^(2/3)/Q; no global proof obtained. This is a genuinely different approach to the *same necessary pair conic*, not an additional coordinate-equivalent full m anchor. It exploits its exact incidence geometry in the gap coordinates and the actual q=bc factor via the h-window on s=b+c.

## 1. Exact parameter and conic identities (all mutual gcds)

Use the actual full equation
 k_i a_i q=m_i(q+a_i s)+a_i+s, q=bc, s=b+c, h_i=a_i k_i-m_i, n_i=a_i m_i+1.
Dyads A,B,C,M, with A<=B<=C, Q=BC, M<Q, K=M/A and T=5A²M/Q, as in C3-448. Actual a_i coprime to q and (b,c)=1. For distinct a_i write
 r=gcd(a1,a2), a1=rα,a2=rβ, (α,β)=1,
 P=a1a2/r=rαβ, u=a2−a1=rv, t=rτ,
 κ=k2−k1.
Here t=(a1a2(m2−m1)+a1−a2)/q is the actual nonzero determinant, |t|<=T, r|t, and |κ|<<K. The full Codex24 necessary pair congruence q t≡−u mod a1a2r is equivalently
                 qτ≡−v (mod rP),                        (1)
where rP=a1a2. Exact conic necessity from eliminating m1,h1 is
 q | a1a2 t s² + [u(a1+a2)−a1²a2² κ]s + a1a2 u.
Because gcd(a1a2 s,q)=1, division is legitimate modulo q. If x=overline(a1)_q,y=overline(a2)_q and c0=sbar_q, it becomes
     C_{t,κ}: x²−y²+c0(x−y)+t s x y=κ mod q.             (2)
In particular x,y are units. Equation (2) is valid for all r; unlike actual reconstruction it does not need (r,s)=1. Multiplying by a1a2 and then dividing by the unit r mod q gives
 sτ−Pκ ≡ −v[(a1+a2) overline(a1a2)_q+sbar_q] mod q.      (3)
Thus for each fixed actual row q,s and pair a1,a2 the allowed gap coordinates lie on an exact affine modular LINE. Both (1) and (3) are necessary for an actual pair. We use their positive enlargement; never claim their arbitrary solutions represent actual original full lifts. All additional bounded masks may be retained when taking absolute values of the low-mode projection. The proof below does not use full pair reconstruction.

The integer L=sτ−Pκ=(a2 m1−a1 m2)/r on actual pairs. This explains why (3) is a genuine determinant, not a spurious independent variable. The line geometry is the new ingredient rather than the mere rewriting.

## 2. Complete curve-family Gram: squarefree q, actual physical factors

Fix a row q=bc,s=b+c, (b,c)=1 (thus s unit mod q). Consider integer parameters t∈I_T, κ∈I_K, intervals of lengths O(T), O(K) (either sign allowed), say T,K≳1 and diameters < q; the latter follows with fixed margins on relevant boxes, otherwise state as explicit hypothesis. Define matrix C with rows indexed by (t,κ) and columns by ordered (x,y)∈(Z/q)^××(Z/q)^×, with 0–1 entries 1_{(2)}. Column permutations x=a1bar,y=a2bar are exact. Complete additive Fourier in both columns is unitary (on all residues, extend by zero on nonunits); hence the same spectral estimate holds for complete Fourier transforms including the exact CRT factorization into the physical b- and c-moduli.

For prime p|q, identical parameter residues give identical curve, with at most 2p points since for each x the equation in y is quadratic with unit leading coefficient. If t≡t' mod p but κ≠κ' mod p there are no shared points. If t≠t', subtract equations: s(t−t') x y=κ−κ'. On the torus xy unit, so κ−κ' must be unit mod p. Put J=(κ−κ')/(s(t−t')) mod p. Then y=J/x and the common points correspond exactly to unit roots of
 F(X)=X^4+c0 X^3+(t s J−κ)X²−c0 J X−J².                (4)
This polynomial is monic of degree four with unit constant coefficient; hence at most four roots, including all singular curve parameters. No irreducibility of a conic is assumed and no generic Weil estimate used. For squarefree q, CRT therefore gives
 |C_{t,κ}∩C_{t',κ'}| ≪ X^ε gcd(q,t−t',κ−κ')             (5)
for two nonidentical integer parameter pairs, with the further *necessary* equality gcd(q,t−t')=gcd(q,κ−κ') in any nonempty intersection (derived from the exact product relation and sxy a unit); in particular if one difference is zero and the other is not, the intersection is empty since both diameters < q. The exact Gram entry is the actual nonnegative intersection count, not a bound on a guessed random model. For each row (t,κ), sum (5) over all distinct pairs. Since both differences are nonzero,
 Σ gcd(q,t−t',κ−κ')
 ≤ Σ_{d|q} d · #{0≠Δt∈I_T−t:d|Δt} · #{0≠Δκ∈I_K−κ:d|Δκ}
 ≪ TK Σ_{d|q} 1/d ≪ X^ε TK.
The counts of nonzero multiples use O(T/d), O(K/d), with no added 1. Thus the complete row Gram has maximum row sum ≪X^ε(q+TK). Schur's test gives, for arbitrary complex coefficients w_{t,κ},
 Σ_{x,y mod q} |Σ_{t,κ} w_{t,κ} 1_{C_{t,κ}}(x,y)|²
 ≪ X^ε(q+TK) Σ_{t,κ}|w_{t,κ}|².                        (6)
The dual inequality also holds; no independent choice of local physical factors occurs, because CRT uses common actual t,κ and q=bc. This is a signed two-parameter family estimate, not an absolute sum of individual complete trace bounds. At the cap X=Z^99, A=Z13,B=Z15,C=Z17,M=Z18,Q=Z32,K=Z5,T=Z12, TK=Z17≪q, near-orthogonality at the true complete diagonal q.

## 3. All prime powers, singular rows included

Let p^e||q. Put T0=t s, c0=sbar mod p^e, and D0=4+T0². The diagonal count of (2), even dropping the unit mask, is O((e+1)p^e) uniformly.

Proof: the gradient in x,y is (2x+T0 y+c0,T0 x−2y−c0). Its linear part A0=[[2,T0],[T0,−2]] satisfies A0²=D0 I. If p|D0, no gradient can vanish mod p: for odd p multiplication of the zero-gradient equations by A0 would give c0(T0−2,−T0−2)=0, impossible; for p=2, T0 even and both gradient entries are odd. Thus every mod-p solution is smooth, at most 2p solutions, each lifting to p^(e−1) solutions. If p∤D0, translate to the unique stationary center over Z_p using invertible A0. The equation becomes a nondegenerate integral homogeneous quadratic Q(X,Y)=constant. All solutions with (X,Y) not both divisible by p are smooth and number O(p^e); if both divisible by p, for e≥2 the constant must be divisible by p², and scaling by p leaves the same type at exponent e−2 with p² terminal-lift multiplicity. Iteration gives O((e+1)p^e). At exponent 1 the center contributes at most one extra solution; exponent 0 is trivial. The argument also covers p=2 when D0 is odd, since the gradient matrix is invertible, so the unique stationary center over Z_2 can be translated integrally and scaling a homogeneous quadratic by 2 squares the scale. This proves the claimed bound including singular κ.

For an off-diagonal pair on the unit torus, let v=min(e,v_p(t−t'),v_p(κ−κ')). If their truncated valuations are unequal, the intersection is empty, by the product identity. If both equal e use the diagonal bound. Otherwise v<e, put m=e−v≥1. Divide the difference by p^v to determine unit J=xy mod p^m. Reducing either conic mod p^m yields (4) with y=J/x. Each root x mod p^m determines y, and each pair lifts to at most p^(2v) residue pairs mod p^e (we deliberately discard the last two conditions on these lifts).

**Uniform multiple-root bound for (4).** At every odd prime, the mod-p quartic has no root of multiplicity four even over the algebraic closure of F_p: if F=(X−z)^4 then comparing c0=−4z and −c0 J=−4z³ forces J=−z², while the constant −J²=z⁴ forces 2z⁴=0, impossible since p odd and J a unit. At p=2, c0,J are odd, the only possible unit root mod 2 is 1. Writing B0=T0J−κ mod 2, the quartic at that root vanishes iff B0=0; then the polynomial mod 2 is (X+1)^2(X²+X+1) and the multiplicity is exactly two. Thus every unit root mod p has multiplicity at most three in all characteristics. For any integral lift to Z_p of the monic quartic, all four algebraic roots are integral over Z_p. Fix a residue class root mod p of multiplicity m0≤3. For x in this class, at most m0 of the four algebraic roots reduce to that class in the algebraic closure of the residue field, by reduction of the factorization. All other root distances have valuation zero. If F(x) is divisible by p^m, the sum of those at most m0 valuations is at least m, so one root z has v_p(x−z)≥m/m0≥m/3. For each such fixed algebraic root, the ultrametric inequality implies all integer x with this property lie in one residue class modulo p^ceil(m/3). Thus their number mod p^m is at most p^(m−ceil(m/3)), and summing the four algebraic roots gives O(p^(2m/3)). This argument uses only the extension of the p-adic valuation to a splitting field and reductions of integral roots; it does not assume simple Hensel lifting or squarefreeness. It remains valid for zero F(x) at an exact root. Consequently off-diagonal local intersections for v<e are
                  ≤4 p^(2v+2(e−v)/3)=4 p^(2e/3+4v/3).  (7)
When e=1 and v=0 use the stronger exact ≤4 bound. When v=e use O((e+1)p^e), bounded by the same power expression with a divisor factor. Let q_bad=product_{p^e||q,e≥2}p^e (entire powerful part, with q_bad=1 if squarefree). CRT and (7) give away from identical integer parameters
 |C_{t,κ}∩C_{t',κ'}|≪X^ε q_bad^(2/3) gcd(q,t−t',κ−κ')^(4/3).
Again one zero difference but not both gives no intersection if parameter diameters <q. The same no-plus-one divisibility count gives
 Σ_{(t',κ')≠(t,κ)} gcd(q,Δt,Δκ)^(4/3)
 ≪ TK Σ_{d|q}d^(-2/3)≪X^ε TK.
Together with diagonal O(X^ε q), this proves for every actual q=bc, not assuming squarefree:
 Σ_{x,y} |Σ w_{t,κ} 1_C(x,y)|²
 ≪ X^ε(q+q_bad^(2/3)TK) Σ|w|².                         (8)
At the cap, q_bad≤Z^(45/2) is enough for the q-diagonal since TK=Z17. This is merely a statement on the complete norm, not a new direct endpoint; no assumption that all q satisfy this cutoff.

## 4. Actual line occupancy couples the first-anchor projection: all-r positive deletion

Keep actual q,s,a1,a2 and (3). If the line family has one solution (τ0,κ0), every other solution satisfies
 s(τ−τ0)−P(κ−κ0)=q j, |j|≪(s T/r+P K)/q≪AM/(rQ).
For each such *integer* j, difference coordinates lie on an affine arithmetic progression of direction (P/g,s/g), g=gcd(P,s). Number in the full gap rectangle is
 ≪1+min((T/r)g/P,K g/s)≪1+(M/Q)g.
Hence the total line occupancy, uniformly including all singular q, is
 L_line(a1,a2;q,s,r)≪(1+AM/(rQ))(1+(M/Q)gcd(P,s)).       (9)
If AM/(rQ) is sufficiently small and (M/Q)g also sufficiently small, this proves true injectivity (at most one (τ,κ) per label pair) by the same difference argument. For general constants (9) suffices.

Expand only the first exact congruence (1): 
 1_{qτ+v≡0 mod rP}=(rP)^-1 Σ_{m mod rP} e_{rP}(m(qτ+v)).
For reduced denominators d=(rP)/gcd(m,rP)≤D, the normalized absolute coefficient mass is ≤(rP)^-1 Σ_{d|rP,d≤D} φ(d). Insert the conic line indicator BEFORE absolute values. Any additional bounded masks only reduce this bound. No second independent anchor is introduced.

Write d'=d/gcd(d,r²). Then d|rP=r²αβ iff d'|αβ. For fixed r,d, by divisor splits and positivity of the label multiples,
 # {(a1,a2): gcd=r, a_i~A, d|a1a2} ≪X^ε A²/(r²d').
The weighted sum with gcd(P,s)=gcd(rαβ,s) is
 ≪X^ε [A²/(r²d')] gcd(r,s) gcd(d',s).                  (10)
Indeed gcd(P,s)≤gcd(r,s)gcd(αβ,s); expand gcd(αβ,s)=Σ_{e|s,e|αβ}φ(e), and count with lcm(d',e)|αβ. This gives Σ_{e|s} φ(e)gcd(d',e)/e≪X^ε gcd(d',s). All excluded divisibility configurations cost zero and there is no extraneous +1 for multiples.

Since φ(d)/(rP)≪d/A², take (9), sum (10) and the unweighted bound. The identity
 gcd(d,r²) gcd(d',s)=gcd(d,r²s)
holds prime by prime (exponents min(v_p(d),2v_p(r))+min(max(0,v_p(d)−2v_p(r)),v_p(s))). For every N of polynomial height, Σ_{d≤D}gcd(d,N)≪X^ε D by divisor expansion and floor counting, with no +1. Thus per fixed row and r the absolute mass of this low reduced-denominator projection is
 ≪X^ε (D/r²)(1+AM/(rQ))[1+(M/Q)gcd(r,s)].
On r~R, Σ1/r²≪1/R and Σ gcd(r,s)/r²≪X^ε/R by the same divisor count of nonzero multiples in a dyad. Sum all O(Q) actual physical rows, obtaining
            low mass ≪X^ε (D/R)(Q+AM/R).                 (11)
This is a new projection on the first determinant congruence in the exact conic chart, not the low q-conductor or low joint-m projection. It includes the zero mode and meets the direct target X^(2/3)/Q for D≲X^(2/3)R/[Q(Q+AM/R)] (at maximal-G cap D≲Z²R). These estimates apply on the actual low-GCD masks and also the enlarged physical conic sample. The high first-congruence additive frequencies remain signed and open. The crucial saving in (11) compared with charging TK per pair is the exact line occupancy (9), not an independence assumption.

## 5. Actual q=bc supplies a two-dimensional h-window improvement in the low projection

This is further genuine use of both physical factors, not a new CRT coordinate equivalence. It improves (11) using the exact short h_i= a_i k_i−m_i, which are determined modulo s by the inverse square of b:
 q h_i ≡a_i mod s, q=bc≡−b² mod s ⇒ h_i≡−a_i overline(b²)_s mod s.
Set H~AM/B (a sufficiently large fixed multiple covers all actual h_i in the stated dyads). Work in the range H≳A, H≲C, T/R≳1 (otherwise no actual nonzero t/r in the corresponding dyad or use a bounded enlargement). These conditions include the cap. Assume only the actual individual mask gcd(a_i,s)≤S0, with S0=X^(1/39) on the inherited live domain. Then (9) on the retained labels gives the uniform factor
    \mathcal L=(1+AM/(RQ))(1+(M/Q) S0²).
The actual h-window mask is independent of τ,κ. Extract \mathcal L before discarding the individual gcd and a-coprime-b,c masks in the following positive majorization; never discard (b,s)=1. A smooth nonnegative fixed compact weight w≥1 on a fixed interval covering h_i/H, periodized as
 W_s(z)=Σ_{j∈Z}w((z+js)/H)=(H/s) Σ_{n∈Z} hat w(nH/s)e_s(nz),
majorizes the presence of each actual h_i. All relevant |h_i|≤O(H), and H≲C∼s gives bounded overlaps. Write W0=max(1,C/H). Uniform absolute Fourier coefficients have sum O(1), and restrict |n|≤W0 X^η for arbitrarily small η>0 at negligible cost since all heights polynomial.

We use the following complete inverse-square bound, available as the explicitly named input PR13 Theorem 2.2 (as in the manuscript HB high-frequency argument):
 for any s, integers n and l,
 |Σ_{b mod s}^* e_s(n bar b²+l b)| ≪_ε X^ε sqrt(s gcd(n,s)).
Completion of the physical b interval at fixed s costs only logarithms (B≤s, at most boundedly many intervals from the dyads). This is the sole additional analytic input in this subsection. No arbitrary incomplete square-root estimate is assumed.

Multiply the two W_s(-a_i overline(b²)) and expand. For the combined zero frequency n1 a1+n2 a2≡0 mod s, the coefficient sum is exactly the positive mass s^-1 Σ_{z mod s} W_s(a1 z) W_s(a2 z), by Fourier inversion. We claim it is ≪(H/s)^2 uniformly for the stated occupied dyads. Put g0=gcd(r,s), a_i=rα_i. Every pair of represented integers h_i in the O(H) support is divisible by g0 and satisfies α2 h1−α1 h2≡0 mod s. Write h_i=g0 h_i'. Each integer equation α2 h1'−α1 h2'= (s/g0)j has |j|≪A H/(r s)~T/r, and #solutions in the box O(1+H r/(A g0)) by the primitive direction (α1,α2). At most g0 values of z mod s give a particular pair since g0 is the common gcd of a1,a2,s. Since T/r≳1 and H≥A and g0≤r,
 #z, including boundedly many possible h lifts, ≪g0(1+T/r)(1+Hr/(Ag0))≪H²/s.
Dividing by s proves the mass claim. This uses exact joint geometry even though the two h masks have a common multiplier; it is not a product equidistribution assumption.

For nonzero combined frequency N=n1a1+n2a2 nonzero mod s, complete the actual inverse-square in b to get ≪X^ε √s√gcd(N,s), and expand the sqrt gcd by Σ_{e|s,e|N}√e. Now sum over s∼C and label pairs with d|a1a2, as needed by the low Fourier projection. Fix r,d, put d'=d/gcd(d,r²) and split d'=d1 d2 with d_i|α_i (at most divisor-many, disjoint prime parts since (α1,α2)=1). Write α1=d1 x, α2=d2 y; x,y have lengths O(A/(r d1)), O(A/(r d2)), respectively. If both n_i≠0, fix the shorter variable, say d1≥d2. The congruence e|r(n1 d1 x+n2 d2 y) gives at most
 ≪ A²/(r² d') · gcd(e,n2 r d2)/e + A/(r max(d1,d2))      (12)
solutions. Indeed the y progression period is e/gcd(e,n2 r d2), and the x count needs no additive 1. If either n_i=0 (but not both), then the nonzero term forces a divisibility of x or y alone, so only the first type of term of (12) is needed, using the corresponding nonzero coefficient; no additive 1 in count of positive multiples. Thus the factor N0 in the first term is nonzero and polynomial height.

For the actual nonzero combined frequency, N≠0 implies e≤|N|≪A W0 X^η; always e≤2C. We may enlarge the label sets to include N=0 only after imposing this bound on e (the exact zero-mod-s term was handled separately). Sum s∼C first in the positive majorant; each e has O(C/e) multiples and √s≪√C. For the first term of (12),
 Σ_{s∼C}√s Σ_{e|s}√e · gcd(e,N0)/e
 ≪ C^(3/2) Σ_{e≥1}gcd(e,N0)/e^(3/2)
 ≪ X^ε C^(3/2),
by divisor expansion of gcd and the convergent sum (N0≠0). For the additive term, use the retained e cutoff to obtain
 Σ_{s∼C}√s Σ_{e|s,e≲min(C,A W0 X^η)}√e
 ≪ C^(3/2) sqrt(min(C,A W0 X^η)).
The preceding estimates are uniform for each Fourier n1,n2; summing their absolute coefficient product costs O(1), using the s-uniform Schwartz envelope and absorbing X^η into X^ε.

The low-mode coefficient φ(d)/(rP)≤O(d/A²) is the same as in §4. For the zero-combined-frequency main use #b=O(B), (H/C)^2 and Σ pairs bound A²/(r²d'). For the progression part of the nonzero frequency use the first term in (12). Their d sum uses Σ_{d≤D} d/d'≪X^ε D, then r~R gives 1/R. For the additive term use
 d/max(d1,d2) ≤sqrt(d gcd(d,r²)),
 Σ_{d≤D}sqrt(d gcd(d,r²))≪X^ε D^(3/2),
the latter follows by bounding sqrt d by sqrt D and divisor expansion of sqrt gcd. Summing r~R of 1/r costs O(1). Restoring \mathcal L from exact conic line occupancy, we obtain the following actual low first-congruence projection, not a bound for its dense complement:
 \boxed{ {\cal P}_{low}(R,D)\ll_\epsilon X^\epsilon {\cal L}
  [ (D/R) Q(H/C)^2 + (D/R) C^{3/2}
       + C^{3/2} sqrt(min(C,A W0))\, D^{3/2}/A ]. }        (13)
Here the true h windows are kept independently of t,κ; there is no assumption that b or c is prime. Individual gcd masks and positivity were used before dropping them to the enlarged positive h counts. Other physical masks on t,κ may be retained in the projection's absolute upper bound; the line count bounds the cardinality of every such subset.

**At the maximal-G box** X=Z^99, A=Z13,B=Z15,C=Z17,M=Z18,Q=Z32,K=Z5,T=Z12, H=Z16,W0=Z1 and R≤G=Z5. The actual S0=X^(1/39) has square Z^(66/13)≪Q/M, and AM/(RQ)≪1, so \mathcal L=O(1). Choose D≲Z^4 R. The three terms of (13) are bounded by Z34, Z^(59/2), and Z^(51/2)R^(3/2)≤Z33, respectively. Thus the entire first-anchor reduced-denominator band D≲Z^4R meets the new direct pair target Z34, improving the elementary line-only D≤Z²R from (11). This is a new actual q=bc factor averaging coupled to the conic occupancy mechanism, not merely numerical optimization. It neither proves a global signed endpoint nor assumes the same h distribution for independently varying centers.

## 6. Exact remaining signed obstruction / proposed next transfer

For each q,s the combined conic first-mask count can be written in actual residues as
 Σ_{t,κ}\sum_{a1,a2} M_t(a1,a2) C_{t,κ}(a1bar,a2bar),
where M_t is the exact first-difference congruence (1) plus original a labels, all necessary masks, and optionally exact h windows; we may sum all bounded κ or keep additional actual restrictions. The count is positive. A direct Fourier expansion of (1) at high reduced denominators remains signed after deletion of §§4–5. The Gram estimate (8) genuinely controls sums over arbitrary signed parameter coefficients against a **common** function of the inverse labels. But the first mask M_t varies with t and cannot simply be viewed as an independent common function: for fixed a1,a2 within a given gcd class, the congruence qτ≡−v mod a1a2 chooses at most one τ in the actual length T/r≪a1a2. Thus its t-specific columns are disjoint, a highly nontrivial graph projection. On the cap good h-window sector the conic line map also has at most one gap label tuple per a pair, by (9) with strict small inequalities. The remaining count is the coincidence of these two deterministic graph maps, not an arbitrary complete-conic norm.

For example the Gram bound by itself yields only a nuclear-norm upper estimate for arbitrary t-specific vectors: after summing κ, the operator norm is O_eps(sqrt(K[q+q_bad^(2/3)TK])). Its contraction with the exact disjoint mask matrix is bounded by that factor times Σ_t sqrt(#mask_t) (trace/operator-nuclear inequality), which is much larger than the full unweighted difference count at the cap. Hence an additional cross-arithmetic estimate is genuinely needed. In the Fourier expansion of the first constraint, coefficients group by m/d with d|a1a2 and exact phase e_d(mv), while the t modulation is e_d(m q τ). The exact divisibility d|r²αβ was used to prove (11),(13), but the dense high-d phase does not admit a free common-weight assumption. Seeking a joint bound on that specific coefficient-family contraction is the next task.

No high-d cancellation, no claim of generic actual pair sparsity, and no full endpoint. An independent internal audit checked (2)–(13), including the prime-power multiple-root count, the off-diagonal row sum, line occupancy, and the composite-s inverse-square completion. The scope is only the stated low projection and common-vector Gram bound; no external peer review is claimed. 


## 7. Exact common-vector factorization of the t-specific first mask, and short offset projector with a genuine first vertex

### 7.1 Weighted-row Gram does not require the row weights to separate.

For any family of pointwise weights \(\omega_{t,\kappa}(x,y)\) with absolute values at most 1, the weighted curve-row matrix has Gram entries bounded in modulus by the same intersection counts in §§2–3. Indeed its row inner product is a sum over the intersection of the two original supports with terms of modulus at most one. This applies to its diagonal and arbitrary masks/zero extensions just as to the off-diagonal. Consequently (8) with identical norm upper bound holds for these weighted rows. Only the *outside* vector against which the operator is contracted must be common across t,κ. No smoothness of the artificial row weights is needed for this Gram argument; do not extrapolate that fact to unrelated stationary phase estimates.

The first exact congruence (1) can in fact be expressed with a common outside-vector for each integer frequency, without Fourier families grouped by variable denominator. Put \(N_*=rP=a_1a_2\), let \(\nu=mq\bmod N_*\) in the exact first Fourier expansion. Because \((q,N_*)=1\), this is a bijection including zero and preserving \(N_*/(\nu,N_*)=N_*/(m,N_*)\). Reciprocity gives the exact identity
\[
 e_{N_*}(m(q\tau+v))=
 e(\nu\tau/N_*)\,
 e_q(-\nu\,\bar r_q(x-y))\,
 e(\nu v/(qN_*)).                                       \tag{14}
\]
Indeed \(m\equiv\nu\bar q_{N_*}\), and
\(\bar q_{N_*}/N_*\equiv-\bar N_{*,q}/q+1/(qN_*)\), while \(v\bar N_{*,q}=\bar r_q(x-y)\). All bars are invertible because the original a labels are units modulo q. Choose \(\nu\) as least nonnegative residue; include exact indicator \(0\le\nu<N_*(a)\), and the actual high reduced-denominator condition \(N_*/(\nu,N_*)>D\) in the outside common vector. The only t-dependent exponential is \(e(\nu\tau/N_*)\), placed into the conic row as above (t=rτ). The normalized outside coefficients have size \(1/N_*\asymp A^{-2}\); the h mask, a supports, gcd masks and any t-independent actual factor/center masks may all be included. For variable t,κ masks the weighted row stays bounded and the same Gram proof applies.

Since \(rP=a_1a_2\ll A^2\), the full integer range has O(A²) frequencies; for fixed r, outside vector norm \( \ll A^{-2}(A/r)=1/(Ar)\) by the two positive label lengths. Consequently summing the signed high first projection for this actual row and fixed r costs
\[
 \ll_\epsilon X^\epsilon \frac A r
 \sqrt{(q+q_{\rm bad}^{2/3}TK/r)(TK/r)} .                  \tag{15}
\]
This uses the actual arbitrary bounded t-dependent row weights without assuming separability, and no additional nuclear-norm factor \(\sqrt{T/r}\). It is not competitive by itself at the hard box: q~Z32, T=Z12,K=Z5,A=Z13 and small q_bad yield Z^(75/2)r^(-3/2) per row, whereas the total unweighted necessary difference count averaged over the row at r=1 is only about Z12. Thus the norm alone is nowhere near the endpoint; a true joint signed ν-average is essential rather than summing (15) in absolute value.

### 7.2 The exact inverse-gap broad support is a common mask.

A compatible first congruence means \(q\tau+v=N_* d\) for an integer \(d=m_2-m_1\) divided by r. Modulo q,
\[
 d\equiv\bar N_{*,q}v=\bar r_q(x-y),\quad |d|\ll M/r.     \tag{16}
\]
On M<q, for a fixed compact positive pair-m dyad actual |m2−m1|<M (up to a harmless fixed enlargement), one may include all integer lifts in |d|≲M/r; their multiplicity is bounded by a fixed constant. On a stricter range M/r<q/2 use the centered unique residue directly. This is a static common inverse-gap window on a labels independent of τ,κ, hence may be included *before* the first Fourier split. It is exactly satisfied by every actual pair. Given a lift d, the possible first-constraint τ must be \(\tau_0=(N_*d-v)/q\) (integer); the range T/r≲A²M/(rQ) then automatically holds up to fixed constants. This is the same necessary difference-set parameterization, not an independent density restriction. Summed over actual rows its support at fixed r, counting the bounded lift multiplicity, is \(\ll_\epsilon X^\epsilon A^2M/r^3\) by the proved full difference count. If \(D_{q,s,r}\) is the support size at fixed row, (15) improves its factor \(A/r\) to \(\sqrt{D_{q,s,r}}\), since the outside vector norm is \(\ll A^{-2}\sqrt{D_{q,s,r}}\). The ordinary h-window mask is also static and can further decrease it. These structural reductions do not solve the high projection numerically.

### 7.3 Exact matching by a genuine first anchor in the small individual-gcd sector.

New genuine step: keep a full actual first vertex \((a_1,m_1,k_1)\) in the row. For every other a2 retained by (16), use its *actual* lift \(d\) in the common inverse-gap window, and put
\[
 m_2=m_1+r d,\quad h_2=((a_2m_2+1)s+a_2)/q,\quad
 k_2^*=(h_2+m_2)/a_2,\quad
 \kappa^*=k_2^*-k_1 .
\]
The integer q-only lift is exact: \(m_2\equiv-\bar a_2-\bar s\bmod q\) by (16) and the first actual m congruence. Thus h2 is an integer. Require the original relevant m2 interval, and all a2 physical masks independent of t,κ. Then |h2|≪AM/B, |κ*|≪K, both genuine scale bounds (no assumption k2* integral). The first h1 is genuine as well. Set \(L'=\beta m_1-\alpha m_2\) and \(\tau_0=(N_*d-v)/q\). Integer identities give
\[
 s\tau_0=\alpha h_2-\beta h_1,\quad
 P\kappa^*=s\tau_0-L',\quad
 L'\equiv -v[(a_1+a_2)\overline{a_1a_2}_q+\bar s_q]\pmod q.
\]
For every conic hit \((\tau,\kappa)\) in the original gap ranges we therefore have
\[
 s(\tau-\tau_0)-P(\kappa-\kappa^*)\equiv0\pmod q.
\]
Assume the genuine size margin \(AM/(rQ)\ll1\) with sufficiently small fixed constant compared to the chosen interval enlargements (or by a fixed power), so absolute size of the left side is <q. We obtain the INTEGER equality
\[
              s(\tau-\tau_0)=P(\kappa-\kappa^*).         \tag{17}
\]
Since k1 is integer, \(P\kappa^*=\alpha(h_2+m_2)-Pk_1\) is an integer divisible by α. Hence \(s(\tau-\tau_0)\) is divisible by α. Put \(g=\gcd(\alpha,s)\). The only possible discrepancy is
\[
 \ J=\frac{g(\tau-\tau_0)}{\alpha}\in\mathbb Z,\qquad
 |J|\ll Tg/A\asymp (AM/Q)g.                             \tag{18}
\]
If \((AM/Q)g\ll1\) with the corresponding fixed constant/power, the only possibility is J=0, so τ=τ0 and κ=κ*. In particular k2*=k1+κ is integer; the actual second full equation follows by definition of h2,k2*, and positivity/boxes may be retained. Conversely every actual pair satisfies the static windows/first anchor/conic relation with its actual τ,κ. Thus on this sector the actual full ordered pair count is exactly the conic-family count against the COMMON outside vector of actual first anchors, static inverse-gap lift, and second positive m/size/gcd masks. No t-specific first constraint or first Fourier expansion is required. At cap AM/Q=Z^-1, the regime includes all first normalized gcd g≪Z^{1-\eta}; this does not cover the entire individual gcd mask.

Even outside that small g subcase (but keeping archimedean equality (17)), the remaining first-congruence projector can be applied on the short integer J, not τ or the variable denominator N_*. In a dyad g~G0 choose one integer \(L_J> 2C T G_0/A+1\), with C the fixed support constant. Then on all conic hits
\[
 1_{\tau=\tau_0}=L_J^{-1}\sum_{m\bmod L_J}e(m J/L_J)
 =L_J^{-1}\sum_m e\bigl(-m g\tau_0/(L_J\alpha)\bigr)
                  e\bigl(m g\tau/(L_J\alpha)\bigr).
\]
The first factor is a common outside coefficient and the second a unit conic row weight, so weighted Gram applies with coefficient l1 EXACTLY ONE, no loss for the number of modes. This yields a deterministic common-vector coupling even for larger g in the archimedean line regime, rather than naively paying a nuclear norm or sqrt(T) due to varying masks. When AM/(rQ) not small, retain the integer multiple qℓ in (17), giving ℓ bound O(AM/(rQ)); the simple J=0 equivalence then does not hold without including ℓ. We explicitly restrict the present mechanism to the stated margin. It is a structural reformulation, not the needed final mean.

Concrete numerical limitation: even if the static one-full anchor+gap mask support is bounded by the proved positive one-full cap BM sqrt(T) at the maximal-G box (Z39, or smaller on selected gaps), applying only the complete weighted Gram to it and Cauchy in q remains vastly larger than Z34. The benefit is removal of the t-dependent mask from the signed family, not an automatic endpoint estimate. To finish still need actual signed q,s average or genuinely sharper Gram projection to the static first-anchor/gap coefficient vector. No illegitimate use of arbitrary independent first-anchor or inverse-gap weights.


Independent internal review passed Section 7, including exact reciprocity, first-anchor reconstruction and short-offset projector. No full signed estimate follows.


## 8. Large normalized gcd: positive deletion and a constrained primitive slope count (reviewed restricted result)

The individual large gcd can sometimes be removed before the direct pair transfer, rather than counting all its pairs. Arithmetic gave the following elementary bound, which we can prove internally here. Let \(d=\gcd(a,s)\ge D\) for an actual tuple. Since \(q h=s(am+1)+a\) with q a unit modulo d, d divides h; since \(m+h=ak\), d divides m too. Thus fixing \(m'=m/d,\ h'=h/d\) has O(MH/d²) choices (H=AM/B covers actual positive h). Then \(a' k=m'+h'\) where \(a'=a/d\), so positive divisor recovery gives divisor-many a,k; the original m,h are fixed. Finally
\[
 (h b-n)(h c-n)=n^2+a h,\qquad n=am+1
\]
is exact, has nonzero positive right side, and each factor pair recovers b,c. Hence summing d≥D (positive multiples with no endpoint +1) yields
\[
 N_{\gcd(a,s)\ge D}\ll_\epsilon X^\epsilon \frac{A M^2}{BD}. \tag{19}
\]
With \(D=c Q/(AM)\) for a sufficiently small fixed c from the support constants in (17)–(18) (or a similarly reduced power-margin threshold), this is \(X^\epsilon A^2 M^3/(B Q)\). At the maximal-G cap this equals Z33, the individual endpoint \(X^{1/3}\). Thus **all larger normalized individual gcds** \(g=\gcd(a/r,s)\ge D\) can be paid for by (19) on that benchmark before the light-fibre pair transfer. On the remaining graph, every orientation has the small gcd needed for automatic matching in §7.3, and AM/Q=Z^-1 gives the archimedean integer equality. This resolves the large-gcd issue **at that specific box** and on adjacent boxes satisfying \(A^2M^3/(BQ)\ll X^{1/3}\); it is not a uniform global implication of the live-box caps. For example on the arch boundary \(x=.1,y=2/15,z=1/6,w=.2\), objective \(2x+3w-2y-z=11/30>1/3\). In remaining arch-margin boxes with larger individual gcd, the short-J projector remains exact and has coefficient l1 one; no free positive deletion asserted.

A separate all-r positive enlarged row estimate strengthens the high-second-gcd sector if needed, using the actual primitive first-anchor slope of Arithmetic's note 2027-01-02-primitive-dirichlet-short-slope-divisor-recovery.md (reviewed source exact identities). Fix a genuine first full vertex and label-gap dyad \(U\), first label \(a_1=\alpha_0\). Use their convention \(r\mid\alpha_0,\ R=\alpha_0/r,\ P_0=a_2/r,\ (R,P_0)=1,\) primitive difference content \(c_*=g_1=\gcd(t/r,m_2-m_1)\), primitive numerator \(e\) and \(v=(P_0-R)/c_*\). The first exact lift satisfies
 \(q x'-\alpha_0 z'=1,\ z'=m_1+\ell_s,\ \ell_s=(q y+1)/s,\ y=\bar b^2_s\).
Arithmetic's identity
 \(c_*q e+R z'=P_0(m_2+\ell_s)\)
holds exactly on the positive one-full first-anchor enlargement (q-only second \(m_2\), bounded |m2|), independently of full k2. This is its reviewed starting point, not a fresh assumption of independent e,v.

Now fix \(g_2\mid P_0,s\) (e.g. \(g_2=(P_0,s)\)) and retain \(g_2\mid m_2\). This last condition holds for actual second full tuples, because \(m_2q+s\equiv0\bmod a_2\). It even holds for any shifted conic hit in §7.3 under exact equality (17) when the first anchor is full: the normalized α,β are coprime, \(g=\gcd(\alpha,s)\) is coprime to \(g_2=\gcd(\beta,s)\); from (17) and (18), \(a_2(\kappa-\kappa^*)=(s/g)J\) divisible by g2, since g2 divides s/g. Therefore \(h_2+m_2\equiv0\bmod g_2\), and \(h_2\equiv a_2\bar q_s\bmod s\) already gives \(g_2\mid h_2\). This explains why imposing the m2-divisibility also preserves the relevant true conic enlargement. We require \(\alpha_0,m_1,k_1\) actual throughout.

Choose a single constrained Dirichlet rational \(k_h/h\) for this fixed first vertex, gap U, and g2, with
\[
 q k_h\equiv h\ell_s\pmod{g_2^2},\quad
 1\le h\lesssim H_D,\quad
 |h x'/\alpha_0-k_h|\ll g_2^2/H_D,\quad
 H_D=\max(1,g_2\sqrt{A U/T}).
\]
To construct it, take \(c=\ell_s\bar q_{g_2^2}\bmod g_2^2\) (q coprime to g2), apply Dirichlet to the real number \((x'/\alpha_0-c)/g_2^2\), and set \(k_h=c h+g_2^2 j_h\). Neither primitivity of (h,k_h) nor uniformity of c across rows is assumed or required. Require the explicit margin \(H_D<q/O(1)\), true throughout the cap (U≤A, g2≤A and inherited individual gcd cap suffice there).

Put \(\zeta=h e-k_h v\), \(Z_1=c_*\zeta\), and \(W_0=h z'-q k_h\). The exact primitive slope relation \(\tau_0=\alpha_0 e-v x'\) with \(|c_*\tau_0|\lesssim T/r,\ |c_* v|\lesssim U/r\) gives
\[
 |Z_1|\ll r^{-1}\left(g_2\sqrt{UT/A}+T/A\right).
\]
This also covers H_D=1, since then U g2²≤T/A. Arithmetic's exact linear identity gives
\[
 q Z_1+R W_0=P_0[h(m_2+\ell_s)-q k_h].                 \tag{20}
\]
Because \(g_2\mid P_0,m_2\) and \(h\ell_s-q k_h\equiv0\bmod g_2^2\), the right side is divisible by g2². Therefore the **product** \(Z_1=c_*\zeta\) lies in a single residue class mod g2² independent of c_*. This is precisely why the additive 1 in the interval count is paid only once, NOT for each primitive content. Number of products \(Z_1\) (including zero) is
\[
 \ll 1+\frac{\sqrt{UT/A}}{r g_2}+\frac{T}{A r g_2^2}.
\]
For every compatible product, the integer \(qZ_1+R W_0\) is nonzero: otherwise \(h(m_2+\ell_s)=q k_h\), but \(m_2+\ell_s\equiv-\bar a_{2,q}\) is a unit, forcing \(q\mid h\), impossible. Hence \(P_0\) is a divisor of a fixed nonzero integer for each such product, giving divisor-many a2, each with at most boundedly many q-only lifts in the fixed positive interval M<q. This argument also handles Z1=0 without any count of c_* (we count recovered a2, not an artificial multiplicity of primitive representations; for actual lift all labels are deterministic). No division into spurious integer t bins occurs. Summing r|a1 and g2|s with g2≥D costs only divisor factors, and yields
\[
 \#\{\text{second rows per genuine first, gap }U,\ g_2\ge D\}
 \ll_\epsilon X^\epsilon[1+\sqrt{UT/A}/D+(T/A)/D^2].     \tag{21}
\]
Multiplying by total first mass BM, or by (19) if first also has gcd≥D1, gives a new positive large-second-gcd estimate. In general it remains sectional; at cap D=Z1, U~A, (21)×BM gives Z38, still above direct pair target Z34, whereas (19) already removes the *individual* high gcd tuples there at the desired individual endpoint. The value of (21) is the actual constrained modulus \(g_2^2\) and the exact PRODUCT \(Z_1\) combining content and short numerator before counting, not an arbitrary independent first-anchor projection. No claim of a signed high-conductor estimate from it.


Independent internal audit passed (19)–(21), including exact constrained approximation and individual-deletion vs pair-count scope. No high signed mean or all-box endpoint asserted.


## 9. Cross-physical-row resultant Gram; fixed genuine first label removes shared-root exceptions

This uses the actual factorization q=bc in a different direction from the complete within-row Gram. Fix nonzero integer t and κ (short gap selection can retain κ≠0, and t≠0 actual), and the positive dyads \(a_i\asymp A\), \(M<Q\) with \(T\ll A^2\). For each distinct ordered pair \(a=(a_1,a_2)\), put \(u=a_2-a_1\ne0, P_*=a_1a_2\), and define the actual conic integer polynomial
\[
 {\cal P}_a(S)=P_*t S^2+\{u(a_1+a_2)-P_*^2\kappa\}S+P_*u.
\]
Every true row \(q=bc,s=b+c\) satisfies \(q\mid {\cal P}_a(s)\). If another pair \(a'\) has \(\gcd_{\mathbb Q[S]}({\cal P}_a,{\cal P}_{a'})=1\), their integer resultant \({\cal R}\ne0\) has polynomial height (bounded degree, polynomial coefficients). The Sylvester adjugate gives an integer linear polynomial combination equal to R. Consequently any common true row satisfies \(q\mid{\cal R}\). Factoring q=bc recovers at most divisor-many true rows. Thus the actual cross-row incidence matrix, with rows physical pairs (b,c) and columns label pairs at fixed t,κ, has off-diagonal Gram entries \(\ll_\epsilon X^\epsilon\) whenever the two conics are coprime. Arbitrary bounded pointwise weights preserve these absolute cross-row Gram bounds, by summing over actual common row support.

For **a fixed first label** \(a_1=a_0\), distinct second labels \(\beta,\beta'\) both in the A dyad, and κ≠0, the two polynomials in S are coprime over Q for all sufficiently power-large A, uniformly \(|t|\ll A^2\). No nonsingular prime or generic resultant assumption is needed. To see this, divide by \(P_*=a_0\beta\) over Q to obtain
\[
 F_\beta(S)=t S^2+[(1/a_0-\kappa a_0)\beta-a_0/\beta]S+\beta-a_0.
\]
Suppose \(S_0\) were a common complex root of F_beta and F_beta'. It is not zero since \(\beta,\beta'\ne a_0\). Multiplication by β shows β and β' are distinct roots of the same quadratic in the label variable X,
\[
 [1+S_0(1/a_0-\kappa a_0)]X^2+(tS_0^2-a_0)X-a_0 S_0=0.
\]
Its quadratic coefficient cannot vanish: otherwise a nonzero constant and a linear polynomial cannot have two distinct roots (if both linear and constant coefficients vanish this would force S0=0). Product of roots gives
\[
 S_0=-\frac{\beta\beta'}{a_0+(1/a_0-\kappa a_0)\beta\beta'}.
\]
The denominator is nonzero and of size \(\asymp|\kappa| A^3\), because |\kappa|≥1 and β,β',a0 comparable positive labels; the minor terms \(a_0+\beta\beta'/a_0\) are O(A). Hence S0 is real with \(|S_0|\ll 1/(|\kappa|A)\). The sum of the two roots gives
\[
 t S_0^2-a_0= a_0 S_0(\beta+\beta')/(\beta\beta').
\]
But \(|tS_0^2|\ll1/\kappa^2=O(1)\), whereas the right side is \(O(1/(|\kappa| A))\) and a0~A. This is impossible for large A. Thus no shared root even over the algebraic closure, and the resultant is nonzero.

For a fixed column (a0,β), #actual physical rows ≤X^ε C: for each integer s~C with \({\cal P}_a(s)\ne0\), q and its positive physical factors b,c have divisor-many choices; if the polynomial vanishes as an integer there are at most two such s, for each of which b has O(B) choices. Since B≤C this is absorbed. Hence the cross-row operator on second labels at fixed first a0,t,κ, with arbitrary bounded row weights including true h/m2 masks, satisfies
\[
 \sum_{b,c}\left|\sum_{\beta\asymp A} z_\beta\,w_{b,c,\beta}\,
            1_{bc\mid{\cal P}_{(a_0,\beta)}(b+c)}\right|^2
 \ll_\epsilon X^\epsilon(C+A)\sum_\beta |z_\beta|^2
 \ll_\epsilon X^\epsilon C\sum_\beta |z_\beta|^2.        \tag{22}
\]
Here each physical row is counted once, or up to bounded multiplicity by dyadic cutoffs; all coprimality and true first-anchor masks can be retained in the weights. This is a second actual signed-family orthogonality, in the cross-q direction, with norm squared C rather than complete modulus q~Q. It uses the first fixed label exactly and avoids any unsupported generic resultant claim.

For comparison, the more general pairs with varying first label may share a root. Under \(|\kappa|\gg1\), \(|\kappa| A^2/|t|\gg A\), the large root of each normalized conic \(F_a(S)=tS^2+(u(a_1+a_2)/(a_1a_2)-\kappa a_1a_2)S+u\) has size \(\asymp|\kappa| A^2/|t|\gg A\), and the small root has size \(\ll1/(|\kappa|A)\). If two distinct pairs share the large root, subtract equations to get \(\kappa(P_*-P_*')=D_a-D_{a'}+(u-u')/S_0\), where \(D_a=u(a_1+a_2)/P_*\asymp O(1)\); this forces equal integer P_* if |\kappa| sufficiently large. For equal products, \(D_a=u\sqrt{u^2+4P_*}/P_*\) has positive derivative \(\asymp A^{-1}\) as a function of signed gap u; if u differs, equality would force \(|S_0|\asymp A\), contrary to its large size. Thus same ordered pair only. If the small root is shared and the normalized polynomials not identical, it is rational by subtraction; its reduced denominator d divides t times gcd(P_*,P_*') by rational root theorem on the two integral quadratics, while d≫|\kappa|A from the small size. Therefore a shared small root necessarily has \(\gcd(P_*,P_*')\gg |\kappa|A/|t|\). These remarks are only a conditional exceptional-size characterization for varying first label. The cleaner (22), used for a fixed first label, requires neither these additional margins nor classification of cross-first exceptions.

### Current coupling limitation with actual static first anchor

At fixed a0,t,κ, a genuine full first anchor indicator \(I_1(b,c;a_0)\) and the static q-only second window can be inserted as weights: the first is common in β, the second bounded pointwise. Let \(N_{a_0}\) count genuine first vertices at label a0. (22) gives directly
 \(\sum_{b,c} I_1 \sum_\beta C_{t,\kappa}W_{b,c,\beta}\ll_\epsilon X^\epsilon\sqrt{C A N_{a_0}}\).
Summing t,κ and a0 via Cauchy and genuine total first mass \(\sum N_{a_0}\ll X^\epsilon BM\), gives \(X^\epsilon T K A\sqrt{C B M}\). At cap exponent 17+13+(17+33)/2=55, much larger than the direct target 34. Flattening all t,κ into row space yields the mixed bound \(X^\epsilon A\sqrt{TK\,BM\,(Q+ATK)}\), since on the static conic-line injectivity sector a fixed β has at most one gap pair per q,s and distinct-β row codegree for each t,κ is divisor-many. At cap \(ATK=Z30< Q=Z32\), giving Z54 (still far too large). These demonstrate exact cross-row Gram usable against the static first anchor, but **not** a proof of cross-q signed cancellation at required scale. A stronger contraction than absolute row-sum/Cauchy is needed because the genuine anchor and inverse-gap window are highly sparse deterministic masks. This is the remaining research problem, not hidden inside an operator-norm claim.

Request independent hostile check of fixed-first-label coprime resultant identity and (22). No global claim.



Independent internal review passed the restricted statements in Section 9; no aggregate endpoint is inferred.

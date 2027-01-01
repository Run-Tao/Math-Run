# Improved small-low-digit carry energy, including all retained overlaps

January 1, 2027. Restricted unconditional carry-bin energy bound in the actual comparable-pair first-residue chart of C3-284. The initial small-u chart comes from Gemini Wave 14–15; its pointwise C_{a,u}(n)≪B and aggregate O(U²B³) are improved here by elementary rational approximation plus divisor counting, with all n gcds handled and a weighted extension to the small-overlap a,s sector. No bound on the generic large-u complement or global exponent is asserted.

## 1. Exact first-residue chart and carry occupancy

Use a~A, b,c~B, A≤O(B), pairwise coprime, q=bc~Q≈B², s=b+c~B, and ρ=A/B≤1. The adjacent ray is
    A=T^(3−δ), B=T³, M=T^(4+δ/3), 0≤δ≤.1, X=T²¹.
Put d=q+a s and let h0≡(a+s) inv_{a²s}(d) be canonical in [0,a²s). This inverse exists since q is coprime to a and s. Write
    h0=u+s n, 0≤u<s, 0≤n<a².
Since h0 q≡a mod s and a<s on positive ordered shapes, u is positive and u q≡a mod s. Define t=(u q−a)/s>0 and y=t+a u. Then t≈uB, y≈uB and
    n d+y≡1 mod a².
Indeed (u d−a)/s=t+a u. This last congruence follows by dividing the exact h0 d−a−s multiple of a²s by s, not by canceling s from a weaker modulo-a² congruence. Consequently
    (n s+u)y ≡ u−a n      mod c0=a².                    (1)
One derivation is h0 y≡h0(1−n d)≡h0−n(a+s)=u−a n mod a². Thus (1) is necessary even when gcd(a,s)>1. Set d_s=gcd(a,s); then gcd(u,s)=d_s because u q≡a mod s, and
    gcd(n s+u,c0)=gcd(a+s,a²) divides d_s².              (2)
For (2), check p^e||a individually: if v_p(s)<e then val(a+s)=v_p(s), otherwise its gcd with a² has exponent at most 2e. The unit special case d_s=1 is the one originally used in Gemini's chart.

Large d_s≥G=constant·ρ^(-1/3) actual incidence count is already removable by C3-279 (fix divisor d_s|a,s and k, then d=q+as divides (1+a²k)s+a; aggregate ≪MB/G). Here we estimate the remaining carry-bin energies for 1≤d_s≤G, retaining all their overlaps. At fixed a,u,n and exact overlap d_s, denote by C_{a,u,d_s}(n) the number of actual ordered coprime b,c labels yielding these carries. Positivity allows dropping all additional primality or short-m constraints; this is a Fourier energy on the complete label sample of C3-284, not only already successful short first residues.

## 2. Pointwise arithmetic hyperbola bound, all n and small overlaps

Set g=gcd(n,c0), n=g n0, r0=gcd(u,g). By (1) modulo g, y≡1 mod g/r0; write g0=g/r0 and y=1+g0 z. Also r0=gcd(n s+u,g)≤d_s² by (2), and r0 divides u.

If g=c0, n=0 in its canonical interval, and y≡1 mod c0/r0. In the small-u ranges used below, y=O(u B)>1 but u B≪c0/G², so no actual label arises. For example u≤B^(1/3)ρ^(8/9), G≈ρ^(-1/3), and B grows by a fixed positive power compared to the indicated small adjacent rho losses. Hence we may use g<c0 and the inverse of n0 modulo c0/g.

Divide n s y+a n+u(y−1)≡0 mod c0 by g:
    n0(s y+a)+(u/r0) z≡0 mod c0/g.
Put β=(u/r0) inv_{c0/g}(n0) mod c0/g and choose its integer lift to be a unit at primes dividing g0 but not c0/g (CRT, since these primes are coprime to c0/g). Multiplying the divided congruence by g0 now gives the exact necessary modular hyperbola
    (g0 s+β) y≡β−a g0       mod c1=c0/r0.               (3)
Let x*=g0 s+β. For p dividing g0, gcd(u/r0,g0)=1 and hence x* is a unit at p, using the chosen lift if needed. For the remaining primes in c1, the exponent is the same as in c0/g; there
    n0 x*≡(n s+u)/r0 mod c0/g.
It follows primewise from (2) that
    gcd(x*,c1) ≤ d_s²/r0,                               (4)
since c0/g divides c0/r0 and r0 divides n s+u.

### Dirichlet divisor step

Suppose g≤c0/B, up to fixed scale constants. Choose integer D_dir≈a/sqrt(gB)≥1. Ordinary one-dimensional Dirichlet approximation (pigeonhole) gives integers 1≤l≤D_dir, z0 with
    β l=c1 z0+j,  |j|≪ c1/D_dir.
Multiply (3) by l:
    (l g0 s+j)y = l(β−a g0)+c1 w,   w∈Z.
Using y≈uB and s≈B, the absolute size of the product is
    ≪uB (D_dir g0 B+c1/D_dir) ≪ u a B sqrt(gB)/r0.
The interval of possible integers w, regardless of its center, has O(1+u B^(3/2) sqrt(g)/a) elements. None of the products can vanish: y>1, and l g0 s+j≡l x* mod c1; by (4) a zero would force l≥c1/gcd(x*,c1)≥a²/d_s², while l≤O(a/sqrt B)≪a²/G² in the named adjacent hard scales. The RHS for fixed w is nonzero of polynomial height. Its signed divisors give O(X^ε) choices of s,y, and each fixes t=y−au, q=(t s+a)/u, and the actual b,c labels up to order. Thus
    C_{a,u,d_s}(n) ≪ X^ε (1+u sqrt(B) sqrt(g)/ρ).         (5)
No Weil or prime-modulus assumption is involved.

### Complementary lift-count step

Independently, y≡1 mod g0 and 1<y≪uB imply g≤O(u B r0) for any nonempty sample. For each y in its O(uB)-length range, solve
    n y s≡u−a n−u y mod c0.
Its s values occupy at most one residue class modulo c0/(g gcd(y,c0/g)) when the congruence is solvable. From (1), gcd(y,c0/g) divides gcd(u−a n,c0), and the latter divides u² primewise: at p^e||a, if v_p(u)<e, then v_p(u−a n)=v_p(u); otherwise its gcd with c0 has exponent at most 2e≤2v_p(u). Thus the number of possible s in the actual s~B interval is O(1+B g u²/a²). Each s,y determines q,b,c as above. The y progression has O(1+uB r0/g) values. Multiplication and the nonempty bound on g give
    C_{a,u,d_s}(n) ≪ 1+uB d_s²/g + u³ρ^(−2) d_s².       (6)
Here we used r0≤d_s² only in an upper bound.

The two estimates cross at g*=B^(1/3)ρ^(2/3)d_s^(4/3). For every d_s≤G≈ρ^(-1/3), this lies within the Dirichlet range g≤a²/B and grows by a power in the live adjacent scales. Use (5) for smaller g and (6) for larger g. Thus
    C_{a,u,d_s}(n)
       ≪ X^ε [u B^(2/3)ρ^(−2/3)d_s^(2/3)+u³ρ^(−2)d_s²].
For u≤U≤B^(1/3)ρ^(8/9), the second term is absorbed by the first uniformly for d_s≤G. We obtain
    C_{a,u,d_s}(n) ≪ X^ε u B^(2/3)ρ^(−2/3)d_s^(2/3).     (7)
When n is a unit modulo a², g=1 and (5) directly gives the sharper
    C_{a,u,d_s}(n) ≪ X^ε u sqrt(B)/ρ,                    (8)
with the same zero-product exclusion in the small d_s range. No assumption that u-a n is a unit is needed: its gcd is covered by the nonzero product divisor argument.

## 3. Weighted overlap aggregation

For an individual overlap d_s=d, d divides u. The pointwise sum of (7) over 1≤u≤U, d|u, is
    max_{a,n} Σ_{u≤U} C_{a,u,d}(n)
       ≪ X^ε B^(2/3)ρ^(−2/3) U² d^(−1/3).
The total number of labels in that overlap sector is at most
    Σ_{a,n,u≤U} C_{a,u,d}(n) ≪ U B²/d².
Indeed u is one of O(U/d) positive multiples of d; the sum s=b+c is one of O(B/d) multiples of d in a fixed dyadic range, each with O(B) b,c splits. Finally fixed u,b,c determine a modulo s by a≡u q mod s, so there are only O(1) eligible a~A≤O(B); each determines its carry n uniquely. The positive-multiple bounds have no troublesome +1 even if U<d, when there are simply no u.

Using squared occupancy at most the product of this total with the pointwise cap yields
    E_d:=Σ_{a,n}(Σ_{u≤U} C_{a,u,d}(n))²
       ≪ X^ε B^(8/3)ρ^(−2/3) U³ d^(−7/3).
Importantly one does not need to pay a factor G for the different overlaps. Minkowski in the ℓ² space indexed by (a,n) gives
    sqrt(E_total) ≤ Σ_{d≤G} sqrt(E_d)
       ≪ X^ε B^(4/3)ρ^(−1/3) U^(3/2) Σ_{d≥1} d^(−7/6),
and the last sum converges. Thus after the previously permitted deletion of large d_s actual tuples, the energy of *all retained small-overlap labels* in 1≤u≤U is
    E_total ≪ε X^ε B^(8/3)ρ^(−2/3) U³.                 (9)
This retains the same rho factor as the gcd(a,s)=1 case, not the weaker result of a uniform worst-overlap maximum. The carry-variance energy budget from C3-284 is M B²ρ^(−4/3)=T^(10+5δ/3). Hence (9) is endpoint-compatible at
    U≤T^(2/3+δ/3)
in the adjacent boxes. This choice satisfies U≤B^(1/3)ρ^(8/9) when δ≤.1. It improves Gemini's threshold T^(1/2+5δ/6) throughout that interval.

For the disjoint unit-n sector, use (8). Then the pointwise cap at overlap d is ≪X^ε sqrt(B) ρ^(-1) U²/d, giving E_d≪X^ε B^(5/2)ρ^(-1) U³ d^(-3). The square roots again sum convergently over overlaps. The resulting threshold is
    U≤T^(5/6+2δ/9)
for gcd(n,a²)=1. This unit-n argument uses only (5), so it does not need the smaller u dominance restriction from (7); all heights and product-zero exclusion remain valid at that scale. The unit and nonunit n sectors are disjoint in the (a,n) energy index. By splitting with the stated thresholds one obtains the sum of the two permissible energies. The C3-284 mean h-frequency Cauchy/Fejér criterion thus removes precisely these small-u labels from the remaining carry-energy problem; it does not give a bound for arbitrary remaining u≈B.

## Review and attribution

The initial compact (a,u,n) hyperbola and the total UB² over u≤U originate in Gemini Wave 14–15. The Dirichlet/divisor bound for unit and nonunit n, the extension to small gcd(a,s)>1 using the exact unreduced carry congruence, and the convergent weighted overlap sum are this refinement. It uses elementary rational approximation, not unverified prime/composite modular hyperbola bounds. Both independent arithmetic and review14 have PASSed the gcd(a,s)=1 core, and coordinating review passed the first thresholds. Full-overlap extension and weighting independently PASS (arithmetic and review14); coordinating full-proof check PASS. No external human review, no generic signed estimate and no proof of 1/3.

## 4. Stronger averaged small-u bound from the actual factor shape (supersedes the first thresholds)

Follow-up on January 1, 2027. The preceding pointwise/overlap proof is valid and independently checked, but one can improve its aggregate by retaining the true b,c factors in the mass calculation, and by binning gcd(n,a²) before multiplying by a pointwise bound. This gives a strict improvement even at δ=0; it is not merely a rho-dependent numerical adjustment.

Write d=d_s and let R be a dyadic gcd bin R≤g<2R, where g=gcd(n,a²). On every label retained in the proof, the exact polynomial-height quantities t=(u q−a)/s and y=t+a u satisfy y>1, y≈uB and

    (u b−t)(u c−t)=t²+a u>0.                                                       (10)

Indeed u q=t s+a, and both factors are positive since t<u min(b,c). Given a,u,y (hence t), the nonzero integer on the right of (10) has only X^ε divisor pairs. This counts actual b,c labels, not arbitrary q,s. Recall y≡1 mod g/r0 and r0=gcd(u,g)≤d². For each fixed a,u,g,d, the possible y contribute at most X^ε(1+uB d²/g) rows; if there is any row, y>1 forces g≪uB d², so the +1 is absorbed. Counting all g in the bin R costs only X^ε since g|a². Each row determines one canonical n. Hence the total at fixed a,u,d and gcd bin is ≪X^ε uB d²/R.

A second, complementary mass estimate retains the actual square relation q≡−b² mod s. For fixed a,u,s with gcd(a,s)=gcd(u,s)=d, the reduced congruence

    (u/d)b² ≡ −a/d mod s/d

has unit coefficient and unit right side modulo s/d. It has at most X^ε roots by the elementary unit square-root count, including the factor at 2. Because b ranges over length O(B)≈s, those roots have at most O(d X^ε) lifts. There are O(B/d) possible s multiples of d, giving ≪X^ε B rows at fixed a,u,d, with or without a gcd bin. Since a,u are positive multiples of d, summing the two mass bounds gives

    N_{d,R}:=Σ_{a,n:g~R} Σ_{1≤u≤U} C_{a,u,d}(n)
        ≪ X^ε (A U B/d²) min(1,U d²/R).                                         (11)

In particular without gcd binning the total bound AUB/d² improves the earlier UB²/d² by rho, so (9) alone would already improve the general threshold to U≤T^(2/3+2δ/3). The following argument improves even that.

For the labels with g≤a²/B, use the audited Dirichlet divisor step (5), not the pointwise crossing (7). Its divisor nonzero check and interval length bound apply unchanged. Summing u multiples of d gives

    max_{a,n:g~R, g≤a²/B} Σ_{u≤U} C_{a,u,d}(n)
        ≪ X^ε U² sqrt(BR)/(ρ d) .

Here and below a sector is empty if U<d. Multiply by (11):

    E_{d,R}^{low}
       ≪ X^ε (A U³ B^(3/2)/(ρ d³)) sqrt(R) min(1,U d²/R)
       ≪ X^ε B^(5/2) U^(7/2)/d².                                                (12)

The last step uses the maximum of sqrt(R) min(1,U d²/R), which occurs at R=U d² and equals sqrt(U)d, and A/ρ=B.

For g>a²/B use only the first mass estimate from (10), which also bounds a single n's occupancy. Necessarily R≳A²/B≈Bρ², and

    max_{a,n:g~R, g>a²/B} Σ_{u≤U} C_{a,u,d}(n) ≪ X^ε U² B d/R,
    N_{d,R} ≪ X^ε A U² B/R .

Consequently

    E_{d,R}^{high} ≪ X^ε A U⁴ B² d/R² ≪ X^ε B U⁴ d ρ^(−3).

Compared with the RHS of (12), this is smaller by at most the factor sqrt(U) d³ ρ^(−3)/B^(3/2), bounded by sqrt(U) ρ^(−4)/B^(3/2) for d≤G. This is o(1) on all adjacent scales under consideration (even U≤T^.8, δ≤.1 suffices). The bound also allows n=0, without needing its earlier exclusion. A bin intersecting the threshold is split by the actual g≤a²/B condition; the corresponding indices (a,n) are disjoint.

The gcd bins are disjoint in the energy index for fixed overlap d, and there are O(log X) bins. Thus (12) and its high-g counterpart yield E_d≪X^ε B^(5/2) U^(7/2)/d². The square roots sum by Minkowski over overlaps, now with a harmonic rather than convergent sum, which costs only X^ε. The strengthened all-retained-overlap estimate is therefore

    E_total(small u) ≪_ε X^ε B^(5/2) U^(7/2).                                     (13)

At the C3-284 carry-energy budget M B² rho^(−4/3)=T^(10+5δ/3), (13) is endpoint-compatible for

    U≤T^(5/7+10δ/21),     0≤δ≤.1.

This lies inside U≤T^.8 as needed above, and is strictly larger than the original C3-294 range even at δ=0 (5/7 versus 2/3). No pointwise estimate for all u was used.

For the disjoint unit-n sector g=1 use (8) and the improved unconditional mass AUB/d² directly. The resulting E_d≪X^ε B^(5/2) U³/d³ sums convergently after square roots, giving

    E_unit≪_ε X^ε B^(5/2) U³,  U≤T^(5/6+5δ/9)

at the same budget. The two thresholds may be applied to the unit and nonunit sectors separately. All of these are statements on the positive complete first-residue label sample with d_s≤G, after the earlier deletion of large-overlap actual tuples. Neither (13) nor the unit refinement controls generic large u≈B.

Review update: the arithmetic and review14 subagents independently passed the full original overlap extension §§1–3, as did the coordinator. The arithmetic and coordinator independently passed §4, including (10), reduced unit-square congruence, positive y progression and gcd binning, energy multiplication, disjoint bins, harmonic overlap sum and both new endpoint exponents. No external human review or whole endpoint claim.

Independent second review of Section 4: review14 also passed the actual factor identity, reduced congruence, gcd-bin mass and energy inequalities, and the exponent conversion; the result remains restricted to the small-u sector.

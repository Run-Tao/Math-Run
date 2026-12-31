# Relative-discriminant kernel sector for the corrected near-Korselt return

Independently AI-audited research, 31 December 2026. This is a positive restricted weighted count for the nonzero corrected residual in the direct mixed signed B-process (C3-187). It uses the cyclic Hermitian deformation discriminants, but no ideal-class transfer, primality, or pairwise coprimality of the triple. It does not handle generic large relative squarefree kernel.

## 1. Deformation and exact obstruction to preserving the field

Use positive integers a~A, b~B, c~C, A≲B≈C, k~K, m~KA. Put
    P=abc, Q=ab+bc+ca, S=a+b+c,
    e=kP−mQ−S,
    Δ=3m²+4k, Δ'=Δ S²+4 e k S.
The discriminant of the real sum-zero Gram determinant from the cyclic Hermitian bridge is Δ' (four times the determinant). For |e|≲X^ν BC on the occupied high hard boxes, with ν≥0 a sufficiently small fixed constant, Δ'>0: the relative correction is O(X^ν B/(K A²)) and tends to zero by a fixed power. For the same estimates assume K A²/B, kS, all grow by fixed positive powers, and ν is smaller than their margins. No such assertion is made in boxes outside this regime.

For positive integer n write sf(n) for its positive squarefree kernel. In particular sf(n)=1 in the square case. If e is nonzero and sf(Δ')=sf(Δ)=D0, write Δ=D0 f², Δ'=D0 z² with positive integers f,z. Then j=z−fS is a nonzero integer, and
    D0 j(2 f S+j)=4 e k S.
Thus S|D0 j². Also
    |j|=4|e| k S/[D0(z+fS)]≤4|e| k/(D0 f).
Consequently
    S≤D0 j²≤16 e² k²/Δ,
    |e|≥sqrt(Δ S)/(4k).
At the balanced and neighboring hard rays this lower bound has scale A sqrt(B), strictly larger than the potentially resonant nonzero corrected residual |e|≲B. Therefore any nonzero such residual changes the quadratic field of the binary real quotient, including the case of a square discriminant. This is an exact obstruction to carrying across the same ideal-class machinery; it is not itself a count.

## 2. Uniform small relative squarefree kernel count

Define D_rel=sf(ΔΔ'). For E≥1 and D_*≥1, consider the actual positive integer labels in the preceding dyadic boxes with
    0<|e|≤E,  D_rel≤D_*,
where E≤C_0 X^ν BC with any fixed constant C_0 and sufficiently small fixed ν as above. The weighted sum over tuples gives each weight 1/k. Then the claimed (and elementary) bound is
    M_rel(E,D_*) ≪_epsilon X^epsilon E D_*.
All scales and labels have polynomial height in X.

Indeed write ΔΔ'=D_rel t² with t a positive integer. The exact completion is
    (Δ S+2 e k)²−D_rel t²=4 e² k².
Fix e,k,D_rel. Since e≠0, the right side is fixed and nonzero, of polynomial height. If D_rel=1, factor the difference of squares to get divisor-many solutions (Δ S+2ek,t). If D_rel>1, work in the maximal order of the real quadratic field Q(sqrt(D_rel)); the algebraic integer Δ S+2ek+t sqrt(D_rel) has prescribed nonzero norm 4e²k². Each rational prime has at most two prime ideals above it, so the number of possible principal ideals of this norm is bounded by a fixed power of the ordinary divisor function of 4e²k². For each ideal, any two generators differ by a unit. The logarithms of the absolute values of the larger embedding of a nontrivial infinite-order unit are separated by at least log((1+sqrt(5))/2), uniformly in the real quadratic field (from its integral trace and norm ±1). Both embeddings of the candidate generators are polynomial-height bounded above and, because their nonzero norm is an integer, bounded below by the reciprocal of a polynomial height. Thus only O(log X) unit multiples are possible per ideal, uniformly in D_rel. This gives X^epsilon choices for Δ S and t.

Each positive Δ S is a fixed polynomial-height integer. Factor it to determine divisor-many candidate (Δ,S). For each Δ and fixed k, m>0 is determined uniquely if Δ=3m²+4k. No square-root field choices remain.

Now for fixed m,S,k,e, the remaining tuple (a,b,c) is divisor-many, even without pairwise coprimality. Set h=ka−m. The defining equation yields
    h b c=m a(S−a)+S+e.
In the hard boxes h>0 because m a(S−a) has size K A² B≫X^ν BC≥|e|. Multiply by k² and substitute ka=h+m in the right side. Reducing modulo h gives the exact divisibility
    h | C_* := k(m²+k)S−m³+k² e.
This integer is nonzero (in fact positive). The harmonic mean inequality P/Q≤S/9 follows from (a+b+c)(1/a+1/b+1/c)≥9. Hence the actual equation gives
    m=kP/Q−(S+e)/Q≤kS/9+O(X^ν),
because Q≈BC and |e|≲X^ν BC. Thus m³≤(1/2) k m² S for all sufficiently large occupied boxes. Moreover the negative part of k² e is negligible against k m² S:
    k² |e|/(k m² S) ≲ X^ν B/(K A²) = o(1).
So C_*>0. Consequently h has divisor-many choices; each fixes a=(h+m)/k, after discarding invalid/nonintegral values. The two numbers b,c are roots determined by sum S−a and product [m a(S−a)+S+e]/h, at most two ordered pairs. No coprimality/conductor assumptions occur in this argument.

Therefore for each fixed e,k,D_rel there are X^epsilon actual integer tuples. Sum the O(E) nonzero integer e, O(D_*) squarefree D_rel, and weighted k interval, with sum_{k~K}1/k=O(1), to obtain the claimed bound.

## 3. Application on each signed mixed dyad and endpoint summation

In the direct mixed reciprocal B-process the sufficient weighted near count M(W) has e tolerance
    |e|≤C W k Q/N≪W K BC/N,
where N≈K J0, 1≤W≤N/K, and the hard dyad B≈C≈A/λ. For any fixed D_*, the sector of nonzero corrected residual and D_rel≤D_* is therefore bounded by
    M_rel(W) ≪_epsilon X^epsilon D_* W K BC/N.
If the upper tolerance is less than one then the nonzero-integer residual sector is empty, so no extra +1 is needed (constant factors in E harmless). The hypotheses E≲BC and Δ'>0 hold in this W range. Compared with the sufficient full-near-count target W A K BC/N, this sector reaches it for D_*≤A and gives a strict power saving for D_*≤A X^-η.

For the endpoint dyadic smoothing in C3-187, b0∈[1/J,1] is the relative Fejér endpoint width. The normalized signed stationary contribution is bounded by
    X^epsilon (N/J) Σ_{b0} b0² Σ_{W dyadic≥1} W^(-D) M_rel(C W/b0),
with fixed D large. Truncate W≤X^ν using sufficiently many radial integrations by parts to absorb all polynomial-height tuple cardinalities on the remaining W tail. On ordinary blocks b0=1, J0≥1; on narrow Fejér endpoint blocks J0≈J and b0≥1/J. Thus b0 J0≳1 throughout. The residual tolerance in every retained shell is E≪(W/b0) K BC/N≪X^ν BC, whether or not W/b0≤N/K. This is precisely the extended positivity range already checked in Section 2: h>0, Δ'>0, C_*>0 follow from X^ν B/(K A²)=o(1) and X^ν/(kS)=o(1). Consequently the same Pell/divisor count applies uniformly to every retained shell. Summing gives
    X^epsilon D_* K BC/J
since Σ b0 and Σ W^(1−D) are bounded. Sum dyadic J0 and other finite partitions at X^epsilon cost. The main sector saving when D_*≤A X^-η is therefore uniform in J0; the W tail can be arbitrarily small by choosing D after ν. This argument only needs α priori polynomial-height complete label ranges from the stationary transfer.

At balanced A=B=C=T³,K=T,J=T³, the full normalized target ABC K/J is T^7; the main relative-kernel sector is D_* T^4, so D_*≤T^(3−η) gives strict saving. On the neighboring ray A=T^(3−δ), B≈C=T³,K=T^(1+4δ/3),J=T^(3+δ/2), the full target is T^(7−δ/6); the main sector gives D_*≤A X^-η an additional power saving. Exact e=0 remains a separate sector (the norm vanishes there); generic nonzero e with large relative squarefree kernel remains open.

This proof only establishes a restricted arithmetic count and its stated stationary transfer. It does not imply a full near-Korselt bound, a global C3 exponent, or a uniform descent in the quadratic field.


Independent audits: FULL PASS (two separate mathematical checks of the Pell norm, divisor recovery, uniform positivity and hard endpoint shell truncation). External human peer review pending. The generic large-relative-kernel sector remains open.


[Lean algebra certificate](C3NearRelativeKernel.lean): three universal polynomial identities for the Pell completion, h-resultant, and same-kernel remainder. Actual Lean 4.19.0 compilation exited 0 without output/warnings and no `sorry`. The Pell counting theorem and analytic transfer are not formalized by this certificate.


## 4. Complementary small absolute deformation kernel with a bounded squarepart of S

There is also a direct count if the absolute kernel sf(Δ') is small, without requiring the relative kernel sf(ΔΔ') to be small. This uses a bound on the squarepart of the sum S, and the generic unrestricted sector remains open.

Write
    S=s0 f², Δ'=D' z²,
where s0,D' are positive squarefree integers, and let g=gcd(s0,D'). Since S|Δ'=D'z², prime-by-prime valuations show f(s0/g)|z. Indeed if v_p(S)=2u+v with v∈{0,1}, and v_p(D')=w∈{0,1}, then v_p(z)≥ceil((2u+v−w)/2)=u+1 precisely when v=1,w=0, and at least u otherwise. Thus write z=f(s0/g) u1 with positive integer u1. Substitution into Δ'=Δ S²+4ekS yields
    s0(D' u1²−g² f² Δ)=4 e k g².
For fixed nonzero e,k,D', the possible g|D' are divisor-many, and the nonzero fixed integer on the right gives divisor-many positive s0. Now fix a possible f. S=s0 f² is determined, and the quadratic equation becomes
    D' u1²−3 g² f² m²=4 g² f² k+4 e k g²/s0.
This is an integer equation for the occupied labels; divisibility not giving an integer discards the choice. Its right side is nonzero exactly when e≠−S, since k,g,f are positive. Multiply by D' and write 3D'=D'' d² with D'' squarefree. The resulting equation
    (D' u1)²−D'' (d g f m)²
        = D'[4 g² f² k+4 e k g²/s0]
has fixed nonzero polynomial-height norm. If D''=1 factor the difference of squares; otherwise use the same uniform bounded-height ideal/unit argument as in Section 2. Thus for each fixed e,k,D',g,s0,f we have divisor-many m and u1, hence m,S, and by the same positive h-divisor resultant of Section 2 divisor-many a,b,c.

For E≥1, D_*,F_*≥1, count the actual labels in the same near hard boxes, with
    0<|e|≤E, e≠−S, sf(Δ')≤D_*, and f=sqrt(S/sf(S))≤F_*.
Summing e,D',f, the divisor-many g,s0 labels, and k with weight 1/k yields
    M_abs(E,D_*,F_*) ≪_epsilon X^epsilon E D_* F_*.
No coprimality or primality is assumed. The degenerate e=−S corresponds to the raw homogeneous resonance kP=mQ, already separately bounded by X^epsilon C in C3-201 (and no larger than X^epsilon A^1/2 B^1/8 C^3/8 by its anisotropic refinement). The case e=0 is outside this nonzero residual count. The same W≤X^ν endpoint truncation from Section 3 applies unchanged; its principal contribution is at most D_* F_* K BC/J, with strict saving relative to the sufficient full target ABC K/J whenever D_* F_*≤A X^(−η). This covers, for example, squarefree or subpower-squarepart S with a small absolute deformation kernel. It makes no assertion on generic S or generic large absolute kernel.


Independent audit: FULL PASS of Section 4, including prime-power valuations, nonzero Pell/split norm, and the endpoint transfer. Generic absolute kernel and unrestricted squarepart remain open.
# C3-257 — Dual least-common-multiple routing on actual factor-pair projections

January 1, 2027. Proven restricted moment count; no global advance, external novelty claim or human peer review. Geometry worker checked the line-section lemma, the reconstruction and exceptional directions independently; coordinator checked its main proof. This complements the a-side C3-254.

Let comparable positive integers b,c be in boxes of size B, with gcd(b,c)=1 in the actual application. Write q=bc, s=b+c. A neighbor (a,k) has positive integral a~A, k~K, k much smaller than q, and satisfies
    d=bc+a(b+c) | N=(1+a² k)(b+c)+a.
The original size and coprimality restrictions can be retained or omitted when upper bounding. Take any fixed r and any fixed nonzero integer vector (u,v). Define w=ub+vc. For a common actual fiber and r associated distinct neighbors (a_i,k_i), set D=lcm(|w|,k_1,…,k_r) when w≠0.

**Theorem.** For U of polynomial height, the number of such ordered r-tuples with D≤U is O_{ε,r,u,v}(A U X^ε). The divisor proof is uniform over polynomial-height directions with a fixed exponent bound, but summing over a growing number of directions incurs a cost.

## Fixed a,k and a line: a positive quadratic expression

For any actual a,k,b,c put W=1+a²k and d=q+as. Since d divides Ws+a and q≡−as (mod d), we have Ws≡−a and Wq≡a² (mod d); in particular gcd(W,d)=1 because gcd(W,a)=1. The identity b²−sb+q=0 therefore gives Wb²+ab+a²≡0 (mod d). Given w=ub+vc, write g=u−v and y=Ww+va, so y≡W g b (mod d). Multiplying the preceding quadratic congruence by Wg² gives
    d | E=y²+a g y+a² W g².
Since 4E=(2y+ag)²+a²g²(4W−1), it is strictly positive for g≠0. For g=0 one has u=v≠0 and y=u(Ws+a)≠0. Thus in every direction E is positive of polynomial height, with no resultants or exceptional slopes. After d is fixed, the product (a+b)(a+c)=d+a² gives O(X^ε) choices, so neither a quadratic-root algorithm nor intersection counting is needed. This proves the same AU estimate. Independent hostile reviewer 14 also passed the former resultant proof including degeneracies.


**Counting proof.** For D≤U, w is a signed divisor of D and every k_i is a positive divisor. Thus there are divisor-many encodings at fixed D. After choosing a_1 in O(A) ways the line-section result recovers b,c up to X^ε possibilities. For each i, put d_i=q+a_i s. The exact identity
    s[(1+a_i² k_i)s+a_i]=(d_i−q)² k_i+(d_i−q)+s²
implies d_i | q² k_i+s²−q. The latter is positive since k_i≥1 and s²−q=b²+bc+c²>0. Each such divisor d_i fixes a_i=(d_i−q)/s. No factor K or A is needed for a_2 through a_r. Summing over D proves the theorem.

**Scale and transfer.** The target r-moment budget is M^r A^{r/3} Q^{1−2r/3}, where M≈AK and Q≈B². Thus U_r=budget/A≈BK^r ρ^{4r/3−1}, ρ=A/B. For r=2,3 on A=T^{3−δ}, B,C≈T³, M=T^{4+δ/3}, K=T^{1+4δ/3}, these are T^{5+δ} and T^{6+δ}, respectively. Equivalently, relative to |w|∏k_i, excess shared divisor factor ≳ρ^{−(4r/3−1)} puts the tuple into this cut whenever |w|≪B (up to dyadic constants). A finite list of fixed directions, e.g. b,c,b+c,b−c, may be handled by a union bound independently of all previous cuts. Shrink U_r by ρ^η for power-small ρ to allow removal in a heavy-fiber dyadic argument with a strict ρ^η margin. More explicitly, in fibers of size R_e≥R, all low-D tuples together form O(X^ε A U_r ρ^η); a positive proportion of their distinct r-tuples in a bad fiber implies the number of its edges counted with multiplicity R_e is bounded using R_e^(1−r) times that moment. This removes low-D-heavy fibers at the appropriate density threshold; it is not an assertion that every individual surviving tuple has high D. In fixed-order higher moments, selecting subtuples and comparing to corresponding moments recovers the usual simultaneous cut as in C3-254.

**Limitation.** Nothing here bounds the residual with all selected high digits k_i essentially pairwise coprime and coprime to every chosen projection. Fixing one ray or cutting an interval for one angle cannot by itself save the target on all actual pairs. The improvement is an averaged deletion of a structurally distinct portion of the genuine sample, not an improvement to the global exponent.


## Polynomial level sets

More generally, fix an integer polynomial F(B,C) of bounded degree and polynomial coefficient height, and consider actual points on F(b,c)=w for a fixed integer w of polynomial height. Let (x*,y*) be the conjugate roots of t²+(a/W)t+a²/W=0. For formal variables B,C, the product
    (F(B,C)−w)(F(C,B)−w)
is symmetric with integer coefficients, so equals H(B+C,BC) for H∈Z[S,Q] of bounded degree and polynomial height. Let m=deg H. Since W is invertible modulo d, the positive divisor d divides the integer I=W^m H(−a/W,a²/W) (its sign is nonnegative because H is a squared complex absolute value there). If F(x*,y*)≠w then I>0, of polynomial height; the same divisor bound and shifted-product reconstruction show O(X^ε) actual (b,c) on this entire curve. For each a,k,F there is at most one integer w with F(x*,y*)=w. No control is claimed on an exceptional level or for a union of power-many curves without paying its cardinality. In particular any auxiliary integer curve that does not pass through the conjugate base pair costs only divisor-many actual points once a,k are fixed. Conditional use with a preexisting low-cardinality curve cover requires verifying that the parameters and represented actual sample coincide; none asserted here.


## Alternative resultant argument for fixed lines

**Fixed a,k and line w.** Let W=1+a²k. If u=v≠0, w fixes s, hence N=Ws+a>0. Each positive d|N gives q=d−as and at most two ordered pairs, the roots of t²−st+q. If v=0, w fixes b. The relation d=(a+b)c+ab | W(b+c)+a gives
    d | (a+b)N−W d = W b²+a(a+b)>0.
A fixed d gives at most one c. The case u=0 is symmetric. If u,v are nonzero and u≠v, substitute c=(w−ub)/v and define integer polynomials
    F(b)=v d=−u b²+[w+a(v−u)]b+aw,
    H(b)=v N=W[(v−u)b+w]+av.
The integer resultant Res(F,H) is nonzero: a common complex root would give s=−a/W and q=a²/W, with s²−4q=a²(1−4W)/W²<0; nevertheless the two real equations b+c=s and ub+vc=w have a unique real solution when u≠v. Contradiction. An integer Bézout combination of F,H equals their resultant. Thus d divides the nonzero, polynomial-height resultant at every actual b. A fixed positive d fixes at most two b via F(b)=vd and thereby fixes c. There are O(X^ε) solutions uniformly at fixed polynomial height. The w=0 case is outside D’s definition; for primitive actual pairs and any fixed direction with uv≠0 there is at most one positive coprime ordered pair having w=0, since its ratio is prescribed. For u=0 or v=0, positivity already excludes w=0.


Hostile reviewer 14 independently checked the direct quadratic norm and the polynomial-level norm extension (including the gcd, denominator clearing and the exceptional real integer value): PASS. This is internal cross-audit, not human peer review.

**Review:** geometry and independent reviewer 14 checked the line-section, positive quadratic norm and polynomial-level extension; coordinating review also passed. This is a restricted actual-sample moment deletion, not an endpoint proof.

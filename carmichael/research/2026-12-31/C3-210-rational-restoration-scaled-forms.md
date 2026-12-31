# Exact rational restoration of the near-Korselt torus and its scaled primitive chart

Independently AI-audited structural note, 31 December 2026. This is a reformulation of the corrected nonzero near residual using its new quadratic field, not a proof of a generic count. Its purpose is to identify rigorously where the denominator enters when restoring the exact norm/triangle machinery.

## 1. Restore the exact torus in the deformed field

Let a,b,c,m,k>0 integers, P=abc, Q=ab+bc+ca, S=a+b+c, and e=kP−mQ−S. Set
    l=S+e, Δ=3m²+4k, Δ'=Δ S²+4ekS.
Work where Δ'>0; this is automatic in the stated hard nearby boxes even for |e|≲X^ν BC with sufficiently small fixed ν. Define
    Ω=(mS+i sqrt(Δ'))/2,
    DΩ=S²(m²+k)+keS=S²m²+kS l.
Thus Ω²=mS Ω−DΩ, Ω³=−k S l Ω−mS DΩ. Expanding the three factors, the coefficient of Ω in
    (l+aΩ)(l+bΩ)(l+cΩ)
is l² S+l mS Q−kS l P=lS(l+mQ−kP)=0. Hence this product is exactly real, even at nonzero residual. This is a new-field identity (the same-field obstruction in the relative-kernel note applies to the original field).

Define d_ab=kab−m(a+b)−1 cyclically and U'_ab=S d_ab−e. The exact deformed norm products are
    U'_ab U'_ac=N(l+aΩ)
       =l²+l a mS+DΩ a²,
cyclically. This follows from the real Schur Gram of the cyclic Hermitian bridge, or by multiplying d_ab d_ac=N(1+aω)+e(ka−m), expanding, and simplifying. On the hard near boxes U'_ab≈S m A B/C and so forth, all positive.

If l≠0, normalize α=Ω/l. Its trace and norm are
    m'=mS/l,  D'=m'^2+k',  k'=kS/l.
They satisfy the EXACT normalized equation
    k'P−m'Q−S=0,
because (S/l)(kP−mQ)=S. Thus one recovers the original exact torus chart in Q(sqrt(−Δ')), but generally with rational m',k'. If l>0 both are positive; when l<0 both are negative and the original positive-parameter machinery cannot be applied without separate justification, although the rational identity still holds and Δ'/l²>0. If l=0, normalization is undefined and the raw homogeneous resonance kP=mQ is the separately covered sector.

Let g=gcd(S,|l|)=gcd(S,|e|), S=g s, l=g t with s>0 and signed nonzero t. Then gcd(s,|t|)=1. The common denominator of m',k' divides |t|. More sharply the normalized algebraic element α is integral if and only if |t| divides both m and k: its quadratic trace is integral exactly when |t| divides m, and after integral trace its norm is integral exactly when |t| divides k. This uses the elementary equivalence between integrality in a quadratic field and integral trace and norm. Since |t| typically has the scale B/g and may exceed k in the near hard boxes, one cannot uniformly treat α as an integral old-order generator.

## 2. Primitive scaled integer chart

A natural integral restoration divides Ω and l only by their common factor g, not by l. Put
    β=Ω/g, m0=s m, k0=s k, t=l/g.
Then β has trace m0, norm D0=m0²+k0 t, discriminant −Δ'/g², and
    k0 P=m0 Q+t S.
Set U_ab=(S d_ab−e)/g, which is integral because U_ab=s(d_ab+1)−t. With h_a0=k0 a−m0=s(ka−m), N_a0=m0 a+t, we have
    U_ab=h_a0 b−N_a0, U_ac=h_a0 c−N_a0,
    U_ab U_ac=t²+t m0 a+D0 a²,
    c U_ab−b N_a0=a t,
and the cyclic versions. All these are exact polynomial identities; h_a0>0 on the occupied near-hard boxes.

In the restricted sector gcd(a,t)=1 (not asserted generically), the norm product implies gcd(a,U_ab)=1. Choose integer d with d U_ab≡t mod a. Let j=(d U_ab−t)/a. The positive integral binary quadratic form
    Q0=[U_ab, B0, C0],
    B0=m0−2j,
    C0=[U_ac+U_ab d²−d(m0 a+2t)]/a²
is well defined, since multiplication of the numerator by U_ab is a²(D0+j²−m0 j) and U_ab is a unit modulo a². Its discriminant is −Δ'/g² by direct expansion. For u=(1,0), w=(d,a), determinant a, the two values are U_ab,U_ac and the skew-adjusted pairing is t (real Gram matrix minus m0 J/2, with J the standard oriented skew matrix). Both vectors are primitive since gcd(a,t)=1 forces gcd(a,d)=1.

The third vector v=(c u−b w)/a is integral: c U_ab−b N_a0=a t and d U_ab≡t mod a give c≡bd mod a. Its pairings with the other two are t,t,−t cyclically in the same orientations as the exact common triangle. Its norm is U_bc, since the two recovery equations give
    Q0(v)=[m0 bc+t(b+c)]/a=U_bc.
Thus the elementary common triangle extends with scalar pairing t rather than 1. The effective m-scale m0≈sM, M=KA, while t≈B/g can be large.

After SL2 reduction write the integral form as [r,B0,C0], and reduced triangle second coordinates x=u2,y=w2,z=v2. The determinants and the relation a z=c x−b y are unchanged. From the real Gram on that triangle,
    r P=m0 C1+t C0,
where C0=a z²+b y²+c x² and C1=b²y²+c²x²−bcxy (P=abc here). This follows either by expanding the pairings or the same inertia matrix calculation as in the exact common triangle, with 1 replaced by t. Using the universal row identity C0 Q−S C1=P W, W=(x+z)²+(x+z)(y−z)+(y−z)², yields
    r Q=k0 C1+t W=s k C1+t W.
For g=1 (more generally gcd(g,Q)=1), the integrality congruence furnished by this relation is already implied by the corrected near equation modulo Q: multiply kP−mQ−l=0 by W and use S C1≡−P W mod Q to obtain S k C1+l W≡0 mod Q, then divide g when it is a unit. With gcd(Q,W)=1 it is equivalent to the original near congruence in the unscaled chart. If g shares factors with Q, the divided chart may impose extra divisibility (not used here); the generic g=1 case has no independent density test. Thus a new average over the actual reduced form or residue is needed.

## 3. Denominator residue and exact completion; limit of the naive count

The scaled form has an extra arithmetic congruence modulo s. Its values on u,w satisfy U_ab≡U_ac≡−t mod s, and their polynomial cross coefficient 2t+m0 a≡2t mod s. Therefore
    Q0(A1 u+B1 w)≡−t(A1−B1)² mod s
for all integers A1,B1, even at the prime 2. Since det(u,w)=a gives a(1,0)=y u−x w after reduction, in particular
    a² r≡−t(x+y)² mod s.
For e≠0, g divides e and t=s+e/g. Hence
    s | a² r+(e/g)(x+y)².
This is a nonzero polynomial-height integer in the hard near boxes: the second-coordinate widths from positive reduction give (x+y)²≪A r/(s M) on B≈C, while |e|≲X^ν B², so the ratio of the correction term to a²r is O(X^ν B/(K A²))=o(1). Thus fixing the row pair x,y and a,r,e,g determines s up to divisor-many choices, rather than summing all s.

For clarity use P2=xy≠0, Z=u1 y+x w1, Y=r Z+B0 P2. The usual bilinear completion with scalar pairing t now reads
    (3m0 P2−r a)²+3Y²=4r²a²+12r tP2−12k0 tP2².
It is an exact identity obtained from u1 y−x w1=a and the real cross pairing t+m0 a/2. Inserting m0=s m,k0=s k,t=s+e/g also gives the positive ternary norm
    k(3s m P2−r a)²+3kY²+3(2kP2 s−r+kP2 e/g)²
       =4k r²a²+3(r+kP2 e/g)².
This is a possible representation problem for further research; no saving is inferred just from its positivity.

The simple completion/divisor method cannot by itself reach the near-count target. For illustration, take dyadic s≈B/g, r≤R and B≈C. As above x,y are both nonzero: if a primitive vector had second coordinate zero its norm would be r, incompatible with U_ab,U_ac≫sM while r≲sM. Widths give |P2|≪A R/(s M) and hence R/s≫K on any occupied shell. For fixed a,r,k,e,g,P2 and divisor pair x,y, the congruence above gives divisor-many s. Then t,k0 are fixed; the positive Eisenstein norm completion gives divisor-many possibilities for m0,Y (zero RHS gives only the zero coordinates). The gcd-free recovery of B0 works here because gcd(x,y)|a and any prime dividing gcd(x,y) and r would divide the pairing t, impossible under gcd(a,t)=1. In detail, the determinant equation gives Z an arithmetic progression of step 2P2/gcd(x,y), so for fixed Y integral B0 values in |B0|≤r are at most three, as in the original elementary chart. C0 of the form is then fixed by its discriminant, the norms recover b,c via h_a0≠0, and the original m,k,S are determined. All divisor bounds are uniform over these polynomial-height labels.

Summing r≤R, a~A, |P2|≪A R/(sM), e≤E, divisor-many g|e, and k with weight 1/k, gives at best this simple upper estimate (per dyadic s)
    X^epsilon E A² R²/(s M).
Writing R0=R/s, it is X^epsilon E A² s R0²/M. The desired near count scale is A E, so this estimate reaches it only if R0²≲K/s. But the occupied width condition already requires R0≫K, incompatible for growing K and integer s≥1. In this precise sense, even eliminating explicit denominator enumeration does not make this particular elementary completion count sufficient. This is a barrier of that bound, not a counterexample to any genuine near-Korselt estimate and not a proof that every scaled-ideal approach must fail.

The main remaining possibility is a genuinely averaged arithmetic count for the deformed forms or a stronger signed transfer that does not pay the separate residual/denominator ranges. The restricted small relative-kernel and absolute-kernel bounds are proved separately; no generic large-kernel count is asserted here.


Independent mathematical audit: FULL PASS of the exact rational restoration, scaled integral primitive chart under gcd(a,t)=1, rank-one congruence and scaled completion including its stated counting barrier. External human peer review pending. This is structural, not a generic count.

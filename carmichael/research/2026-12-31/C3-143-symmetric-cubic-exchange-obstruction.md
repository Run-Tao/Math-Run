# Symmetric fixed-(m,k) cubic chart and exchange obstruction

Independently AI-cross-audited mathematical record, 31 December 2026. Exact algebra and counterexample only; no claim of a new counting bound or of impossibility of arbitrary birational recurrences.

## 1. The symmetric chart

For positive integers a<b<c,m,k in the complete normalized equation
kabc=m(ab+bc+ca)+a+b+c
with a,b,c pairwise coprime, put

    x=ak−m, y=bk−m, z=ck−m,
    D=m²+k, E=2m³+3mk.

The original equation implies xbc=(am+1)(b+c)+a>0, so x,y,z are positive, distinct and ordered. They are all congruent to −m modulo k. Expanding their product gives

    xyz=k³abc−k²m(ab+bc+ca)+km²(a+b+c)−m³
       =(k+m²)k(a+b+c)−m³
       =D(x+y+z)+E.

Conversely, fix positive m,k. If positive distinct ordered x,y,z satisfy this cubic and all are congruent to −m modulo k, the recovered a=(x+m)/k, b=(y+m)/k, c=(z+m)/k are positive integers. Reversing the expansion yields the original normalized equation. Pairwise coprimality on a,b,c must still be imposed. The resulting identity is valid for the primality-relaxed full count.

For each such point xy>D, xz>D,yz>D: e.g. z(xy−D)=D(x+y)+E>0. The exact factor identity

    (xy−D)(xz−D)=D x²+E x+D²

follows by expansion. In normalized variables, xy−D=k(abk−m(a+b)−1) and

    D x²+E x+D²=k²(a²(m²+k)+am+1).

The discriminant of the quadratic D x²+E x+D² is

    E²−4D³=−k²(3m²+4k).

Thus the chart is naturally related to the discriminant in the earlier Gram-form approach. Fixing x yields a positive-divisor count in y,z. Finiteness of each fixed-(m,k) relaxed fiber also follows without a size cutoff: for x≤y≤z,

    x²/3 ≤ xyz/(x+y+z)
          =D+E/(x+y+z) ≤ D+E/(3x),

so x³≤3Dx+E, then the displayed divisor factorization gives finitely many y,z.

## 2. Why the immediate exchange is not Vieta jumping

This cubic is linear in each variable with nonzero positive coefficient when the other two variables are held fixed. Thus there is exactly one possible value of that variable at fixed D,E; there is no second root in the sense of Vieta jumping.

The tempting positive integer exchange x'=yz−D obeys

    x x'=D(y+z)+E,
    x' z x=D x'+D z²+E z+D².

The second identity is not the same symmetric cubic with coefficients D,E. Replacing x by x' and leaving y,z fixed could preserve the equation only if x'=x. Moreover x'≡0 mod k, whereas every canonical coordinate is ≡−m mod k. If k does not divide m, the exchange cannot preserve the same fixed-(m,k) arithmetic fiber.

Suppose we instead ask whether the three positive integers x',y,z can recover a new canonical pair m',k' (even allowing the coefficients D,E to change). For any distinct positive integers X,Y,Z, a necessary exact recovery test is

    k' | gcd(Y−X,Z−X),    m' ≡ −X mod k',
    2m'^3+(X+Y+Z)m'^2+3k'm'+k'(X+Y+Z)−XYZ=0.

Every positive divisor k' of the nonzero difference gcd admits at most one positive real solution m' of this strictly increasing cubic; it must be an integer satisfying the residue condition. Further, (X+m')/k', etc., must be positive ordered distinct pairwise coprime integers. Reversing the chart shows these conditions are also sufficient for a normalized complete-equation tuple (primality still separate).

For the proposed exchange x'=yz−D, the new common residue condition implies gcd(k,k') divides m, because x'−y ≡ m mod k. In particular if gcd(m,k)=1 and k>1, a successful new k' must be coprime to k. Preserving k at all would require k|m. Preserving m but changing k' is also generally impossible: reduce the new cubic with m'=m modulo original k. Its product is zero modulo k, its sum is −2m modulo k, so the right side is congruent to m k'. Thus k|m k'. Together with gcd(k,k')|m this forces k|m² by prime valuations. For all pairs with k not dividing m², any successful such exchange would have to change both m and k.

## 3. Actual counterexample to a universal natural mutation

The Carmichael number 561=3·11·17 has m=2, a=1,b=5,c=8, k=3. In the chart x=1,y=13,z=22, D=7,E=34. The largest-coordinate exchange gives z'=xy−D=6. It decreases the maximum of the three coordinates, but gives unordered triple {1,6,13}.

The gcd of its differences is gcd(5,7,12)=1, hence any recovered canonical parameters must have k'=1. Its product is 78 and sum is 20. The required right-hand side as a function of positive integral m' is

    20(m'^2+1)+2m'^3+3m'.

It is strictly increasing, equals 45 at m'=1 and 122 at m'=2, so never equals 78. Consequently the proposed exchange does not recover *any* canonical complete-equation triple here, even allowing both m,k to change. In the same fixed-(m,k) cubic the other two coordinates cannot be adjusted by the naive one-variable replacement, either: with z'=6 the pair (x,z') has product below D, and with (y,z') the remaining coordinate would be 167/71, not an integer.

This refutes a universal height-decreasing mutation of this immediate exchange form. It does not rule out a different simultaneous birational transformation, a correspondence to a larger arithmetic family, or a counting/descent method changing more than one coordinate with a provable integral recovery mechanism. A proposed recurrence should be tested against the exact divisibility/cubic recovery filter above before being used in an endpoint argument.

[Symbolic Lean verification](C3SymmetricCubic.lean) proves the symmetric-chart polynomial identity, factor identity, and immediate exchange identity for universally quantified integer parameters, as well as the explicit finite 561 example. Lean 4.19.0 compiled all four declarations successfully (exit 0). The congruence and monotonicity arguments are mathematical proofs above, not included in these Lean declarations.

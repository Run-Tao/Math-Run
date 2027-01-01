# Signed fourth-sector estimate with two strong singleton shares

January 1, 2027. Refinement of the large pair gcd progression theorem. It now controls all actual high short-product fourth modulus tuples with at least two strong singleton shared gcds, at the top balance scale. The new point is to retain separately the shared divisors of the two remaining moduli in the rational mean square. It does not require either of those two divisors to be bounded.

## 1. Statement

Use the same actual smooth pulse-comb normalization as in the large pair gcd note: Q=TK, X_0=T²Y, q_i~Q, signed numerator bands b_i~K, coefficients O(1/K), and Y≫K² by a fixed power. Repeated fractions are grouped only in the ordinary second moment below. Let a selected fixed modulus-only mask satisfy
    d=(q_1,q_2)≍d_0,
    L_0=[q_1,q_2],
    u_3=(q_3,L_0)≍U_3, u_4=(q_4,L_0)≍U_4,
where d_0,U_3,U_4≥1 and U_3,U_4≤cT, with a sufficiently small absolute c depending on the fixed support constants. Additional masks may depend on the true modulus tuple or on the remaining two numerator labels b_3,b_4, but not on the progression variable x or on arbitrary first-pair numerator frequencies b_1,b_2.

The selected signed fourth contribution has the bound
    ≪_eps X^eps T(1+T/d_0)
       [ X_0 T / sqrt(U_3 U_4) + Q⁴/(d_0 U_3 U_4) ].        (1)
In particular it meets X^eps X_0 T² whenever
    d_0 sqrt(U_3 U_4) ≳ T,   Y≳K⁴.                          (2)
If d_0≥T the earlier large pair gcd theorem already suffices, without any restriction on the remaining shares. Thus the nontrivial range for (2) is d_0≤T.

As in the earlier note, first fix fractional x coordinate theta∈[0,1), write x=x_0+theta, sum over integer x_0, and integrate theta last; all constants are uniform in theta. Smooth factors in x and the separated actual smooth numerator weights are allowed with fixed-order normalized derivative bounds.

## 2. Actual signed progression and retained divisors

Expand only the first two factors in the physical Schwartz pulse representation. For each q_1,q_2 the number of compatible principal shifts r_1,r_2 is
    ≪_eps X^eps T(1+T/d_0).
Indeed r_i are restricted to |r_i|≲T X^zeta after negligible tails, and the second shift belongs to a single residue class modulo d. Each compatible pair determines a true CRT progression x_0=x_*+L_0 v. Set H=X_0/L_0≫1, since L_0≲Q²/d_0 and Y≫K².

For each fixed remaining numerator/modulus pair, smooth Poisson in the integer v variable gives the absolute bound for the SIGNED progression integral
    ≪_J H K^(-2) (1+H ||L_0 (b_3/q_3 ± b_4/q_4)||)^(-J).
The arbitrary offset x_* is harmless here, and the smooth x coefficients have fixed normalized derivative bounds on the v/H scale. Use the positive Fejér majorant at dyadic inverse-length scales established in the large pair gcd note.

Before dropping the remaining mask, split it according to its exact divisors u_i=(q_i,L_0). For fixed u_3,u_4|L_0, enlarge the remaining moduli to ALL q_i divisible by u_i, still in their comparable intervals. This is legitimate only after the signed progression sum and its pointwise nonnegative Fejér majorant. The exact gcd condition, all other conditions on the remaining modulus tuple, and all allowed b_3,b_4 masks may now be discarded. Reflect the second frequency band if necessary. Choose a common nonnegative smooth envelope
    w(q,b)=C K^(-1) chi_1(q/Q) chi_2(b/K)
on both comparable signed bands. For every integer g define
    D_g(z)=sum_{q~Q: g|q} sum_{b~K} w(q,b) e(z b/q),
where the b sum includes the reflected band. Each Fejér Fourier term of the enlarged sum factors as D_{u_3}(t L_0) times the conjugate of D_{u_4}(t L_0). Taking absolute values, summing the convergent Fejér scale weights, and then summing the divisors yields
    ≪_eps X^eps sum_{u_3|L_0,u_3≍U_3; u_4|L_0,u_4≍U_4}
                      sum_{|t|≤CH} |D_{u_3}(tL_0) D_{u_4}(tL_0)|.    (3)
The product need not be pointwise nonnegative; the absolute value is taken only after the positive majorant has factorized. In particular (3) does not assume independence of the two right-hand factors.

## 3. A divisor-scaled rational mean square

When g≤cT and z=g z′, write q=gn and
    D_g(g z′)=sum_{n~Q/g,b~K} w(gn,b)e(z′ b/n).
The reduced fraction p/e lies in a fixed signed frequency range of size O(g/T), with e between c′T/g and C Q/g. By choosing c sufficiently small these frequencies occupy a short circular interval; distinct reduced fractions have circular distance ≫(Q/g)^(-2). The grouped coefficient is
    O(Q/(g K e))=O(T/(g e)),
as follows by counting common multipliers. There are O(1+eg/T) possible reduced numerators for each e. Consequently
    sum_{p/e} |grouped coefficient|²
       ≪ sum_{e≥c′T/g}^{C Q/g} (1+eg/T) T²/(g²e²)
       ≪ X^eps T/g.
The discrete rational large sieve over |z′|≤CX_0/g therefore gives
    sum_{|z′|≤C X_0/g} |D_g(gz′)|²
       ≪_eps X^eps [X_0/g+(Q/g)²] T/g
       ≪_eps X^eps X_0 T/g².                               (4)
The second estimate uses Y≫K², so X_0≫Q². This is a genuine ordinary second moment. Also |D_g(0)|≪Q/g directly by the support and the weight.

Now sum (3) over first-pair moduli q_1,q_2 and their compatible shifts. The number of ordered pairs with prescribed L_0 is divisor-bounded, and the uniform maximal shift factor is that in §2. For the nonzero t contribution, use Cauchy on the index set (L_0,t,u_3,u_4) in (3). For either side i=3,4 the other divisor u_j permits only divisor-many choices for each L_0. Fix g=u_i; since g|L_0 and t≠0, z′=t L_0/g is a nonzero integer with |z′|≲X_0/g. Each z′ has divisor-many representations (t,L_0/g), so by (4)
    sum_{g≍U_i} sum_{L_0: g|L_0} sum_{0<|t|≤CX_0/L_0}
                       |D_g(tL_0)|²
       ≪_eps X^eps X_0 T sum_{g≍U_i} g^(-2)
       ≪_eps X^eps X_0 T/U_i.
Taking the geometric mean of the two bounds gives X^eps X_0 T/sqrt(U_3 U_4). Notice that keeping the true divisibility by g before applying the mean square is essential.

For t=0, the term for each divisor pair is O(Q²/(U_3 U_4)). There are divisor-many pairs of divisors of L_0 and O(Q²/d_0) possible positive L_0; thus the total is ≪X^eps Q⁴/(d_0 U_3 U_4). Multiplication by the first-pair shift factor proves (1).

For d_0≤T the first term of (1), divided by X_0 T², is ≪T/(d_0 sqrt(U_3 U_4)); the second term divided by X_0 T² is ≪(K⁴/Y) T²/(d_0² U_3 U_4). Both are bounded under (2).

## 4. Application to two strong and two weak singleton shares

For every true modulus tuple define the singleton shared gcd
    g_i=(q_i,[q_j:j≠i]).
Let q_1,q_2 have g_1,g_2≥c_s T for a fixed c_s>0, while q_3,q_4 have g_3,g_4<c_s T, with c_s chosen small enough for the short frequency condition in §3. Then u_i=(q_i,L_0) divide g_i for i=3,4, and
    (g_1g_2)/d² | [u_3,u_4],       d=(q_1,q_2).              (5)
To see this prime by prime, let e_1≥e_2 be the valuations in q_1,q_2. The valuation of d is e_2. The second singleton gcd already has valuation e_2. Any gain in the first above e_2 can only come from q_3 or q_4 and is bounded by min(e_1,max(e_3,e_4)), which is exactly the valuation of [u_3,u_4]. If e_1=e_2 neither gains. Thus the valuation of the left side of (5) is nonnegative and no greater than that of the right.

It follows that d sqrt(u_3 u_4)≥sqrt(g_1g_2)≳T. Choose dyadic ranges for d,u_3,u_4, incurring only logarithmic losses, and use (1)–(2). This deletes the entire class with exactly two strong singleton shares and two weak singleton shares, even when both weak shares grow by powers of T. Cases with d≳T also follow directly from the earlier theorem. With the independently proved all-strong and one-weak sectors, every modulus tuple with at least two strong singleton shares now meets the true mixed fourth target X^eps X_0 T² at Y≳K⁴. Select the strong pair in a fixed order if disjoint masks are desired; all applied masks are modulus-only.

No generic theorem is asserted when three or four singleton shares are weak. In particular genuinely pairwise coprime tuples remain outside the argument, and no signed cancellation of arbitrarily masked first-pair numerator coefficients has been used.

Independent mathematical cross-check passed the fixed-factor progression, retained divisor masks, scaled rational large sieve, discrete divisor Cauchy, zero-mode count and primewise relation. Internal AI review, not human peer review.

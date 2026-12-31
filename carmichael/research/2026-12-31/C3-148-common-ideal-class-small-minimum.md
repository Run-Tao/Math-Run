# Common ideal class lattice triangle: restricted reduced-minimum count

Independently AI-cross-audited restricted theorem, 31 December 2026. This theorem is restricted to a fundamental discriminant and norm values coprime to it, and a small reduced minimum. It is not a global exponent. The algebra below elaborates the earlier norm-one torus recasting.

Fix actual pairwise coprime normalized a<b<c,m,k, D=m²+k, Delta=3m²+4k, omega=(m+i sqrt(Delta))/2, A_t=1+t omega. Suppose -Delta is the fundamental discriminant of its imaginary quadratic field, and

    gcd(Delta, Norm(A_a) Norm(A_b) Norm(A_c))=1.

The order Z[omega] is then the maximal order O. The complete equation gives positive integers U_ab=abk−m(a+b)−1, U_ac,U_bc, and

    A_a A_b=−U_ab conjugate(A_c), cyclically.

Define oriented integral edge ideals I_ab=gcd((A_a),(conjugate(A_b))), I_bc, I_ca (min prime-ideal valuations). Away from Delta, A_t is coprime to its conjugate: a prime ideal common to both divides t(omega−conjugate(omega)), and cannot divide t since A_t=1+t omega. Under the stated norm-coprimality hypothesis all supported primes are away from Delta; inert primes cannot occur, and each A_t uses at most one orientation at a split prime. The real product condition balances the sum of valuations on the two orientations. With three vertices, this means exact disjoint pairing of opposite orientations, allowing one vertex's valuation to split between the other two. Consequently

    (A_a)=I_ab conjugate(I_ca), (A_b)=I_bc conjugate(I_ab),
    (A_c)=I_ca conjugate(I_bc),

and Norm(I_ab)=U_ab, Norm(I_bc)=U_bc, Norm(I_ca)=U_ac. For the edge norm identity, at a split prime with A_a positive orientation exponent r and A_b opposite orientation exponent s, the product-real balance forces A_c to account for their difference. The element identity A_a A_b=−U_ab conjugate(A_c) then gives v_p(U_ab)=min(r,s), exactly the edge ideal norm exponent. If the two vertices have the same orientation or either exponent is zero, both quantities are zero. This proves the assertions primewise.

Thus the three integral ideals share a class. Fix one integral representative I of that class and write

    I_ab=(z1)I, I_bc=(z2)I, I_ca=(z3)I,

where z1,z2,z3 lie in I^{-1} because the edge ideals are integral. Since I conjugate(I)=(Norm I), the principal decomposition shows that A_a and Norm(I) z1 conjugate(z3) differ by a unit. Here Delta>=7 (m,k positive), so units are ±1. Change a generator sign if necessary to obtain

    A_a=Norm(I) z1 conjugate(z3).

This does not affect any ideal or norm. The other two identities carry the remaining signs; they are not needed for this count.

Choose a Z-basis e1,e2 of I^{-1} so that the norm form

    Q(u)=Norm(I)|u1 e1+u2 e2|² = r u1²+B0 u1u2+C0 u2²

is reduced: |B0|<=r<=C0, with discriminant -Delta. It is integral since for z in I^{-1}, zI is an integral ideal, whose integer norm is Norm(I)|z|². It is primitive (fundamental discriminant precludes a common coefficient factor; at 2 dividing all coefficients by 2 would give an invalid discriminant 2 or 3 mod 4). Its discriminant follows from covolume(I^{-1})=sqrt(Delta)/(2 Norm I), and the determinant of the real Gram matrix is Norm(I)^2 times the square of this covolume. Reverse a basis sign if necessary to ensure Im(e1 conjugate e2)=+sqrt(Delta)/(2 Norm I); reduction bounds survive. Choose one reduced oriented form per class, or count all reduced forms as an upper bound; each tuple has at least one such representation.

Since B0 has the same parity as m, the integral nonsymmetric bilinear matrix

    H = [[r,(B0−m)/2],[(B0+m)/2,C0]]

has determinant (Delta+m²)/4=D. In integer coordinates, the product Norm(I) z1 conjugate(z3) equals u^T H w + omega det(u,w), where u,w are coordinates of z1,z3: the symmetric real product contributes the norm bilinear form, its imaginary part is sqrt(Delta)/2 det(u,w), and subtracting m/2 det gives the constant coefficient in basis 1,omega. Hence the exact positive-product identity gives

    u^T H w=1,    det(u,w)=a,
    Q(u)=U_ab,    Q(w)=U_ac.

The norm equalities follow from ideal norms, not an assumption on geometric angles. In particular u,w are primitive because their bilinear integer pairing is one. The original positive edge identities give U_ab=(mab+a+b)/c ≍ MAB/C and U_ac=(mac+a+c)/b ≍ MAC/B on dyadic boxes.

## Restricted count

For fixed m,k and a reduced form with minimum r, fix integer second coordinates u2,w2. The bilinear pairing one has the exact factorization

    (2r u1+(B0+m)u2)(2r w1+(B0−m)w2)=4(r−D u2 w2).

Indeed multiplying u^T H w=1 by 4r and expanding the left product leaves coefficient B0²−m²−4rC0=−4D on u2 w2. The right side is a nonzero integer: 0<r<=sqrt(Delta/3)<D (the last inequality follows directly m,k>=1), and u2w2 is integral. All quantities have polynomial height. Thus fixing u2,w2 yields divisor-many u1,w1, uniformly with X^epsilon loss.

A reduced form satisfies Q(u)≫r u1²+C0 u2², C0>=Delta/(4r)≫M²/r for k≪M/A. Hence

    |u2| ≪ sqrt(A r B/(M C)),    |w2| ≪ sqrt(A r C/(M B)).

Number of pairs of second coords is at most

    O(1 + sqrt(A r C/(M B)) + A r/M),

since B<=C. Recover a=det(u,w), U_ab=Q(u), U_ac=Q(w); then h=ak−m and p0=am+1 are determined, b=(U_ab+p0)/h, c=(U_ac+p0)/h. Thus each pair determines at most one actual tuple. No need to count the third vector. Multiple class/basis representations cannot harm the upper bound because every counted pair determines a unique tuple.

Reduced forms with r<=R are O_epsilon(R X^epsilon): for fixed r, discriminant condition B0²≡−Delta mod4r and |B0|<=r yield O_epsilon(X^epsilon sqrt(gcd(r,Delta))) roots (standard prime-power quadratic root count; p=2 bounded extra constants), with C0 fixed. Summing by divisor expansion gives R sum_{d|Delta} d^(-1/2) X^epsilon. All estimates uniform in the polynomial-height discriminants.

Finally sum M choices of m and O(K) of k. For the indicated norm-coprime fundamental-discriminant sector with common reduced class minimum r<=R,

    N_sector <<_epsilon X^epsilon M K R
                  (1+sqrt(A R C/(M B))+A R/M).

In balanced B≈C this simplifies to MK R(1+AR/M). At original T35 critical power scales A=T4,M=T7,K=T3,B=C=T5 it is strictly below T12 for R<=T^(2−delta). At balanced endpoint T21 scales A=T3,M=T4,K=T1,B=C=T3 it is strictly below T7 for R<=T^(3/2−delta). The explicit strict margins persist in small logarithmic neighborhoods. The prior C3-60 Gram determinant ah and reduced minimum are not the same as this quadratic-field form discr -Delta, so this is a different restricted exclusion. It does not remove generic common-class minimum r comparable to M, nor any tuples failing the fundamental/norm-coprime hypotheses. No complete endpoint estimate follows.

A general-scale complementary condition for this method is MK R(1+sqrt(AR C/(MB))+AR/M)<=M(ABC)^(1/3). Substituting K≈M/A shows the required upper R is much smaller than generic M on the hard region. A new upper bound for high reduced minima or a genuinely stronger pairing count is still needed.


**Scale qualification.** In a balanced hard box with \(AB/C\) growing by a positive power, \(u_2=0\) would imply \(u_1=\pm1\) by the bilinear pairing, hence \(Q(u)=r\ll M\), incompatible with \(U_{ab}\asymp MAB/C\gg M\). Thus the second-coordinate bound itself forces \(r\gg MC/(AB)\). In the historical T35 scales this is \(r\gg T^3\); the stated T35 cut \(r\le T^{2-\delta}\) is in fact an empty sector, not a nontrivial count of existing solutions. At balanced T21 scales the necessary lower threshold is of order \(T\), so the interval up to \(T^{3/2-\delta}\) is not ruled out by this observation. The quantitative formula remains valid; its utility must be judged against this feasibility condition.

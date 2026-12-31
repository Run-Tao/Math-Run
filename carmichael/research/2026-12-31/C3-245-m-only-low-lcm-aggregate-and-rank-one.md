# C3-245 — Actual low-lcm aggregate triple deletion and a rank-one resonance structure

Research note, 31 December 2026. The low-lcm aggregate bound below is unconditional for the actual m-only sample, not a bound for a generic low-gcd triple. It does not require common resonance or extra k-integrality. The separate rank-one theorem explains non-common-resonance choices in the small-lcm family, and the exact entropy-equality full-k application proves a subpower fixed-triple sector. None of these establishes C3 at the endpoint.

## 1. Exact common inverse representation

Use actual ordered coprime b,c, q=bc near Q=BC, s=b+c, B~C, and three distinct ordered a_i near A with A≲B. Each a_i is coprime to q and has an actual m-only neighbor value m_i positive in one fixed interval of scale M, M<<Q:

    m_i+bar a_i congruent to -bar s mod q.

There is at most one m_i for each a_i,q,s in these ranges. All heights are polynomial in X. Set

    L=lcm(a_1,a_2,a_3,s),
    c_i=L/a_i+L/s.

The integer q is a unit modulo L. Choose its common inverse t modulo L (positive representative 1<=t<L in occupied growing boxes), and put n=(qt-1)/L, an integer. Because L n=qt-1 is -1 modulo q,

    n c_i = (qt-1)(1/a_i+1/s) congruent to -bar a_i-bar s mod q,

where either fraction on the right is interpreted in the unit group modulo q (the left expression is an integer). Therefore there are integers z_i, not assumed zero, such that

    m_i=n c_i-q z_i.

Define w_i=t c_i-L z_i. Then exactly

    q w_i=L m_i+c_i,           0<w_i<<L M/Q,
    c_i~L/A.

The positive sign follows from positive m_i and c_i. The last comparison uses A≲B and fixed dyadic constants. In particular q divides L m_i+c_i for every i. This exact identity requires neither factorization statistics nor a small common t assumption.

## 2. Unconditional low-lcm aggregate deletion

For any threshold L_max of polynomial height, let T_lowL count ordered triples of distinct actual m-only neighbors in ordered actual factor-pair labels, with lcm(a_1,a_2,a_3,s)<=L_max. Then

    T_lowL <<_epsilon X^epsilon M L_max.                  (1)

Proof: fix L<=L_max. Each of a_1,a_2,a_3,s is a divisor of L, giving at most tau(L)^4 ordered labels (overcounting harmlessly, retaining distinctness if desired). Fix also m_1 in its interval, O(M) possibilities. The positive nonzero integer L m_1+c_1 of polynomial height has q as a divisor. Thus there are only X^epsilon possible q and ordered factor pairs b,c (with actual sum s if one retains it). For fixed q,s,a_i the other m_i, if present, are uniquely determined in their intervals of length <q. No extra M factor is introduced for them. Summing L proves (1). This simple bound does not need the rank-one theorem of section 3.

Take L_max=C A Q/M with any fixed positive constant C (integer rounding harmless on the hard scales). Then

    T_lowL <<_epsilon X^epsilon A Q.

In the triple-moment transfer of [C3-242](C3-242-m-only-high-mutual-gcd-fiber-pruning.md), one may split the remaining ordered distinct low-mutual-gcd and low-gcd(a_i,s) triples into those with lcm<=L_max and the complementary high-lcm class. For each remaining fiber, the count of such permitted triples dominates a fixed multiple of the cube of its degree, as proved there; it is not asserted that every fiber consists solely of low-lcm triples. Hölder and (1) give an additive contribution at most

    Q^(2/3) (A Q)^(1/3) = A^(1/3) Q.

At balance (A,B,C,M)=(T^3,T^3,T^3,T^4) this is T^7. On the adjacent ray A=T^(3-delta), B~C=T^3, M=T^(4+delta/3), this is T^(7-delta/3), strictly below T^7 for fixed delta>0. At historical T35, A=T^4,Q=T^10,M=T^7, this is T^(34/3), below T^(35/3). The lcm cutoff has scale B^(5/3) at balance, T^(5-4delta/3) adjacent, and T^7 at historical T35.

Thus all these low-lcm triples are unconditionally harmless in the actual aggregate triple route. The residual OPEN LT3 target is only for distinct triples with large lcm>L_max as well as the two gcd masks of the previous note. The sufficient high-lcm aggregate bound remains O(X^epsilon A^3), although the low-lcm additive contribution already has its own endpoint-compatible bound.

## 3. Rank-one structure at small lcm, including non-common resonance

This theorem is separate from (1). If

    L <= c0 A Q/M

for a sufficiently small fixed c0 depending only on the dyadic comparison constants, every actual m-only triple from section 1 has all its z_i exactly proportional to the c_i. Indeed

    L(c_i z_j-c_j z_i)=c_j w_i-c_i w_j,

and the right hand side is O(L^2 M/(A Q))<L by choice of c0. Hence the displayed integer minors vanish. Put c=gcd(c_1,c_2,c_3)>0 and C_i=c_i/c, so gcd(C_1,C_2,C_3)=1. The exact proportionality and the integer z_i imply z_i=C_i z for one integer z (the common rational ratio has denominator dividing the gcd, or use Bezout).

Define

    r=c t-L z,       N=c n-q z.

Then the complete identities are

    m_i=C_i N,
    w_i=C_i r,
    q r=L N+c,
    h_i=((a_i m_i+1)s+a_i)/q=(a_i+s)r/c.

The first two show N,r are positive. To verify the h_i identity without any assumption that L divides a_i s, use
    (a_i s)c_i=L(a_i+s)
and expand the original numerator with m_i=n c_i-q z_i and L n=qt-1; it equals q[t(a_i+s)-a_i s z_i], giving the result.

Thus actual nearby congruences in this lcm range necessarily have a common RATIONAL resonance parameter r/c, even if the original representative t was large and the integers z_i nonzero. The extra k condition, if imposed, becomes

    a_i | C_i N + (a_i+s)r/c,
    k_i=(a_i+s)( (q+a_i s)r-c )/(c a_i^2 s),

where the displayed rational expressions are exact for actual integer variables. No general small-codegree claim follows merely from these identities. A larger-lcm rank compression observation is that z=(z_1,z_2,z_3) lies at perpendicular distance O(M/Q) from the line through the integer vector (c_1,c_2,c_3), and |z|=O(L/A) for canonical t. Therefore if L/A times (M/Q)^2 is sufficiently small, every determinant formed by three vectors selected from the fixed c-vector and the candidate z-vectors vanishes (expand using at least two transverse errors); thus their span, for fixed labels a_i,s, has dimension at most two. Counting the nonparallel classes in this medium-lcm range is not proved.

## 4. Exact entropy-equality family with full k, no common-resonance assumption

Consider pairwise coprime positive g,u,v,w, all comparable to T=B^{1/3}, with u,v,w distinct. Fix

    a_1=g u v,   a_2=g u w,   a_3=g v w,   s=u v w,
    L=g u v w.

All a_i,s~B, L~B^{4/3}, M~B^{4/3}. Thus section 3's strict rank-one threshold applies for large B. In this family c_1=g+w, c_2=g+v, c_3=g+u. The exact identities for arbitrary (possibly nonzero) z_i give

    m_1=((g+w)/c) N,
    h_1=u v ((g+w)/c) r,
    k_1=((g+w)/c)(N+u v r)/(g u v),

and the cyclic versions omitting v or u. Here c=gcd(g+w,g+v,g+u).

Suppose all three extra k-integrality conditions hold. Because each c_i is a unit modulo g, so are c and c_i/c. Also q r=L N+c gives gcd(r,g)=1. Reducing the three k-integrality conditions modulo g shows respectively

    N+u v r = N+u w r = N+v w r =0 mod g.

All u,v,w,r are units modulo g, so u≡v≡w mod g. Since u,v,w are distinct and comparable to g, their nonzero differences have the form v-w=g j with 0<|j|<<1 (and cyclic versions). The integer c divides v-w and is coprime to g; hence c divides j and is O(1).

Now reduce the first and second k conditions modulo u. They imply

    u | ((g+w)/c) N,    u | ((g+v)/c) N.

Consequently u / gcd(u,(g+w)/c,(g+v)/c) divides N. The denominator divides (v-w)/c=g j/c; because u is coprime to g and c|j, this gcd is O(1). The cyclic versions give analogous divisors from v and w. The three reduced divisors are pairwise coprime, and their product is comparable to s=uvw. Therefore N is a positive multiple of a fixed integer comparable to s. On the other hand m_i~M and c_i/c~T with c=O(1) imply N~M/T~B~s. There are only O(1) possible N for the prescribed g,u,v,w.

Finally q r=L N+c is a positive fixed integer for each such N, so there are only X^epsilon choices of q,r and of actual factor pairs b,c. The original m_i, if present, are unique. For a fixed prescribed ordered a_1,a_2,a_3 of this exact form, g is their triple gcd and u,v,w are determined by their respective pair gcds divided by g; s is then fixed. Thus their common-neighbor codegree with all three k-integrality conditions is subpower throughout this exact entropy-equality family, even when the original z_i were nonzero. This removes the common-resonance assumption in the exact family. It does not establish uniform codegrees for general higher lcm or general entropy-deformed labels; those remain separate arithmetic questions.


## 5. Compress rational resonance classes; every retained pair has high pair-lcm

The rank-one proof of section 3 works just as well for TWO distinct neighbors, with L_2=lcm(a_i,a_j,s) and the same threshold c0 A Q/M. It then forces m_i/c_i=m_j/c_j. Equivalently the two neighbors have equal positive rational resonance value

    D(a,m;s)=m/(1/a+1/s)=m a s/(a+s).

For a fixed fiber (q,s), each fixed rational D has at most X^epsilon actual a-neighbors, even without the extra k condition. In fact write D=P_0/R_0 in lowest positive terms. Then

    (R_0 m s-P_0) a=P_0 s.

The right hand side is a positive integer of polynomial height (both P_0,R_0 have polynomial height since they arise from one neighbor). Thus a is a positive divisor of P_0 s, and m is uniquely determined once a,s,D are fixed. This proves the subpower multiplicity bound.

We may therefore choose one representative neighbor in each distinct D class of each actual fiber, by any fixed deterministic rule, losing at most X^epsilon in its total degree. Every two distinct representatives necessarily satisfy

    lcm(a_i,a_j,s)>c0 A Q/M,

since otherwise the pair version of the rank-one argument would force equal D. The unconditional high-gcd(a,s) neighbor removal and high-mutual-gcd fiber pruning remain valid for subsets of neighbors, so one may apply them before or after the representative selection with the same power bounds. The remaining sufficient aggregate triple target can be restricted to distinct D representatives with this high pair-lcm condition for ALL three pairs, in addition to the two gcd masks and high triple-lcm condition. It is still OPEN: pair-lcm separation does not itself give a common-neighbor count. The selection may depend on the actual fiber, and no artificial random independence of its representatives is assumed.

**Internal review:** the aggregate and rank-one results passed independent complete proofs by two review lanes and the coordinating reviewer. The exact entropy-equality full-integrality proof and the pair-compression corollary were independently checked. No human peer review. The higher-lcm rank-two counting problem and the global 1/3 endpoint remain open.

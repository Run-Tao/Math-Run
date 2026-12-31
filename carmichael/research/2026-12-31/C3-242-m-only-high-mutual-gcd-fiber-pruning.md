Independent AI cross-audit: passed on the unconditional heavy-fiber bound, divisor count and low-gcd ordered-triple conditional transfer. The aggregate LT3 target remains OPEN; no global improvement is asserted.

# Actual high-mutual-gcd fiber pruning and a low-gcd aggregate triple target

Internal note, 31 December 2026. The high-mutual-gcd pruning below is unconditional for the actual m-only sample. The remaining low-gcd aggregate triple bound is OPEN. The fixed-a multiple-codegree counterexample with a common g of size A motivates this restriction, but does not disprove the restricted target.

## 1. Setup and elementary pair count

Use actual ordered coprime b,c of scales B,C with B~C, q=bc~Q=BC, s=b+c, and a~A. An actual m-only neighbor a is a positive integer coprime to q for which there is an integer m in a fixed interval of length O(M), with M<<Q, satisfying

    m+bar a congruent to -bar s mod q.

There is at most one such m for each (a,b,c) for sufficiently large hard scales. Let R_e count the neighbors for the edge label e=(b,c); retain these labels even if products q repeat. There are O(Q) labels, and each integer q has divisor-many factor labels. Write J=AM/Q>=1 and suppose all heights have a fixed polynomial bound in X.

For G>=1 define H_e to be the number of ordered pairs of DISTINCT neighbors a,a' of e with g=gcd(a,a')>=G. Then

    sum_e H_e <<_epsilon X^epsilon A^2 M/G.                (1)

Proof: for such a pair let d=m-m'. Subtract the congruences to obtain

    q | a a' d-a+a'.

Here d is nonzero: d=0 would imply equality of inverses and hence a=a', since the positive a interval is shorter than q. Write a=g u,a'=g v. The integer g is a unit modulo q, by the actual pairwise coprimality masks, so

    q | g u v d-u+v.

This integer is nonzero: for distinct positive u,v and nonzero integer d, g u v |d|>|u-v|. It has polynomial height. Fixing g,u,v,d therefore gives only X^epsilon choices of positive divisors q and of ordered factor labels (b,c) for each q. The two actual m's are determined once the neighbor labels are fixed; no additional free m factor is introduced. There are O(M) possible d and O((A/g)^2) possible ordered u,v in the indicated ranges for each occupied g. Summing g>=G and using sum_{g>=G} g^(-2)<<1/G proves (1). If G exceeds the occupied gcd range the sum is empty. All repeated q and factor multiplicities are included in the divisor factors.

## 2. Unconditional removal of entire gcd-heavy fibers

Fix a constant 0<c<1/10, say c=1/20. Call a fiber e gcd-heavy if H_e>=c R_e^2. By Cauchy-Schwarz on the O(Q) edge labels, (1) gives

    sum_{e gcd-heavy} R_e
       <<_epsilon X^epsilon (Q A^2 M/G)^(1/2).            (2)

In particular with G=ceil(Q/M), this is O(X^epsilon AM). This is an unconditional removal of the total contribution of gcd-heavy fibers, not merely of some pair identities.

Fibers with R_e<6 also cost O(Q)<=O(AM) since J>=1. For every other fiber that is not gcd-heavy, the number of ordered distinct neighbor triples is

    R_e(R_e-1)(R_e-2) >= (5/9) R_e^3

(the displayed constant works for R_e>=6). A triple failing the low-gcd condition has at least one of its three position-pairs counted in H_e. By a union bound there are at most 3 H_e R_e < 3c R_e^3 such triples; repeated vertices were already excluded. Thus at least a fixed positive multiple of R_e^3 ordered distinct neighbor triples have all three mutual gcds <G.

## 3. Remaining sufficient low-gcd aggregate triple moment

For each ordered distinct triple a_1,a_2,a_3 in the a-box let C(a_1,a_2,a_3) denote the number of actual ordered coprime pairs (b,c) for which all three a_i are m-only neighbors (with individual m_i allowed). Define

    T_low =
      sum_{a_1,a_2,a_3 distinct, max_{i<j} gcd(a_i,a_j)<G}
                              C(a_1,a_2,a_3).

The exact remaining sufficient target, for G=ceil(Q/M), is

    T_low <<_epsilon X^epsilon A^3.                       (LT3, OPEN)

It is an aggregate positive moment, not a demand for a uniform bound on every triple. A uniform X^epsilon bound for each low-gcd codegree would imply it, but is stronger than needed.

Indeed for all remaining fibers, section 2 gives sum R_e^3 << T_low. Hölder on O(Q) labels plus the unconditional heavy/small-fiber estimates yields

    N_m-only=sum_e R_e
       <<_epsilon X^epsilon AM + Q^(2/3) T_low^(1/3).
                                                               (3)

If (LT3) held, this becomes

    N_m-only <<_epsilon X^epsilon [AM+A(BC)^(2/3)].

At the balanced endpoint ray (A,B,C,M)=(T^3,T^3,T^3,T^4), both terms have exponent 7. On the adjacent ray A=T^(3-delta), B~C=T^3, M=T^(4+delta/3), the exponents are 7-2delta/3 and 7-delta, both strictly below 7 for fixed delta>0. At historical T35, A=T^4, B=C=T^5, M=T^7, these exponents are 11 and 32/3, both below 35/3. These are conditional scale comparisons, not a proof of the endpoint.

The high-gcd threshold in (2) can be varied; for any G the same inequality and the remaining triple target with gcd<G hold. The choice Q/M makes the removed contribution automatically no larger than the natural AM scale.

The fixed-a codegree counterexample with all a_i=r_i g and g comparable to A has mutual gcd g much larger than G=Q/M in the balanced hard box (G=A^(2/3)). It is therefore absent from (LT3); the entire class of genuinely gcd-heavy fibers has been removed unconditionally. This does not prove that low-gcd codegrees are individually small, nor that their aggregate satisfies (LT3). That is the remaining arithmetic problem.


## 4. Further unconditional deletion of neighbors with large gcd(a,b+c)

The same actual m-only equation gives another direct pruning, independent of the mutual-gcd pair bound. In the hard comparable b,c boxes put H=AM/B up to a fixed constant. Define h=((am+1)s+a)/q, which is a positive integer of size O(H) for every actual m-only tuple.

Let g=gcd(a,s), a=g u, s=g v. The actual q=bc is a unit modulo g, and h q=g[(g u m+1)v+u], so g divides h. With h'=h/g, one has

    h' q = g u v m+u+v,     1<=h'<<H/g.

Also q=b(s-b) is congruent to -b^2 modulo g, and b is a unit modulo g. Reduction gives

    h' b^2 congruent to -(u+v) mod g.

Put d=gcd(g,h'). Necessarily d=gcd(g,u+v) since b is a unit. In particular d divides u+v. After division by d, the congruence is a unit square-root equation modulo g/d, having at most X^epsilon roots by the prime-power unit root counts and CRT (including modulus 1). Thus in the b-box there are at most

    O_epsilon(X^epsilon (1+B d/g))
      = O_epsilon(X^epsilon B d/g)

choices of b, because g<=a<<A<<B up to fixed comparison constants. The sum s=g v is fixed, so c=s-b is determined, q=bc is determined, and m is determined by the exact h' equation. There is no extra m multiplicity. Ignoring any further interval, unit or positivity restrictions only enlarges this upper bound.

For fixed g,u,v, sum d over the occupied positive h' with h'<<H/g. Using d|g, d|u+v and d|h' yields

    sum_{1<=h'<<H/g, occupied} d
       <= sum_{d|g,d|u+v} d floor(C H/(g d))
       <<_epsilon X^epsilon H/g.

This bound remains correct if H/g<1 or d is large, since the floor count is then zero. Hence the number of tuples for fixed g,u,v is O(X^epsilon B H/g^2). There are O(AB/g^2) choices of u,v in the boxes for each occupied g, and summing g>=G_s gives

    N_{gcd(a,s)>=G_s}
       <<_epsilon X^epsilon A B^2 H/G_s^3
       <<_epsilon X^epsilon A^2 B M/G_s^3.                (4)

In particular taking G_s=ceil((AB)^(1/3)) makes (4) at most O(X^epsilon AM). This is an unconditional actual neighbor deletion and requires neither primality nor the extra k-integrality.

We may apply sections 1–3 to the remaining neighbor sets (the pair bound (1) continues to hold for any subsets). The restricted low-gcd aggregate triple target can therefore additionally require gcd(a_i,s)<G_s for each of its three neighbors on the same actual pair (b,c). Equation (3) and its conditional exponent transfer remain valid after adding (4). The two thresholds G=ceil(Q/M) and G_s=ceil((AB)^(1/3)) are conceptually separate, though their exponents agree on the balanced and adjacent endpoint rays and on historical T35: at adjacency both have scale T^(2-delta/3), and at T35 both have scale T^3.

The codegree example with all a_i dividing s is now excluded also by an independent unconditional neighbor bound. The remaining restricted LT3 stays OPEN; no uniform codegree or global endpoint theorem is asserted.

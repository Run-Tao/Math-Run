# Full-equation determinant-content pruning via a product CRT

January 2, 2027. This is a direct restricted estimate for actual factorial triples of the normalized Carmichael equation in Codex 26. It treats all mutual gcds, and improves in the prescribed low-gcd residual. It closes only the stated large-common-content branch, not the generic L(G) target or the exponent 1/3.

## 1. Exact input and theorem

Let a_i distinct positive integers in [A,2A), b,c in their comparable dyadic B,C boxes, pairwise coprime (a_i,b,c) for each i, q=bc asymp Q=BC, s=b+c, and actual positive m_i,k_i in their normalized ranges satisfy
 k_i a_i q=m_i(a_i s+q)+a_i+s,         M<=m_i<2M, M<Q.
Polynomial height is understood. Put T=5A² M/Q and
   t_ij=[a_i a_j(m_j-m_i)+a_i-a_j]/q,   g=gcd(|t12|,|t13|,|t23|).
The actual congruences m_i≡−inv(a_i;q)−inv(s;q) mod q and m_i q≡−s mod a_i imply that all t_ij are nonzero integers of size <=T, and, with r_ij=(a_i,a_j), satisfy the extra full congruence proved in Codex24:
   q t_ij≡ a_i-a_j mod a_i a_j r_ij.                 (1)
We also have the exact syzygy a3 t12=a2 t13−a1 t23. These are the only original arithmetic facts needed before the divisor reconstruction; (1) is NOT a congruence available on the one-equation relaxation.

Let S(D) count all actual ordered distinct triples with g>=D>=1, allowing all mutual gcds and both collinearity branches. Then
   S(D) << X^epsilon [ A² T²/D² + Q T²/(A D) + Q T^6/(A³ D^4) ].       (2)
An even sharper alternative third term is available if all mutual gcds are below G:
   S(D;G) << X^epsilon [ A² T²/D² + Q T²/(A D)
                                   + Q T^3 G³/(A³ D²) ].             (3)
On the Codex26/R6 actual residual polytope the finite verified inequality A³/(M G³)>=X^(2/33) makes the last term of (3) smaller than its first. Even without that polytope inequality (2)–(3) hold as explicit local bounds. Thus the direct endpoint transfer discards all low-gcd tuples on this branch once, up to fixed constants,
   D >= max(1, A³ M/sqrt(X), A³ M² Q/X).
This is a mask on the true t-content, not on arbitrary relaxed reciprocal rows. Generic smaller g remains open.

## 2. Crucial primitive period for qg, not q alone

Write t_ij=g u_ij signed primitive, so gcd(u12,u13,u23)=1. Let U=max |u_ij| on a dyad, so 1<=U<<T/D and g<<T/U. Write
   d=gcd(a1,a2,a3),  r12=d i, r13=d j, r23=d ell.
Then i,j,ell are pairwise coprime. They divide u12,u13,u23 respectively, not just the original t; in particular their choices are divisor-many for each fixed u.

For any prime p, order the three a_i valuations x<=y<=z. If not all equal, some pair with smaller valuation x and strictly larger other valuation has t-adic valuation exactly x, by (1) since q is a p-unit and a_i-a_j has valuation x. Every t_ij has valuation at least x. Thus v_p(g)=x in this case. If p divides an extra mutual gcd, exactly two valuations exceed x; the corresponding t_ij has valuation at least that pair minimum, so its u_ij absorbs the whole extra exponent. In the all-equal case no extra mutual exponent exists. This proves the three divisibilities and d|g.

At fixed a_i and u vector, (1) is a congruence for the SINGLE product qg:
      (qg) u_ij≡ a_i-a_j mod M_ij, M_ij=a_i a_j r_ij.
If occupied, its period is M_ij/gcd(M_ij,u_ij) after solving the linear congruence. Take the lcm of these three periods. We claim it is at least
                       a1 a2 a3/(i j ell).                (4)
Proof prime by prime:
* If z>y, take the unequal max-middle pair. Its t valuation is y exactly, hence u valuation y-x, and its full modulus has exponent z+2y. The linear period consequently has exponent z+y+x, the ENTIRE exponent of a1a2a3.
* If z=y>x, take the unequal max-min pair. Its t valuation equals x and u is a unit, so its full period has exponent z+2x. This is deficient from x+2z by z-x, exactly the exponent of the sole extra mutual gcd i/j/ell at this prime. 
* If all three valuations equal x, some u_ij is a unit by primitivity, and its full modulus exponent is 3x, again the entire product exponent.
These cases exhaust all p, including p=2. This proves (4) without a bound on individual near-equal valuations. Therefore for fixed a_i,u there are at most
       O(1+Q T i j ell/(A³ U))
possible values of qg in its common residue class, since qg<=C QT/U. Each integer qg gives divisor-many values q,g and then (b,c) up to their order. For fixed q,s and a_i, m_i is the unique possible residue in its M-length interval (M<q in these dyadic boxes), and k_i is then uniquely fixed. All masks can be rechecked; no lost t-content or q factorization multiplicity.

## 3. Primitive lattice count and global summation

At fixed primitive u, the divisor conditions just proved allow at most X^epsilon choices of i,j,ell, and they are all <=O(U). Fix also d, which must be <=g<<T/U. Normalize a_i'=a_i/d, so the vector a' is ambient primitive in Z³. It satisfies the primitive plane equation
     a3' u12 = a2' u13−a1' u23,
and the additional lattice masks ij|a1', i ell|a2', j ell|a3'. This is a rank-two integer plane lattice of covolume comparable to U i j ell. Indeed put
 (a1',a2',a3')=diag(ij,i ell,j ell)(X1,X2,X3).
The preimage is the primitive plane with normal (u23/ell,−u13/j,u12/i), still primitive since u is primitive. Under the diagonal transform the area covolume is the full determinant (i j ell)^2 times the length of the inverse-transpose normal; that length is asymp U/(i j ell). This proves the stated covolume.

The number of ambient primitive points of this lattice in the box |a_i'|<<A/d is
                   << 1+A²/(d² U i j ell).                (5)
To justify the useful boundary term, take successive minima on the containing Euclidean ball. If two independent lattice vectors lie in that ball, the usual lattice count is O((A/d)^2/covolume), by the product-of-minima bound. Otherwise all lattice points in the ball are collinear, and on that line only the two opposite ambient primitive integer vectors can be primitive in Z³. The primitive condition is important; using a general nonprimitive point count would introduce a larger linear boundary term.

There are O(U³) signed primitive u vectors on a dyad (we need no tighter count). Sum the product of (5) and the product-CRT count of §2 over d<=T/U and divisor-many admissible i,j,ell. Ignoring only subpower factors, expansion gives the following four contributions per U dyad:
- U³ * T/U << T U² from the primitive boundary term alone;
- U³ * sum_d A²/(d² U i j ell) << A² U²;
- U³ * sum_d [A²/(d² U i j ell)] [QT i j ell/(A³ U)] << Q T U/A;
- U³ * sum_d [QT i j ell/(A³ U)] << Q T² U^4/A³, because i j ell<<U³ and d<=T/U.
Since M<Q, T<<A², so the first contribution is absorbed by the second. Summing dyadically U<=T/D proves (2), with constants and all divisor losses absorbed in X^epsilon.

For the low-mutual-gcd variant, each of d i,d j,d ell is <G. In the fourth term above replace the crude i j ell<=U³ independent of d by i j ell<=G³/d³. Summation in d now converges, giving Q T G³ U²/A³. This proves (3). On the R6 residual, the proved bound M G³/A³<=X^(-2/33) means that last term is absorbed. The threshold stated in §1 then follows by inserting T~A²M/Q and comparing each of the two terms with X/Q².

At the cap benchmark (A,B,C,M) exponents (13,15,17,18)/99, exponents of Q,T are 32,12. For D=X^(8/99) the three terms of (2) have exponents (34,35,33)/99, already within the target 35/99 without imposing low mutual gcd. On the historical X=T_*^35 box (A,B,C,M)=(T_*^4,T_*^5,T_*^5,T_*^7) (using T_* for the scale, distinct from determinant bound T), the low-gcd formula discards content D=T_*^(3/2) up to margins. These are illustrations of a uniform arithmetic proof, not the endpoint.

The improvement is from determining q times actual common determinant content by CRT and factoring the product, while using the real primitive vector count rather than a loose plane boundary estimate. It differs from a pointwise divisor bound per fixed t tuple: all possible content factors are recovered together. Low g primitive determinant content still remains, and no claim is made that the full conditional reduction (2) of Codex26 is proved. Independent hostile review requested.

## Independent review

Independent arithmetic audit by Review agent: FULL PASS. Checked all valuations including equal/unequal prime-power valuations at p=2, the qg CRT period, ambient primitive rank-one boundary, covolume Uijℓ, all four summands and the low-gcd absorption and thresholds. The conclusion remains a determinant-content deletion, not a proof of all low-gcd triples.


Audit status (January 2, 2027): independent internal mathematical cross-checks completed; no external human peer review. The stated conditional or generic residual bounds remain unproved. This local reduction is not a global endpoint proof.

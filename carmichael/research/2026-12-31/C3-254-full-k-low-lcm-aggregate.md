# C3-254 — Full-k low-lcm aggregate deletion for pairs and triples

Research proof, December 31, 2026. The exact high-digit divisor count below is unconditional. It improves the earlier m-only low-lcm aggregate deletion by replacing the outer M choices with K=M/A choices. It handles cutoffs larger than q without change. The residual high-lcm moments remain open.

## Setting

Use dyadic normalized boxes a approximately A, b approximately B, c approximately C, m approximately M, k approximately K=M/A, B comparable to C, A at most a fixed multiple of B. Put Q_0=BC, rho=A/B. In the hard ranges K is much smaller than Q_0 and all heights are polynomial in X. For actual labels q=bc approximately Q_0, s=b+c approximately B, the unit masks gcd(q,s)=gcd(q,a)=1 hold. The exact high-digit equation is
    h(q+a s)=(1+a^2 k)s+a.
The variables h and m=ak-h are determined once q,s,a,k are known. The proof also works for relaxed coprime q,s without requiring the factor-pair shape.

For each fiber q,s, let R(q,s) count the actual exact-k neighbors. Each a has at most one such k in the dyadic K interval: if two values satisfy the above equation, their difference is zero modulo q+a s because gcd(a^2 s,q+a s)=1. The modulus is comparable to Q_0, much larger than K, so the difference must vanish. Thus distinct neighbors necessarily have distinct a labels.

For fixed r=2 or 3 let T_{r,<=U} count ordered r-tuples of distinct neighbors in a common fiber whose common least common multiple
    L=lcm(a_1,...,a_r,s)
is at most U. U may be any polynomial-height threshold, including one exceeding Q_0.

## Unconditional divisor count

For each fixed L<=U, all a_i and s are divisors of L, giving at most tau(L)^(r+1) ordered label choices; retaining order, distinctness, coprimality and dyadic restrictions can only decrease this. Fix also k_1, in O(K) possible values. The positive integer q+a_1 s divides the positive nonzero polynomial-height integer
    N=(1+a_1^2 k_1)s+a_1.
There are only X^epsilon possibilities for this positive divisor by the ordinary divisor bound, and each determines q. (Equivalently one may enumerate the divisor h_1.) In the actual sample, the factor-pair labels b,c are then determined up to order by q,s, or at most divisor-many if one overcounts using q alone. For every other a_i, the k_i is unique in its interval by the preceding unit argument. Hence h_i and m_i are likewise unique. No second K factor or M factor is introduced.

Summing the subpower divisor losses and L proves
    T_{r,<=U} <<_epsilon X^epsilon K U.                 (1)
The same count holds when restricting to short k-difference pairs. In the relaxed graph, the q,s pair itself is the label and no factor-pair count is necessary. No step requires U<=q or any modular reduction of the lcm threshold.

## Actual sample: moment decomposition and endpoint-compatible thresholds

There are O(Q_0) actual ordered comparable factor-pair labels. For r=2 or 3, discard fibers of degree less than r at a cost O(Q_0). In every remaining fiber, R^r is at most an r-dependent constant times the number of ordered distinct r-tuples, since r is fixed. Split that tuple count into the low-lcm sector and its complement T_{r,>U}. Hölder, together with (1) and (x+y)^(1/r)<=x^(1/r)+y^(1/r), gives
    C_box << Q_0
      + X^epsilon Q_0^(1-1/r) (K U)^(1/r)
      + Q_0^(1-1/r) (T_{r,>U})^(1/r).                 (2)
This is an additive low-lcm contribution; it does not assert that an entire fiber has low-lcm tuples. Subsets of neighbors obtained by any previously justified gcd deletion or rational resonance representative selection obey the same bounds.

The desired hard-box endpoint scale is M(ABC)^(1/3)=M A^(1/3) Q_0^(1/3). The O(Q_0) term in (2) is harmless in the hard ranges: for example AM>=Q_0 and M^2>=Q_0 imply Q_0<=M A^(1/3) Q_0^(1/3).

For pairs, the permissible second moment budget is
    M^2 A^(2/3) Q_0^(-1/3) comparable to M^2 rho^(2/3).
Therefore (1) permits the low-pair-lcm cutoff
    U_2=M A^(5/3) Q_0^(-1/3) comparable to A M rho^(2/3).
At this cutoff the low-lcm term of (2) is exactly endpoint-compatible. Shrinking the cutoff by rho^eta for a fixed eta>0 gives a corresponding strict factor rho^(eta/2) in its low-lcm contribution when rho is power-small. The residual pair moment target with L_2>U_2 remains the same budget above.

For triples, the permissible third moment budget is
    M^3 A/Q_0.
Thus (1) permits the low-triple-lcm cutoff
    U_3=M^2 A^2/Q_0 comparable to M^2 rho^2.
Again this gives exactly endpoint-compatible low-lcm contribution, and an additional rho^eta cutoff shrink gives factor rho^(eta/3). The residual triple target on L_3>U_3 is M^3 A/Q_0.

These thresholds are substantially larger than the older m-only low-lcm cutoff, because the K divisor completion exploits the complete integer k. At balance A=B=C=T^3, M=T^4, K=T, Q_0=T^6, they are U_2=T^7 and U_3=T^8. In terms of B they are B^(7/3) and B^(8/3). On the adjacent ray A=T^(3-delta), B,C=T^3, M=T^(4+delta/3), K=T^(1+4delta/3), the pair budget M^2 rho^(2/3)=T^8 and the triple budget M^3 A/Q_0=T^9, so the two U thresholds have exponents 7-4delta/3 and 8-4delta/3 respectively. At the historical T35 box A=T^4, M=T^7, K=T^3, Q_0=T^10, U_2=T^(31/3), and U_3=T^12, the latter well above Q_0. The corresponding moment budgets are T^(40/3) and T^15.

## Optional short-k-difference transfer

In the close-pair reduction of c3-relaxed-high-digit-pair-moment.md, D=K^gamma and the sufficient short pair budget is MB D K^(-eta). Formula (1) controls its low-L_2 part unconditionally by selecting
    U_close=A B D K^(-eta),
since K U_close=MB D K^(-eta). This applies to the relaxed auxiliary average as well as the actual sample. It does not prove the complementary short-k-difference count.

For completeness, imposing a short a-gap |a_1-a_2|<=Delta can further bound the number of low-lcm pair labels by X^epsilon U Delta/A. Write a_1=g u,a_2=g v with gcd(u,v)=1; distinctness gives 1<=g<=Delta. Their lcm ell=g u v is comparable to A^2/g. For each fixed g there are O(A/g * Delta/g) such ordered pairs: choose u, then distinct v within Delta/g. For a pair, write s=d r with d|ell and gcd(ell/d,r)=1, so lcm(ell,s)=ell r<=U; there are at most tau(ell) U/ell choices. Summing yields O(X^epsilon U Delta/A sum_{g<=Delta}1/g)=O(X^epsilon U Delta/A). Fixing k_1 and using the same divisor completion proves the refinement
    T_{2,<=U,|a_1-a_2|<=Delta} <<_epsilon X^epsilon K U Delta/A.
Although this gives extra savings in a short-a cell, the elementary grid partition on a typically loses the inverse factor A/Delta; no generic fiber or moment improvement from the refinement alone is asserted.

The main result is the unconditional routing (1)-(2) with the full-k endpoint thresholds. All high-lcm aggregate pair, triple and short-k residual estimates remain unproved.
## Simultaneous heavy-fiber removal and higher fixed tuple orders

The pair and triple cutoffs can be enforced simultaneously in the surviving higher-degree fibers, rather than treated as unrelated additive moments.

Ignore bounded-degree fibers (cost O(Q_0)). Fix sufficiently small absolute constants c_2,c_3>0, and use the endpoint-compatible U_2,U_3 above (optionally shrunk by rho^eta). For each remaining fiber, let P_low be its number of ordered distinct neighbor pairs with L_2<=U_2. Delete the entire fiber if P_low>=c_2 R^2. On this class,
    sum R^2 <= c_2^(-1) sum P_low << X^epsilon K U_2,
and Cauchy on the actual O(Q_0) labels shows the deleted degree is endpoint-compatible (strict for the shrunk cutoff when rho is power-small). Likewise delete any fiber with T_low>=c_3 R^3, where T_low counts ordered distinct triples with L_3<=U_3. Hölder gives endpoint-compatible deleted degree because sum R^3 <= c_3^(-1) K U_3 on this class.

On the remaining sufficiently large fibers, the total ordered distinct triples is R(R-1)(R-2), at least (say) R^3/2. Triples containing a low-lcm pair in any of their three position-pairs number at most 3 R P_low < 3 c_2 R^3: for each ordered pair of positions, choose the bad ordered pair, then at most R choices for the third neighbor. Triples of low total lcm number less than c_3 R^3. Choose, for example, c_2=c_3=1/100. The union of these two excluded sets has size less than (3c_2+c_3) R^3, so a fixed positive fraction of R^3 survives. Every surviving ordered triple has L_2>U_2 for ALL of its three pairs and L_3>U_3 simultaneously. Thus bounding only this simultaneous high-lcm actual triple aggregate by M^3 A/Q_0 suffices for the endpoint on the surviving fibers, and the other degree has already been accounted for. This argument also accommodates any earlier justified subset pruning, since (1) only improves on subsets.

For any fixed integer r>=2, the divisor proof of (1) is unchanged (only the fixed exponent r+1 on tau(L) changes). The endpoint-compatible r-th moment budget in the actual sample is
    B_r = M^r A^(r/3) Q_0^(1-2r/3),
because Q_0^(1-1/r) B_r^(1/r)=M(ABC)^(1/3). Hence the low-lcm cutoff U_r=B_r/K is valid whenever it is at least one and polynomial height. At exact balanced T21 scales this is U_r=T^(r+5) and B_r=T^(r+6). Any fixed collection of such low-subtuple heavy-fiber deletions can be made simultaneous by choosing thresholds small relative to the number of subtuple positions; the union bound above then leaves a positive fraction of the higher ordered tuple moment. These are unconditional low-lcm routings only, not bounds for the high-lcm residual moments.

**Internal review:** the exact divisor count, endpoint-compatible moment budgets and simultaneous heavy-fiber routing independently passed review and coordinating checks. No human peer review. The residual high-lcm actual-k count remains open.

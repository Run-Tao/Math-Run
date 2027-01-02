# Full-equation generalized CRT anchor: enlarged low-conductor deletion and two-label excess necessity

January 2, 2027. Private candidate, based on the user's local Antigravity R7 Track B §2 excerpt, stored at the internal proof record This is an improvement of the signed anchor reduction, not a proof of the remaining nonzero mean or the C3 endpoint. It differs from our earlier separate local a_i²/s Fourier windows: here a SINGLE anchor mode is taken modulo the lcm of the three a_i, after imposing exact pair differences physically.

## 1. Independent verification of the underlying anchor

We checked R7 §2 against the quoted Codex 24 fixed-gcd difference count and previously audited R6 collinear bound. Write q=bc,s=b+c,Q=BC, T=A²M/Q, L=lcm(a1,a2,a3). The relaxed difference data retain distinct a_i, gcd(a_i,q)=gcd(b,c)=1, all mutual r_ij=gcd(a_i,a_j)<G, nonzero |t_ij|≪T, a3 t12+a1 t23=a2 t13, e=t12+t23−t13≠0, and exact q t_ij≡a_i−a_j mod a_i a_j r_ij. Define d_ij=(q t_ij−a_i+a_j)/(a_i a_j). The congruences imply d_ij integral, r_ij|d_ij; the linear relation gives d12+d23=d13. Thus δ≡0 mod a1, δ≡d12 mod a2, δ≡d13 mod a3 has unique generalized-CRT residue modulo L. For true triples d_ij=m_j−m_i in this sign convention, and m_i q≡−s mod a_i forces m1≡−s qbar_L−δ mod L. The nonzero t_ij on any real distinct-source triple follows since a_i−a_j is nonzero. M<Q ensures each m_i in its interval is unique modulo q.

Put d=gcd(a1,a2,a3), r12=di, r13=dj, r23=dℓ. Then L=a1a2a3/(d²ijℓ) by valuations, and L>A³/G³. R7's four stated dual guide identities check directly: on its U,V surviving branches L/M≥X^(2/33), A/G≥X^(8/99). The G=1 triple set is empty so its boundary need not be included in these dual assertions. The smooth archimedean reciprocity phase is exact:
    (−s qbar_L−δ−M0)/L
        ≡ Lbar_b/b + Lbar_c/c − (δ+M0)/L − s/(q L) mod 1.
The correction e(−n s/(q L)) may be retained exactly; R7 also proves its removal for the Fejér modes below because |n|≤L/(2M), s/q≲1/B and the total unweighted difference count is ≪X^ε(A²T²+Q T²/A). No changes to its approved scope.

Dyadically restrict L∈[L0,2L0), H0=floor(L0/(2M))−1≈L0/M, M0=floor(3M/2). For genuine m1, the Fejér kernel K_H0 at (m1−M0)/L is ≳H0+1, since the angle is ≤1/(2(H0+1)). K_H0/(H0+1) thus gives a positive majorant on the actual triple count even though the enlarged difference tuple set is only a necessary-condition set. Its weights have absolute size ≤1.

The fixed-gcd count from Codex 24 §3, after relabeling i≤min(j,ℓ), is
    #diff(d,i,j,ℓ) ≪X^ε[A²T²/(d⁴ i² j² ℓ²)
                      + Q T²/(A d³ i j² ℓ²)].
Multiplying by M/L≈M d² i jℓ/A³, summing all di,dj,dℓ<G, gives
    Z_0:=Σ_diff M/L ≪X^ε (MT²/A+Q M T² G/A⁴)
                        =X^ε M³ (A³/Q²+G/Q).        (1)
Indeed the first denominator is d² i jℓ, summable at divisor/log cost. For the second, sum i≤min(j,ℓ)≤√(jℓ), giving ∑_{d<G}d^(-1)∑_{j,ℓ<G/d}(jℓ)^(-1/2)≪G. The two main terms each fit X/Q² by A≤B≤C, G≤A and A B C M³≤X. The physical masks and all exact differences are used before any absolute counting. R7's original n=0 clearance is precisely (1).

## 2. A much larger low raw anchor conductor set

For any E≥1, split the single Fejér series by raw anchor denominator e_n=L/gcd(n,L)≤E. Include n=0 here. At each fixed difference tuple,
    (H0+1)^(-1) Σ_{|n|≤H0 : e_n≤E}
          (1−|n|/(H0+1)) ≪X^ε (M+E)/L.                (2)
Proof: for each divisor f|L with f≤E, indices of conductor f are multiples of L/f; their number in [−H0,H0] is O(1+H0 f/L). Sum these upper bounds over divisor f, and use H0+1≈L/M. Bound (2) is uniform for the arbitrary actual values of δ and s; this is a RAW conductor cutoff, not an assumption of local numerator coprimality. No Fourier phases are claimed to cancel in (2).

After summing the actual difference tuples, the entire low conductor contribution is bounded by
    ≪X^ε (M+E) M² (A³/Q²+G/Q).                       (3)
This follows from (1) because all terms in (2) are bounded absolutely with coefficient ≤1. In particular every mode of conductor ≤M is removed at the original zero-mode cost. The available cutoff exploiting its complete box slack is, up to harmless fixed constants,
    E_* = X / [M² (A³+G Q)].                         (4)
Since each term in (1) fits X/Q² separately, E_*≥M/2 and choosing E a fixed multiple of max(M,E_*) keeps (3)≪X^ε X/Q². At the maximal-G vertex X=Z^99, (A,B,C,M,G)=(Z^13,Z^15,Z^17,Z^18,Z^5), (4) is of order Z^24, not merely M=Z^18. The profile is algebraic, not a numerical guess; relative constants in dyadic scales and H0 are harmless. There is no claim that high raw conductor equals actual phase conductor on the relaxed difference set.

## 3. Two distinct excess-denominator labels in every surviving mode

The R7 identity 5V0−7B1−6R=4x+y+z−w≤2/3 gives G₂=A√(M Q)/X^(1/3)≤K=M/A on the surviving polytope, hence G≤K whenever G>1. Thus M≥AG (boxes with G=1 have no strict-low-gcd triples). In §2 choose E≥4AG, e.g. a fixed multiple of max(M,E_*). This still satisfies the permitted budget (3).

Let
    J=lcm(r12,r13,r23),
    e_i=a_i/gcd(n,a_i),   e=lcm(e1,e2,e3)=L/gcd(n,L),
    P_i=e_i/gcd(e_i,J).
At every prime p, v_p(J) is the second largest of the three valuations v_p(a_i). Hence only a label with a UNIQUE largest exponent can contribute positive excess beyond J. It follows that the P_i are pairwise coprime and exactly
    e=gcd(e,J) P1 P2 P3.                            (5)
The overlap gcd(e,J) need not be coprime to the P_i, because prime powers may have a genuinely shared lower part. No false pairwise coprimality is assumed for that overlap.

For every i with {i,j,k}={1,2,3}, gcd(e,J) P_i divides lcm(a_i,J)=lcm(a_i,r_jk), whose size is at most 2AG. Indeed the prime contributions in gcd(e,J)P_i have exponent max(v_p(e_i),min(v_p(e),v_p(J))) and are therefore covered by max(v_p(a_i),v_p(J)); the two overlap gcds incident to i already divide a_i. If only one P_i were nontrivial, (5) would give e≤2AG. This is excluded whenever e>E≥4AG.

Consequently EVERY remaining anchor mode after §2 has at least two nontrivial, mutually coprime prime-power excess factors P_i belonging to DIFFERENT local labels. With any fixed i,
    P_j P_k ≥ e/(2AG) > E/(2AG).                   (6)
Thus the high residual is genuinely cross-label even on arbitrary, not necessarily pairwise-coprime a_i. At the maximum-G vertex, E/(AG) is of order Z^6, so every two-label complementary excess product is already large; at boxes with no slack it is still strictly nontrivial by fixed constants. This is a statement about the anchor frequency denominator itself, not a unit property of the phase numerator. A varying phase numerator can cancel some frequency denominator factors, so no actual trace oscillation is asserted merely from (5)–(6).

The outstanding term is R7's exact signed Fejér anchor sum over the same difference tuples and n with e>E. All those terms now exhibit two distinct excess labels. Neither this raw denominator pruning nor the earlier independent local-conductor reduction supplies a cancellation estimate for this generic high anchor mean. Independent audit requested for §§2–3 and the R7 dependency checks.


Audit status (January 2, 2027): independent internal mathematical cross-checks completed; no external human peer review. The stated conditional or generic residual bounds remain unproved. This local reduction is not a global endpoint proof.

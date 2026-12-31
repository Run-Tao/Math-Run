# C3-246 — Fixed-a multi-codegrees can be power-large even with exact integer k in the relaxed outer graph

Internal result, December 31, 2026. This is an explicit counterexample to a uniform subpower common-neighbor bound for a fixed collection of distinct a labels in the relaxed high-digit graph R(q,s). It is not a counterexample in the genuine q=bc, s=b+c sample; nor does it contradict the aggregate E2 or short-k-difference P_D estimate.

The construction uses the same m-only identity as the energy lane's actual-product fixed-a codegree example, but imposes the required second congruence by freely choosing relaxed q. That freedom is not available for q=b(s-b).

Choose any fixed number r of distinct positive integers r_i, all in a fixed sufficiently narrow interval so r_max/r_min<sqrt(2). Let R be a fixed positive common multiple of all r_i. Fix g=29^n tending to infinity, and set
    a_i=r_i g,   s=R g,   P=s^2=R^2 g^2.
For each integer t in [g^{1/3},2g^{1/3}] with gcd(t,29R)=1, choose the unique q in [P,2P) satisfying
    q t=1 mod P.
There are a positive constant times g^{1/3} choices of t, since the prime divisors of P are drawn from one fixed finite set. Every such q is positive and coprime to s and all a_i. Different t produce different q because they lie in an interval much shorter than P and are distinct invertible residues modulo P.

Put
    n0=(q t-1)/s,   d_i=s/a_i=R/r_i.
Then n0 is a positive integer multiple of s. Define
    m_i=(1+d_i)n0,
    h_i=t(a_i+s),
    k_i=(m_i+h_i)/a_i.
All of m_i,h_i,k_i are positive integers: a_i divides s and n0, and h_i is divisible by a_i. Direct multiplication gives
    (a_i m_i+1)s+a_i
       =(a_i+s)(s n0+1)
       =q t(a_i+s)
       =q h_i.
Substituting m_i=a_i k_i-h_i yields exactly
    h_i(q+a_i s)=(1+a_i^2 k_i)s+a_i.
Thus all fixed a_i are simultaneous genuine integer-k neighbors at the relaxed q,s labels, with both required masks gcd(q,s)=gcd(a_i,q)=1.

The scales are q comparable to g^2, s and every a_i comparable to g, m_i,h_i comparable to g^{4/3}, and k_i comparable to g^{1/3}, with constants independent of n. This is the balanced endpoint logarithmic ray A=B approximately g, M approximately g^{4/3}, K approximately g^{1/3}. The q box is already one doubling interval. The ratios among the a_i are below sqrt(2), and the ratios among m_i are below 2. To see the same property for k_i, write ell=n0/s=(qt-1)/P, an integer comparable to t. Then
    k_i=(1+d_i)(d_i ell+t).
For d_i/d_j>1 its ratio to k_j is at most (d_i/d_j)^2, hence all fixed k_i have ratio below 2. A finite mesh of dyadic-width intervals with endpoints constant multiples of g^{4/3} for m and of g^{1/3} for k covers every simultaneous collection, by selecting mesh ratio less than 2 divided by the uniform maximum ratio. Pigeonholing the finitely many mesh choices retains a positive constant times g^{1/3} relaxed common-neighbor labels in one simultaneous box. Thus the fixed collection of r distinct a_i has power-many (about K) relaxed exact-k neighbors.

The additional scope is essential. Here q>=s^2, so no label can have q=bc, b+c=s with positive real b,c, because bc<=s^2/4. No assertion about the actual-factor sample follows. A uniform subpower common-neighbor bound on the larger relaxed graph, however, is definitively false even after imposing the exact high digit.

Moreover distinct indices have
    k_i-k_j=(d_i-d_j)[(d_i+d_j+1)ell+t],
whose absolute value is comparable to K for fixed r_i,r_j,R. Hence this construction produces no close-k pairs 1<=|k_i-k_j|<=K^gamma with fixed gamma<1 at sufficiently large scales. It therefore does not contradict the localized short-difference P_D proposal. Nor does a single fixed a-collection with O(K) common neighbors contribute enough to disprove the aggregate E2 conjecture. This is a scoped obstruction to one uniform codegree strategy only.

**Review:** independently checked by the review lane and coordinating reviewer. No human peer review. Scope is the relaxed outer graph, not genuine factor-pair samples.

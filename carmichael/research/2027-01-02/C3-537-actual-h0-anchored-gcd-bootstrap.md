# Actual full factorial h=0: anchored shared-gcd divisor recovery and self-referential reduction

January 2, 2027. Structural corollary/reduction of the actual full h=0 factorial off-covariance. The proof uses the first genuine full pair as an anchor, not an independent physical translation population. All mutual gcds of the two a labels are allowed. At the hard cap it suffices to control shared physical gcd g below Z10 (instead of the earlier high-g restriction Z20), conditional only on the actual residual factorial estimate.

## 1. Exact difference and congruence for any mutual a-label gcd

Fix distinct ordered a1,a2, write r=gcd(a1,a2), a1=r R,a2=r P, gcd(R,P)=1. Put L=lcm(a1,a2)=r R P and v=P−R=(a2−a1)/r≠0. Both labels are units for each true physical q=bc and q'=b'c', where b,c and b',c' are positive and coprime pairs and s=b+c,s'=b'+c'. Both rows satisfy the full equations at both a labels, with original positive m_i,m_i' of size M, M≪Q~q,q'. The weak consequence is
  m_i≡−abar_{i,q}−sbar_q mod q,
  m_i'≡−abar_{i,q'}−sbar'_{q'} mod q'.
As r,L are units q and q', subtract at the two labels:
  q τ=L(m₂−m₁)−v=:w,
  q' τ'=L(m₂'−m₁')−v=:w'.
Both are exact signed nonzero integers: L>|v|>0, so L times an integer cannot equal v. No coprime-a assumption is needed. The parameters τ,τ' have their actual inherited weak size, but no separate bound on their magnitude is needed below.

Let g=gcd(q,q'). Every full cross translation H_i=m_i−m_i' obeys the SAME congruence
  H_i≡sbar'_{g}−sbar_g mod g
by reducing the weak residues, since a_i is a unit g. Hence
  H₂−H₁=g j, j∈Z, |j|≲M/g,
and exactly
  w'=w−L g j.                                      (1)
All these identities hold even when w=w' (j=0), q=q', or a_i has repeated prime factors. The coprime physical s,q ensure all inverse symbols used here are defined.

## 2. Anchored divisor recovery and actual off moment

Anchor one genuine full pair tuple (a1,a2,b,c) together with its m_i,k_i (unique up to O(1) for the fixed dyad since m_i is fixed mod q and M≪q). The associated w is fixed. Every genuine partner physical row sharing these labels has g a divisor of q, so divisor-many possible g. For g≥G, (1) gives O(1+M/G) possible integers j, including j=0. For each such fixed g,j the nonzero integer w' is fixed and has polynomial height. A partner q' must be a positive divisor of w' (since q'τ'=w'), so there are X^{o(1)} possibilities; for each q', its actual positive coprime b',c' are divisor-many. Then s' is fixed and the genuine m_i' are fixed up to O(1) by their q'-only residues in the actual short M windows. The full k_i' are determined. Dropping any candidate lacking a full lift or violating actual masks only decreases this number.

Thus the number of actual partner rows with shared g≥G per first full pair tuple is
  ≪ X^ε (1+M/G),                                   (2)
with the exponent made arbitrary by divisor bounds. It is unnecessary to sum additional labels, t', k' or s'. In particular same-w (j=0) partners are already divisor-many per genuine anchored tuple, independently of C,D_c.

Let ℒ₂=Σ_{a1≠a2} N_{a1,a2}, where N counts actual full physical rows for each ordered label pair in the chosen family. The family may include a low mutual gcd mask, positivity/dyadic masks or any other actual full label/physical-row deletion; the argument counts only its genuine tuples and positively enlarges the partner set if needed. The factorial off-diagonal contribution from distinct physical rows with gcd(q,q')≥G is bounded by summing (2) over the first genuine pair:
  E_high(G)≪ X^ε ℒ₂ (1+M/G).                      (3)
This is an actual full factorial estimate; it is not a bound on the larger weak same-h energy when h≠0. It also does not count diagonal rows as a genuine factorial term, though including them in a positive enlargement of (2) is harmless. The same q but different physical factorization case is allowed. For each distinct a pair, physical factors in the original dyadic order give the same N as the direct transfer.

## 3. Self-referential reduction to lower gcd only

Let E_low(G) be the true factorial off-diagonal contribution with gcd(q,q')<G. The elementary exact reduction (used already for true full h=0) is
  ℒ₂≪ A²+A sqrt(E_low(G)+E_high(G)),
since N≤1+sqrt(N(N−1)) and there are O(A²) ordered a pairs.
Inserting (3) and solving the resulting quadratic inequality (or using A sqrt(cℒ₂)≤ℒ₂/2+O(A² c)) yields
  ℒ₂ ≪ X^ε [ A²+A sqrt(E_low(G))+A²(1+M/G) ].    (4)
Here the arbitrary divisor loss is relabelled epsilon. Crucially it is NOT necessary to prove E_high(G)≤the target factorial energy independently using a previously established ℒ₂ bound. The self-referential term is absorbed directly in the desired first-pair bound.

On the hard cap X=Z^99, A=Z13, M=Z18, direct target ℒ₂≪X^ε X^{2/3}/Q=Z34, sufficient factorial target E0off≤Z42. Taking G comparable to Z10 gives A² M/G=Z34. Therefore it is sufficient to prove only
  E_low(G)≪ X^ε Z42,   G≈Z10.                      (5)
This extends the previously controlled high shared-gcd sector (Z20 from an independent physical translation population) all the way down to Z10 AS A REDUCTION TO THE LOW-G RESIDUAL. It does not unconditionally prove ℒ₂ at the target scale while (5) is open.

For comparison with a standalone upper bound, the independently reviewed transposed graph estimate at the cap gives ℒ₂≪ X^ε Z^{3932/109}=Z^{36.073...}. If inserted into (3), this immediately gives the full factorial target E_high≤X^ε Z42 for G≥Z^{1316/109}=Z^{12.073...}. The weaker elementary ℒ₂≤X^ε B M K=Z38 implies standalone closure for G≥Z14. Even these direct estimates require no split of g across physical factors. The stronger threshold Z10 in (5) is specifically the self-referential reduction.

More generally for a dyadic box with direct target S_dir=X^{2/3}/Q, any choice G≥max(1,A² M/S_dir) (and A²≲S_dir) ensures the high term is absorbable; the corresponding remaining factorial target is S_dir²/A². At the cap the threshold is genuinely below B,C,M. No assertion that low-g remainder is small, nor any change to the proven global candidate exponent.

Independent mathematical AI cross-check passed the stated scope.

On coprime labels the high shared-gcd cutoff also follows from C3-533 because g divides the first exterior content. No change to the global candidate.

Internal independent mathematical AI review passed the stated scope; no full signed transfer or external peer review is claimed.

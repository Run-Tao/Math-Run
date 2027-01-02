# Signed finite-interval estimate for one weak singleton with a strongly shared triple

January 1, 2027. A restricted genuine signed finite-interval estimate beyond complete-period cancellation in the mixed short-product fourth expansion. It controls a sector with exactly one weak shared divisor and the other three strongly shared. The generic multiple-weak sector remains open.

## 1. Statement and exact modulus conditions

Use Q=TK, X_0=T²Y and the actual smooth centered rectangular product pulse factors. As in the preceding notes the normalized Fourier band of each pulse is supported in a fixed interval bounded away from zero. Outer smooth x and q weights can be separated, and the argument below applies after the separation with their finite norms. Signs of the four factors may be mixed.

For q_i~Q set g_i=gcd(q_i,lcm_{j≠i}q_j). Choose the fourth index as the weak singleton, with g_4=m in a dyadic range m~M_0. Assume
    m < c T,           g_1,g_2,g_3 ≳ T,
where c is a sufficiently small fixed constant, so the weak normalized Fourier band has no zero component after restriction to residues modulo m. Also assume
    Q³ (M_0/T)^(3/2) << X_0,                                (1)
so the observed u-progression in the proof below is at least a fixed positive length. The entire signed contribution of this selected modulus sector is
    O_eps(X^eps Q⁴ M_0²).                                   (2)
Thus it fits X^eps X_0 T² whenever M_0²≲Y/K⁴ (and (1) holds). In the top balance dyad Y~K⁴ this includes a bounded weak singleton m with the other three strongly shared. This is a finite-interval estimate, not a consequence of a vanishing complete-period mean. For a threshold giving no integer m the conclusion is vacuous. The proof concerns the mixed short-product fourth expansion before imposing shift distinctness; the previously controlled repeated-shift union can be subtracted afterward.

## 2. Three strong labels after dropping the weak modulus

For j=1,2,3 write
    g'_j=gcd(q_j,lcm of the other two among q_1,q_2,q_3),
    L_0=lcm(q_1,q_2,q_3).
Because gcd(q_j,q_4) divides m, primewise g_j divides m g'_j and hence g'_j ≳ T/m. The elementary prime-exponent inequality for the triple, exactly as for the strong four-modulus sector, gives
    (q_1 q_2 q_3)/L_0 ≥ sqrt(g'_1 g'_2 g'_3),
    L_0 << Q³ (m/T)^(3/2).                                  (3)

We need a corresponding bound on compatible short shifts of these three moduli. Restrict to |r_j|≤T_*=C T X^zeta (arbitrarily small fixed zeta with Schwartz tails power-small). Choose the last of the three moduli whose g'_j is minimal, say m_3. Then the successive CRT moduli G_2,G_3 satisfy G_3=m_3 and G_2 G_3≥m_3^(3/2), so G_2≥sqrt(m_3). The number of compatible shift triples is
    << T_* (1+T_*/G_2)(1+T_*/G_3)
    << X^eps T^(3/2) m^(3/2).                              (4)
For example expand the product and use m_3≳T/m, m≥1, T≥1; the terms T_*/G_2 and T_*/G_3 and the product T_*²/(G_2 G_3) are each at most a fixed power loss times sqrt(T) m^(3/2). This estimate is uniform also if m_3>T. Each compatible triple fixes the exact CRT class x≡x_* mod L_0.

All weights from those three pulses are bounded. We now sum the fourth, weak modulus while retaining signed cancellation in its pulse along the actual progression x=x_*+L_0u.

## 3. Signed weak-modulus average over q_4

Fix the other triple CRT data, and fix m|L_0 in the chosen dyad. Write q_4=m n with gcd(n,M)=1, M=L_0/m, n~Q/m. Since m<cT and Q=TK, n is greater than the upper endpoint of the central numerator band b~K by a fixed sufficient factor, on choosing c small. Put H=X_0/L_0. By (1),(3), H≫1 (bounded below by a fixed sufficiently large constant is more than needed).

The Poisson comb of the individual centered fourth pulse has nonzero b~K and coefficient T/q_4~1/K. Thus its sum on the actual progression, with the smooth x weight evaluated at (x_*+L_0u)/X_0, is bounded in modulus by
    <<_C (H/K) sum_{b~K} (1+H ||b M/n||)^(-C),              (5)
where the upper bound follows by Poisson summation in integer u; the terms over the other nearest multiples are absorbed by H≫1 and rapid decay. More precisely the coefficient and sign depend on q,b and the fixed smooth modes; after separating x or retaining uniform derivatives on the x scale, the same estimate holds by normalized partial summation. The phase e(b x_*/q_4) has modulus one. The nonzero numerator restriction comes from the true centered kernel; no artificial uniform random phase is used.

Average (5) over all q_4 with gcd(q_4,L_0)=m, discarding as a positive upper majorant any other conditions on q_4. Write j for the nearest integer to b M/n. The integer
    R_1=b M−j n
is NONZERO: otherwise n|b since gcd(n,M)=1, impossible from n≫|b|. For a distance shell at scale O(2^h/H), it obeys
    0<|R_1| << 2^h Q/(m H).
Use only shells up to constant distance (last shell trivial), so |R_1|≤n/2. Since L_0 is at least a fixed multiple of Q, M/n=L_0/q_4≳1, while |b|~K≫1, the nearest j is also nonzero. Hence b M−R_1 is a nonzero integer of polynomial height, and n must be a positive divisor of its absolute value. For fixed b,R_1 there are divisor-many possible n and thus q_4. The number of possible NONZERO residual integers R_1 in the shell is O(2^h Q/(mH)), with NO additive 1 (if the permitted magnitude is below one there are none). There are O(K) possible b, so summing the rapid decay shells in (5) yields the exact needed gain
    sum_{q_4:gcd=L_0,m} |R(q_4;x_*,L_0)|
        <<_eps X^eps (H/K) K Q/(mH)
        <<_eps X^eps Q/m.                                  (6)
Here sum_{q_4:gcd=L_0,m} is shorthand for gcd(q_4,L_0)=m, not a three-variable gcd. This is a signed Poisson/nearest-residue average over the weak modulus on the actual finite progression. It does not replace the interval by complete periods; the nonzero-residual fact is essential to avoid an extra H term.

## 4. Sum all triples and scale

For each possible L_0 there are divisor-many triples of moduli because all three divide L_0. Also the fixed m values in the selected dyad are divisor-many since m|L_0. For each such L_0, m, multiply (4) by (6). Sum over L_0≪Q³(M_0/T)^(3/2) from (3). Up to fixed dyadic factors and X^eps, the result is at most
    T^(3/2) M_0^(3/2) * (Q/M_0) * Q³(M_0/T)^(3/2)
      = Q⁴ M_0² .
This proves (2). Finally Q⁴=T⁴K⁴ and X_0 T²=T⁴Y, so the target comparison is exactly M_0² K⁴≤const Y. At balance Y~K⁴ a bounded weak m works, and (1) holds by a fixed power there. Outside this range the stated bound may be too large; in particular it does not uniformly control all adjacent boxes or generic multiple-weak tuples. A finite choice of which index is the sole weak one and dyadic m subdivisions causes only fixed/log losses.

This conditional progression estimate crucially sums actual q_4 using its divisor-constrained nonzero nearest residue. It neither assumes uniform random rotations nor extrapolates a complete-period cumulant. The case of two or more very weak singletons (which includes typical nearly coprime moduli) still has a joint two-or-more inverse congruence and remains open.

Independent geometric mathematical cross-check of §§1–4 passed.

## 5. Prime-power refinement: the loss m disappears

The crude individual inequality g_j|m g'_j in §2 overestimates the TOTAL loss when the weak fourth modulus is removed. Put h_j=g_j/g'_j (integer) for j=1,2,3. At a prime with exponents e_1,e_2,e_3,e_4 in q_1,q_2,q_3,q_4, write s_j=max_{i≤3,i≠j}e_i. Then
    v_p(h_j)=min(e_j,max(s_j,e_4))−min(e_j,s_j).
This can be positive only if e_j>s_j, so at most the unique strictly highest of the three strong moduli gains valuation from q_4. In addition the exponent is at most min(e_j,e_4)≤v_p(m). Thus the three h_j are pairwise coprime and their PRODUCT divides m. Consequently
    prod_{j=1}^3 g'_j ≳ T³/m,    L_0 << Q³ sqrt(m)/T^(3/2).  (7)

For the compatible triple shift count again order the minimum m_3=min g'_j last, so G_3=m_3 and G_2 G_3 ≥ sqrt(prod g'_j) ≳ T^(3/2)/sqrt(m). Also G_2≥sqrt(m_3), because prod g'_j≥m_3³. Hence
    G_2 ≥ c max(sqrt(m_3), T^(3/2)/(sqrt(m) m_3))
        ≥ c' sqrt(T) m^(-1/6),
the final inequality obtained by balancing the two monotone expressions (at m_3~T/m^(1/3)). Further m_3≥c T/m by the individual divisibility. Expanding the two compatibility factors gives
    (1+T/G_2)(1+T/G_3)
       << 1+sqrt(T)m^(1/6)+m+sqrt(T m)
       << sqrt(T m)
because 1≤m≤cT. Including the enlarged T X^zeta widths costs only X^eps. Thus (4) improves to
    compatible triple shifts <<_eps X^eps T^(3/2) sqrt(m).    (8)

The signed q_4-average (6) is unchanged. Summing over L_0≤C Q³ sqrt(M_0)/T^(3/2), with divisor-many triples and m values per L_0, yields
    Q³ sqrt(M_0)/T^(3/2) * T^(3/2) sqrt(M_0) * Q/M_0
       = Q⁴,
with all dyadic and divisor losses absorbed in X^eps. Therefore the entire selected one-weak sector has signed contribution O_eps(X^eps Q⁴), INDEPENDENT of the weak divisor dyad. Its only previous progression-length condition is now
    Q³ sqrt(M_0)/T^(3/2) << X_0.
Whenever Y≳K⁴, this holds by a power uniformly for M_0≤cT, since H=X_0/L_0 ≳ sqrt(T)Y/(K³ sqrt(M_0)) ≳ Y/K³ ≳ K. And Q⁴=T⁴K⁴≤const X_0T² in this range.

In particular at the top balance dyad Y~K⁴, all tuples with exactly ONE weak singleton and three strong singleton shared divisors are now controlled, not only bounded m. Combining with the earlier strong-shared finite-period lemma covers all tuples with at most one weak singleton, provided the same fixed threshold constants are used (a singleton is called strong when g_i≥c_* T, with c_* chosen small enough for the weak nonzero Fourier support argument). Generic tuples with two, three, or four weak singleton divisors are NOT covered, and other scales with Y<K⁴ retain the explicit bound Q⁴ rather than the claimed target. No complete-period transfer or full product-y estimate follows.

Independent geometric cross-check of the prime-power refinement passed; reviewed scope is the selected one-weak sector, not all moduli. Internal AI review, not human peer review.

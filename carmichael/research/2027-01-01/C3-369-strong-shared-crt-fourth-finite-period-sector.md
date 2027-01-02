# Strong shared-modulus sector of the mixed short-product fourth moment

January 1, 2027. This is an actual unconditional finite-interval bound for a structured modulus sector, arising from the exact complete-period connected-correlation criterion. It does not spuriously transfer complete-period independence to the remaining weak-cut incomplete tuples.

Use the true mixed short-product pulse chart, with positive integer moduli q_i~Q=TK, product scale X_0=T²Y, and each Schwartz pulse in displacement of width T. The four signs or the mixed supports do not affect the following absolute bound. Smooth outer modulus weights have bounded normalized norms. Define
    L=lcm(q_1,q_2,q_3,q_4),
    g_i=gcd(q_i,lcm_{j≠i} q_j),       m_* = min_i g_i.
For any threshold m_0≳T, the selected part of the fourth expansion with every g_i≥m_0 contributes absolutely at most
    O_eps(X^eps T² (X_0+Q⁴/m_0²)).                           (1)
In particular this sector is within the desired X_0 T² bound if
    m_0 >= c max(T, Q²/sqrt(X_0)) = c max(T,T K²/sqrt(Y)).
At the balance top dyad Y~K⁴, the mere strong singleton condition m_*≳T suffices. The estimate includes finite intervals with common period comparable to X_0; it does not rely on complete averaging in x.

## Shared-modulus condition and exact Haar necessity

Each fixed modulus pulse train has Fourier frequencies of size O(1/T) and excludes zero. For a partition of four such moduli into two groups with periods L_I,L_J, the possible common frequencies of the grouped products lie in gcd(L_I,L_J)^(-1) Z. If G=gcd(L_I,L_J)<c T, with c sufficiently small in terms of their fixed Fourier bands, then only the zero frequency can pair in the *exact complete common-period average*. The average factors as the product of the group means; in particular if either group is a singleton the product is zero. For a two-plus-two split the within-group factor is exactly its pair contraction, and the cross pair contractions vanish under this same frequency gap. Thus on a complete period a possibly nonzero connected cumulant must in particular have every singleton g_i≳T. This uses exact pulse Fourier support and uniform complete-period expectation only, NOT the finite x average. We now prove a bound on that genuinely selected modulus set without assuming the absent sector vanishes in the finite interval.

## CRT lattice count for the finite interval

For each prime, let e_1≥e_2≥e_3≥e_4 be the exponents among the four moduli (padding zeros). The valuation of L is e_1. The valuation of the product of their private factors q_i/g_i is e_1−e_2 (nonzero only for a unique maximal exponent). Hence primewise
    2 v_p(L) <= sum_i v_p(q_i)+sum_i v_p(q_i/g_i),
and therefore
    L² <= prod_i q_i prod_i(q_i/g_i),
    (prod_i q_i)/L >= sqrt(prod_i g_i) >= m_*².               (2)
In particular L≪Q⁴/m_*².

In a unit sampling of the physical x-interval (write x=x_0+theta, theta∈[0,1)), Schwartz tails allow restriction to |r_i|≤T_*=C T X^zeta for every product center x_0+r_i, with a fixed arbitrarily small zeta>0. The discarded global sums are arbitrarily power-small because all scales and effective integer ranges grow polynomially. For any fixed tuple of moduli, the shifts must satisfy
    x_0 ≡ −r_i (mod q_i) for all i.
Their compatibility is exact CRT compatibility with prime powers, no pairwise-coprime assumption required. Once a compatible shift vector is fixed, at most O(1+X_0/L) sample integers x_0 exist.

Order the moduli so the last has g_4=m_* (the minimum), and put
    G_i=gcd(q_i,lcm(q_1,...,q_{i−1})), i=2,3,4.
Sequential assignment of a compatible shift vector allows O(T_*) first shifts; for each successive variable r_i the congruence class modulo G_i is uniquely determined by the preceding compatible CRT class, giving at most O(1+T_*/G_i) choices. The identity
    G_2 G_3 G_4=(prod_i q_i)/L
follows by successive lcm multiplication. Crucially G_4=m_*, so (2) gives G_2 G_3≳m_*≳T. Thus
    (1+T_*/G_2)(1+T_*/G_3) << T X^{2 zeta},
    1+T_*/G_4 << X^zeta.
The first inequality follows simply by expanding the product, using G_2,G_3≥1 and G_2G_3≳T. The number of compatible shift quadruples is consequently at most O(T² X^{4 zeta}), uniformly in the moduli and including all repeated shifts. Distinct shifts only decrease this positive count. This is stronger than a naive T³ count from a single shared-gcd condition; choosing the last minimum-g_i modulus is essential.

Each principal product-pulse term has bounded amplitude. For a fixed common period L, each q_i is a positive divisor of L; hence the number of possible ordered modulus tuples for that L is divisor-bounded, O_eps(X^eps), independently of the g_i conditions. Summing the above compatible-shift count and its finite progression count over L≤C Q⁴/m_0², then integrating theta∈[0,1), bounds the selected absolute contribution by
    X^eps T² sum_{L≤C Q⁴/m_0²}(1+X_0/L)
     << X^eps T² (Q⁴/m_0²+X_0).
Here zeta is taken arbitrarily small and logarithmic factors are absorbed. This proves (1). The proof retains actual moduli and product centers; no random offsets, fixed-degree determinant conjecture, or Fourier-phase sign assumption is used.

## Scope

At balance on the highest product dyad, Q=TK, Y~K⁴, the condition necessary for a nonzero complete-period connected contribution (every g_i≳T) already gives a controlled finite-interval sector by (1). For smaller Y one may impose the larger threshold T K²/sqrt(Y) and obtain the same target. This does not show that the complementary weak-cut sectors have negligible finite-interval contribution: their complete-period means may vanish, but long incomplete periods can retain nonexact near-frequency correlations. The connected signed remainder is still open there. No full fourth moment or global C3 result is inferred.

Independent mathematical cross-check passed the prime-power inequality, minimum-last CRT assignment, compatible shift count, finite-period divisor sum and complete-period connected-correlation limitation.

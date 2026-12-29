# Actual reflected small-prime valuation law and its spectrum
2026-12-29. Root and alternative agent independently derive local laws from congruences. The local tensor is an exact CRT/Haar model; the preceding mixed-core-class expansions transfer its weighted values to true mixed arithmetic with arbitrary log precision under subpower conditions. It is not a spectral decomposition of the missing genuine prime–prime term.

Fix prime p, write v=v_p(N)≥0 and i=v_p(n),j=v_p(N−n). Under uniform residues modulo arbitrary large powers of p (equivalently Haar measure on Z_p), the joint mass ω_v(i,j) is

- i<j and i=v: (1−1/p)p^(−j);
- j<i and j=v: (1−1/p)p^(−i);
- i=j<v: (1−1/p)p^(−i);
- i=j=v: (1−2/p)p^(−v);
- otherwise 0.

For example, unequal valuations i<j force v=i, and j exact imposes a class mod p^j and not mod p^(j+1) with mass (1−1/p)p^−j. Equal i<v forces the other factor to have same valuation and unit opposite residue; equal i=v allows p−2 of the p leading residues. Both marginal distributions are π_i=(1−1/p)p^−i; the mass is symmetric. The CRT over distinct primes gives exact product densities in the mixed-core formula. The prime–mixed local factor is conditional on the prime side's valuation zero, ω_v(i,0)/π_0, giving 1 for i=0, p|N; (p−2)/(p−1) for i=0,p∤N; p^−i for i>0,p∤N; zero otherwise.

## Reversible local operator

Define K_v on ℓ²(π) by (K_v f)(i)=Σ_j ω_v(i,j)f(j)/π_i. It is self-adjoint by symmetry and stochastic by the marginal law. Each state i<v is an absorbing singleton. The tail i≥v has the stationary geometric distribution after subtracting v. On this tail the shifted kernel is exactly the v=0 kernel: if shifted i>0 then the other shifted j is zero deterministically, and if shifted i=0 the distribution on j>0 is proportional to π_j, with probability (p−2)/(p−1) of j=0. On functions constant on these two groups the transition matrix is

K_0 = [[(p−2)/(p−1), 1/(p−1)], [1,0]].

Its eigenvalues are 1 and −1/(p−1). The orthogonal complement has f(0)=0 and conditional mean on j>0 equal to 0; the operator annihilates it. Thus K_v has spectrum 1 (multiplicity v+1 including tail constant), −1/(p−1) (multiplicity one), and 0 on the remaining tail variation.

This gives a transparent spectral decomposition of the joint valuation distribution from multiplicative/local data; it should not be described as a conjectured property of ζ zero phases.

## Simple divisibility-bit kernel (sufficient for squarefree divisor weights)

In particular, for the Bernoulli bit I_p=1_{p|n}, marginal P(I_p=1)=1/p, define X_p=(p I_p−1)/√(p−1). Under reflection n↦N−n its correlation is

λ_p=1 if p|N, and λ_p=−1/(p−1) otherwise.

Indeed if p|N, the bits are necessarily identical; if p∤N, they cannot both be one. Thus for a real function f of the finitely many divisibility bits p≤B, expand in the orthonormal true local-product basis X_S=∏_{p∈S} X_p (including X_∅=1). Its coefficients are fhat(S)=E[f X_S]. Then exact CRT gives

E[f(n)f(N−n)] = Σ_{S} fhat(S)^2 ∏_{p∈S}λ_p.

Cross terms vanish because each distinct prime factor is mean zero on only one side. On the odd numbers for even N, fix I_2=0; all remaining negative eigenvalues have magnitude at most 1/2. In particular, writing fhat(∅)=mean and f_+ for the collection of nonconstant modes with nonnegative eigenvalues, we obtain the crude bound

E[f(n)f(N−n)] ≥ (Ef)^2 − (1/2)Var(f)

(and sharpen it by keeping any known positive terms). It is exact as an operator statement, not a useful positivity bound for an arbitrary high-energy sieve weight.

The cutoff P_B depends only on these divisibility bits because μ(d) vanishes off squarefree d. Its coefficients therefore have this structure. Passing to actual mixed weights and finite N requires the previously established core localization and weighted CRT/BV approximation (not simply identifying a full period ∏p≤B with the interval [1,N]). The model predicts the known mixed/self cancellation, not the unknown prime–prime contribution. It explains why no blanket positivity follows from the spectrum: genuine negative local eigenvalues exist, and the cutoff energy exceeds the main term scale. Any usable improvement must control their weighted contribution or use additional actual prime–prime information.


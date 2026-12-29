# An exact optimality principle for the rough-number predictor
2026-12-29. Root derivation; alternative agent found the useful predictor independently. No claim of new priority or Goldbach proof.

Let I=[N/2,N]∩Z, let B<N/2, and v(n)=1_{n prime}log n. To each integer associate its full vector of p-adic valuations for primes p≤B. This includes the smaller information set given by its divisibility bits. Every prime in I has the all-zero vector. Consequently for *any* real or complex function F of these features (even if F and the selected features depend on N), the optimal squared error over I is exactly

inf_F Σ_{n∈I}|v(n)−F(features(n))|²
= Σ_{p∈I} (log p)² − (Σ_{p∈I}log p)² / #{n∈I: P⁻(n)>B}.

Indeed split the finite least-squares sum into the feature classes. On all classes other than the all-zero one, v=0 identically, so the minimum is attained at zero. On the all-zero class the sample mean of v is the unique minimizer if the class is nonempty. The class consists of B-rough integers; if it were empty there could be no primes in I either, and the formula is interpreted with zero projection term. For sufficiently large N it is nonempty by PNT.

For ℓ=loglog N and B=⌊exp(log N/ℓ²)⌋, elementary Bonferroni gives rough-count #=|I|u_B+O_A(N/log^A N) for any fixed A, where u_B=∏_{p≤B}(1−1/p). Proof: choose truncation depth m=C_Aℓ, Σ_{p≤B}1/p≪ℓ and the next elementary symmetric tail bounded by (e Σg/m)^m; choosing C_A large bounds it by log^(-A−2)N. Every squarefree divisor involved is ≤B^(m+1)=exp(O_A(log N/ℓ))=N^o(1). The integer count error over all such moduli is N^o(1), negligible. The result also holds for arbitrary dyadic intervals of comparable length.

Mertens gives u_B∼e^(−γ)/log B and PNT gives Σ_{p∈I}log p∼|I|. Thus the squared energy explained by the global optimum is

(Σ_{p∈I}log p)^2 / #rough_I ∼ |I|/u_B ∼ e^γ |I| log N/(loglog N)^2.

The normalized rough predictor Q(n)=u_B^−1·1_{P⁻(n)>B} therefore attains the explained energy to leading order (in fact the exact optimal coefficient is Σ log p / #rough_I). All remaining energy is still asymptotic to |I|log N. This is a genuine improvement over an arbitrary poorly chosen small-factor predictor, but a definitive limit on *all* functions of this low-prime feature vector for absolute L² approximation. It is not a limitation on signed reflected correlations, use of additional features, or the Goldbach convolution itself. The proof is elementary; priority not asserted.

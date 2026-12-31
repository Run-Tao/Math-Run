Independent AI cross-audit: passed on both the phase model and the stronger deterministic rare-residue construction. These are artificial coefficient/residue-set countermodels, NOT counterexamples to the actual arithmetic cyclic divisor count or its F4 conjecture.

# A finite-interval fourth-moment obstruction for abstract high-frequency coefficients

Internal diagnostic, 31 December 2026. This is NOT a counterexample to the actual fixed-(t,z) divisor count. It constructs high-frequency rational Fourier coefficients satisfying the same generic per-denominator norm bounds, the exact complete-period fourth estimate, the finite-interval variance, the pointwise cap, and even positivity after adding the low mean, but whose finite-interval fourth moment is power-larger than the target. Thus any proof of the actual F4 must use further arithmetic structure of its inverse coefficients, not only those established estimates.

Let A→infinity, take Q=A² up to fixed factors, and choose any J≥1 with J≪A by a fixed power (for example J=A^(1/3) on the balanced hard ray). Take primes p in [A,2A]. By the prime number theorem their number is ≍ A/log A. Divide all or a fixed positive fraction of them into
    R=floor(sqrt A)
disjoint blocks B_j with cardinalities ≍sqrt A/log A; this is possible for sufficiently large A. Fix an integer interval I of length Q contained in [Q,3Q], and choose distinct integer centers q_j∈I, to be specified.

For each p in block B_j and nonzero r mod p, define
    G_{p,r}=(sqrt J/A) e(−r q_j/p).
All other denominations and numerators have coefficient zero. Let
    f(q)=sum_{p,r} G_{p,r} e(r q/p)
        =(sqrt J/A) Σ_{j=1}^R Σ_{p∈B_j} c_p(q−q_j),
where c_p(n)=p−1 if p|n and −1 otherwise is the prime Ramanujan sum. The polynomial is real-valued and has only reduced denominators p>J, so it is entirely a high-frequency part.

The per-denominator squared norm satisfies
    Σ_{r mod p}^* |G_{p,r}|²=(p−1) J/A²≪J/p.
The exact complete-period fourth estimate of the earlier D4 argument therefore applies. It can also be seen directly here: in any zero-frequency relation of four reduced prime denominators, each prime must occur at least twice; the two-pair and all-equal cases are bounded by the same Cauchy calculation. The normalized full-period fourth moment is consequently O_epsilon(X^epsilon J²).

The additive large sieve, since the reduced denominators are at most 2A and their spacing is ≳A^−2, gives for every interval of length Q,
    Σ_{q∈I'} |f(q)|²≪(Q+A²) Σ_{p,r}|G_{p,r}|²
                   ≪Q J/log A.
This holds for every selection of the centers (the phases do not change coefficient norms).

The pointwise cap also holds. For nonzero n of polynomial height,
    |Σ_{p∈B_j} c_p(n)|≤#B_j+Σ_{p∈B_j,p|n}p
                        ≪ A(1+omega(n))≪X^epsilon A.
Since the q_j are distinct, at most one block has q−q_j=0. Its sum is at most (2A)#B_j≪A^(3/2)/log A. Summing all other blocks with the preceding estimate and the factor sqrt J/A yields
    |f(q)|≪X^epsilon sqrt(A J)
for q in the polynomial-height ranges. Moreover c_p(n)≥−1, hence
    f(q)≥−(sqrt J/A) #primes≥−C sqrt J/log A.
For large A the synthetic full function F_model(q)=J+f(q) is nonnegative, with low part the constant J and high part f. Thus positivity and the low-part bound do not remove this abstract obstruction. We do not claim F_model is integer-valued or has the divisor-congruence representation of the genuine count.

## Choice of centers with many large spikes

Choose q_1,...,q_R uniformly without replacement from I. For each block define the unshifted polynomial
    f_j^0(n)=(sqrt J/A) Σ_{p∈B_j} c_p(n).
At its own center its contribution is deterministic:
    f_j^0(0)=(sqrt J/A) Σ_{p∈B_j}(p−1)
            ≍sqrt(A J)/log A.
Fix j and condition on q_j. For i≠j, q_i is uniform on I excluding q_j, so the difference q_j−q_i ranges over an interval of length Q with at most one omitted point. The ordinary additive large sieve, now restricted to the i-th block, gives
    E[|f_i^0(q_j−q_i)|² | q_j]
       ≪ (J/A²) Σ_{p∈B_i}(p−1).
By Cauchy over the at most R−1 other blocks,
    E[|Σ_{i≠j} f_i^0(q_j−q_i)|² | q_j]
       ≪ R (J/A²) Σ_{all p}(p−1)
       ≪ R J/log A.
This calculation needs no independence of the other centers after conditioning. By Markov's inequality the probability that the other blocks cancel more than half the own contribution is
    O(R log A/A).
The expected number of such bad centers is O(R² log A/A)=O(log A), whereas R≈sqrt A. Consequently there exists a choice of distinct centers with at least R/2 good centers, for sufficiently large A.

At every good center,
    |f(q_j)|≫sqrt(A J)/log A.
Therefore, for this choice,
    Σ_{q∈I}|f(q)|⁴
       ≫ R A² J²/(log A)^4
       ≍ Q J² sqrt A/(log A)^4.
If A is a fixed positive power of X, this exceeds X^epsilon Q J² for every sufficiently small fixed epsilon. It is a genuine finite-interval obstruction for arbitrary arrays with the previously established norm properties and pointwise cap, despite their exact complete-period control.

The actual G_{d,r} arising from inverse-residue intervals have additional non-arbitrary phases and divisor compatibility. This construction does not represent those coefficients and is not an actual arithmetic counterexample. It precisely identifies why generic large-sieve estimates, exact diagonal energy and pointwise bounds alone cannot settle F4.


## Stronger deterministic version with per-denominator pointwise control

The preceding phase model does not obey an O(1) pointwise bound for each individual high prime denominator. One can in fact preserve that additional property, as well as integrality and positivity of the synthetic full count, while retaining a power failure of F4. This version uses arbitrary residue sets rather than arbitrary single phases, and is a closer model of the actual inverse-residue Dirichlet coefficients.

Take primes p∈[A,2A] again, but partition them into
    R=floor(sqrt(A/J))
blocks of sizes ≍sqrt(A J)/log A, with J≪A by a fixed power. For simplicity take J integral (rounding changes constants). For each block j select J integer centers q_{j,1},...,q_{j,J} in I; select all R J centers globally distinct, which is possible since R J≈sqrt(A J)≪Q. For each prime p in block j set
    C_p={q_{j,1},...,q_{j,J} modulo p}.
Collisions can only reduce its size, so |C_p|≤J. Define
    F_model(q)=Σ_p 1_{q mod p∈C_p},
    mu=Σ_p |C_p|/p,
    f(q)=F_model(q)−mu.
Then F_model is a nonnegative integer-valued periodic function, the low part is its constant mean mu≪J/log A, and every individual high denominator term
    f_p(q)=1_{q mod p∈C_p}−|C_p|/p
has absolute value at most one. Its nonzero reduced Fourier coefficients are
    G_{p,r}=p^(-1) Σ_{x∈C_p} e(−rx/p),
and Parseval gives Σ_r^*|G_{p,r}|²≤|C_p|/p≤J/p. Thus the generic variance and complete-period D4 estimates apply exactly as above.

At any chosen center q_{j,k}, every prime in block j contributes one, and all other indicator contributions are nonnegative. Hence
    f(q_{j,k})≥#B_j−mu≫sqrt(AJ)/log A
for sufficiently large A, since J≪A by a fixed power.

For any integer q in the polynomial-height interval, at most one of the selected centers equals q. Every other hit requires a prime p∈[A,2A] dividing a nonzero polynomial-height integer q−q_{j,k}. There are O(log X/log A) such prime divisors for each center, which is O(1) when A is a fixed positive power of X, or subpower in the broad polynomial-height convention. Sum over the O(RJ) centers and add the at most one own-block cardinality to obtain
    F_model(q)≪X^epsilon sqrt(AJ).
As mu is smaller, the desired high-part pointwise cap also holds. No randomness or probabilistic independence is used in this deterministic version.

All R J≈sqrt(AJ) distinct centers belong to the finite interval I, so
    Σ_{q∈I}|f(q)|⁴≫R J (A J)²/(log A)^4
                    ≍Q J² sqrt(AJ)/(log A)^4.
At balanced J=A^(1/3), this is a power failure despite every per-denominator term being a centered rare residue indicator, the actual generic coefficient norm bound, nonnegative integer full function, correct low and high caps, variance and complete-period fourth energy.

This still is NOT an actual F_{t,z} counterexample: the residue sets C_p were chosen freely by the centers. In the genuine count they must be the modular inverses t l^(-1) of one short affine progression in l, with prescribed relation to p and z. Proving F4, or the weaker correlated-sample second moment, must exploit exactly that missing arithmetic restriction.


## Appendix: the arbitrary-residue obstruction can also satisfy all fixed common-support bounds

This is an abstract countermodel only. It does not realize the arithmetic inverse-progression sets of the cyclic divisor problem.

Take the hard balanced scale A tending to infinity, J=A^{1/3} up to rounding, and Q comparable to A^2. More generally the construction works for J between two fixed positive powers of A with J=o(A) by a power. Let Π be the primes in [A,2A], of cardinality P comparable to A/log A. Set R=floor(sqrt(A J)), so R<A and R/J tends to infinity by a power. Choose R consecutive integers x_1,...,x_R inside [Q,2Q]. For each p in Π, independently choose a uniformly random J-element subset I_p of {1,...,R} (integer rounding understood). Let C_p be {x_i mod p : i in I_p}; its cardinality is exactly J because R<p. Set
    F(q) = sum_{p in Π} 1_{q mod p in C_p},
    f(q) = F(q)-μ,   μ=sum_p J/p.
Thus F is a nonnegative integer-valued sum of genuine residue indicators, although their residue sets are arbitrary and randomly constructed.

For each center x_i its own support degree D_i= #{p:i in I_p} is a sum of independent Bernoulli random variables of mean P J/R, comparable to R/log A. Chernoff's bound makes the probability that any one D_i is outside [mean/2,2 mean] at most 2 exp(-c R/log A). A union bound over R centers implies that all have these degree bounds with probability tending to one. Since μ is comparable to J/log A and R/J tends to infinity, f(x_i) is at least a constant times R/log A on this event. (Other incidences at the centers can only increase F.)

We next prove that all ordinary physical q,q' in [Q,2Q], q distinct from q', have common modulus support O(J), simultaneously. For any p, at most one of the R centers is congruent to q modulo p, and at most one is congruent to q'. If these are the same center, then p divides the nonzero integer q-q'; there are O(1) such primes p~A, uniformly since Q~A^2. For all remaining p that possess both eligible centers, they are two distinct fixed indices. The probability both are chosen in I_p equals J(J-1)/(R(R-1)), at most C J/A. These events are independent over different p. Hence the expected count of this second type of common support is at most C A/log A * J/A = C J/log A. For independent Bernoulli variables of total mean λ, the probability of at least H successes is at most (eλ/H)^H for H>λ, by the exponential Markov bound or factorial moment. Taking H=c J with a sufficiently large fixed constant c makes this probability at most exp(-c' J log log A) for large A. There are O(Q^2)=O(A^4) distinct ordered q-pairs. Since J grows as a fixed positive power of A, the union bound tends to zero. Together with the first O(1) type this proves an O(J) common-support bound for every distinct q-pair with probability tending to one. This matches, and is slightly stronger than, the actual cyclic pair divisibility bound O(X^epsilon J).

The same argument applies simultaneously to every fixed number k of distinct physical q rows. Primes sharing any two eligible center indices are among prime divisors of one of the nonzero pair differences, hence O(k^2). Otherwise the k eligible indices are distinct, and the probability they are all in the uniform J-element set is at most (J/R)^k, independently for each prime. The expected common support is at most P(J/R)^k. Applying the same Bernoulli tail with H=C_k[log A + A(J/R)^k] and sufficiently large C_k dominates the polynomial number O(Q^k) of row k-tuples. For any fixed list of k's, all corresponding common-support bounds hold with probability tending to one. At the balanced J=A^{1/3}, A(J/R)^k is O(1) for k>=3, so every fixed triple or higher common support is O_k(log A). No such higher-support assertion is claimed for the actual arithmetic array.

The pointwise cap is deterministic away from the centers: if q differs from every x_i, a contributing p divides one of q-x_i, and for each i there are at most O(1) primes p~A dividing that nonzero, polynomial-height integer. Thus F(q)=O(R). At a center x_i, contributions from that particular center are D_i=O(R/log A) on the degree event, and all other centers contribute O(R) by the same divisor argument. Therefore throughout the physical polynomial-height interval |f(q)|=O(R)=O(sqrt(AJ)).

The Fourier coefficients for each p are G_{p,r}=p^{-1}sum_{x in C_p} e(-r x/p) for r nonzero modulo p. Parseval gives sum_r |G_{p,r}|^2 <=J/p. Each individual centered modulus polynomial has pointwise modulus at most one. The same additive large sieve and complete-period fourth diagonal arguments of the cyclic divisor note apply verbatim: the finite variance bound is O(X^epsilon Q J), and the exact complete-period fourth moment is O(X^epsilon J^2). There are no low denominators except the removed mean.

Nevertheless on the intersection of the high-probability events just described (which has positive probability for sufficiently large A) the fourth moment over the physical interval obeys
    sum_{q~Q} |f(q)|^4 >= c R (R/log A)^4
       = c A^2 J^2 R/(log A)^4.
Since Q~A^2 and R is a positive power of A, this violates the desired finite-interval fourth bound Q J^2 X^epsilon for sufficiently small fixed epsilon (A a fixed power of X). Thus even the common-support bound from actual affine inverse divisibility, together with any fixed number of natural higher-order support bounds in this model, is insufficient if used only as an abstract incidence property alongside variance, exact diagonal, positivity, coefficient norms, and pointwise cap.

This proves an insufficiency of a cluster of abstract inequalities, not a counterexample to the actual cyclic divisor fourth moment or sampled Carmichael count. The arbitrary C_p do not satisfy C_p={t l^{-1} mod p : l in the prescribed affine t-progression associated with p}.

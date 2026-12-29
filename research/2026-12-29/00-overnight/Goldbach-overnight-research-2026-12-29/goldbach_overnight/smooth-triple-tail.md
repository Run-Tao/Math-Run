# A specific smooth-triple negative tail budget
2026-12-29. Root derivation motivated by genuine finite negative-tail decomposition; to be independently cross-checked. Uses only a standard two-linear-form upper-bound sieve (same input as small-cofactor-tail proof), prime harmonic upper bounds, and exact finite divisor algebra. It does not estimate every negative tail.

Fix K>1, let even N tend to infinity, B=√N/(log N)^K, P_B(n)=−Σ_{d|n,d≤B} μ(d)log d, L=Λ−P_B, G=N𝔖(N). Let n=pqr, distinct primes p<q<r≤B and n>B. Let k count how many of pq,pr,qr are at most B. Since pqr>B, direct expansion gives L(n)=−log n,−log r,+log p,+log n for k=0,1,2,3 respectively. For m=N−n prime>B, L(m)=log m.

## k=1 (all smallest factors): o(G)

When k=1, pq≤B (it's the smallest pair), so n=pqr≤B². Distinct ordered prime triples represent each integer at most once. Thus

Σ_{n+m=N, n as above, k=1, m prime>B}|L(n)L(m)|
≤ B²(log N)² = N(log N)^{2−2K}=o(G).

No sieve is needed.

## k=0 and a small least factor: uniform bound

Fix 0<ε≤1/4 and restrict p≤N^ε. k=0 means pq>B. The bound pqr≤N and r>q imply p q²<N. Therefore

B/p < q < √(N/p).

For each such prime pair p,q fix r as variable. If gcd(pq,N)>1, the condition m=N−pqr prime forces m to be a prime divisor of pq, at most q≤B, excluded. Otherwise apply a standard upper-bound sieve to the two linear forms r and N−pq r. Take the outer interval 1≤r≤Y=N/(pq); since p≤N^1/4, q≤√(N/p), Y≥N^3/8. The sieving parameter z=Y^1/4 is less than B for all large N. The root count at a prime ℓ equals 1 when ℓ divides pqN, and 2 otherwise (for ℓ=2, N even, root count 1). Relative to the Goldbach singular product, the local factor is at most C pq/φ(pq). The same two-dimensional upper-bound sieve as in small-cofactor-tail.zh.md, with the ≤z prime exceptions handled by O(z)≪Y/log²Y (uniform since Y≥N^3/8), gives

# admissible r ≪ 𝔖(N) N/[φ(pq)(log N)²].

The constant is uniform in p,q,ε. Both |L(n)| and |L(m)| are ≤log N; p,q distinct. Hence summing absolute weights gives at most

C G Σ_{p≤N^ε prime} (p−1)^−1 Σ_{B/p<q<√(N/p), q prime}(q−1)^−1.

For ε≤1/4 and fixed K, x=B/p has log x≥(.25−o(1))log N. With y=√(N/p), using π(t)≪t/log t and partial summation gives

Σ_{x<q≤y}(q−1)^−1 ≪ [1+log(y/x)]/log x
≪_K [log p+loglog N]/log N.

Finally Σ_{p≤N^ε}log p/(p−1)≪ε log N (if N^ε<2 the sum is empty), and Σ_{p≤N^ε}1/(p−1)≪loglog N. We conclude

Σ_{n+m=N, n=pqr as above, k=0, p≤N^ε, m prime>B} |L(n)L(m)|
≪_K [ε+(loglog N)²/log N] G.

The proof controls the absolute negative-positive contribution only for a fixed smooth squarefree triple class with genuine prime positive endpoint; the k=0 range p>N^ε remains, as do smooth numbers with repeated factors or other ω, and positive non-prime endpoints. It applies to B=√N/log^K rather than claiming the finite experiment's B≈√N has a small k=1 contribution. This provides a principled partial reduction of the numerically prominent smooth-triple class, not a pointwise bound for the total L*L or a proof of Goldbach.

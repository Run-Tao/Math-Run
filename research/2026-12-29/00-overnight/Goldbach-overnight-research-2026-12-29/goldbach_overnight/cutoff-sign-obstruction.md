# Truncation-invariant obstruction to an absolute negative-tail strategy
2026-12-29, recovered exact mathematical argument after environment reset. This is an elementary consequence of truncation asymptotics, not a priority claim or proof of Goldbach.

Let N run through even integers; G=N𝔖(N)≫N. Functions may depend on N, convolution evaluated at N on positive n. Assume P real, P(p)=0 on primes p>B, B≤N^(1−δ) for some fixed δ>0, sup |P|≤N^{o(1)}, and (P*Λ)(N)=G+o(G). Let V(n)=log n on primes n>B, zero otherwise, E=Λ−V. E is supported on O(B+√N log N) integers, with |E|≤log N. Therefore for any A of subpolynomial sup norm, (A*E)(N)=o(N)=o(G).

Set L=Λ−P and L⁺=max(L,0), L⁻=max(−L,0). In the mixed sum replace Λ(m) by V(m) at cost o(G). Among n prime powers P vanishes on the large primes; the remaining sparse support contributes o(G). Consequently

Σ_{n+m=N, Λ(n)=0, m>B prime} P(n)log m=G+o(G).

In this subset L⁻(n)=max(P(n),0)≥P(n) and L⁺(m)=log m. All terms of L⁻*L⁺ are nonnegative, giving

(L⁻*L⁺)(N)≥(1−o(1))G.

Since L*L=L⁺*L⁺+L⁻*L⁻−2L⁻*L⁺, absolute negative cross-contribution is at least (2−o(1))G. This does NOT bound the signed total. Aiming at a lower bound ≥−(1−η)G requires same-sign compensation ≥(1+η−o(1))G. It cannot follow solely from dropping same-sign terms and shrinking the negative cross mass.

If additionally P*P=G+o(G), let U=L−V=E−P. Then V*U=V*E−V*P=−G+o(G), U*U=E*E−2E*P+P*P=G+o(G). Hence L*L=V*V−G+o(G). All known main terms precisely cancel, leaving the actual large-prime convolution. This is not a no-go result for all sieve methods; it explicitly identifies the cancellation still needed. To obtain true prime representations from a weighted prime-power sum, a sufficiently large positive margin over strict-power errors is necessary.

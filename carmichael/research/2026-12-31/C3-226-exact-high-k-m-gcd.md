Independent AI cross-audit: passed. The simple divisor recovery and scale transfer are correct for exact residuals, but the near-residual extension does not yield a generic saving.

# High common gcd of k and m in the exact normalized equation

Internal restricted arithmetic note, 31 December 2026. This is the elementary exact-tuple deletion associated with the common content of the real cubic order. It does not restrict generic tuples or give a large-field discriminant upper bound.

Let positive integers a<b<c, m,k obey the exact normalized equation
    k abc=mQ+S, Q=ab+bc+ca, S=a+b+c.
Use h=ak−m>0, s=b+c, t=1+a²k. The exact identity
    h Q=t s+a
follows by subtracting the normalized equation from ak Q. All variables have polynomial height in X. The argument does not actually need pairwise coprimality or primality, although the main application is the actual normalized Carmichael tuples.

Put g=gcd(k,m). Since g divides both k abc and mQ, it divides S, and consequently
    s≡−a (mod g).
For fixed a,k,s, the positive integer h is a divisor of the fixed positive integer ts+a. Each such h fixes Q=(ts+a)/h, then bc=Q−as, and b,c are the roots of the quadratic with this product and sum s; there are at most two ordered choices. Also m=ak−h is fixed. Thus each fixed a,k,s has O_epsilon(X^epsilon) actual completions, uniformly.

For dyadic A≤B≤C, a≈A,b≈B,c≈C,k≈K (or k≤O(K)), fix a,k and enumerate g|k with g≥G, a divisor-many list. The residue condition leaves O(1+C/g) options for s since s≈C. Summing gives
    N(gcd(k,m)≥G)≪_epsilon X^epsilon AK(1+C/G).
In the hard ranges G≤O(K)≪C, the main form is AK C/G; if no such g is possible the sector is empty. No extra factor for the m-divisibility is claimed: h is already counted as a divisor after fixing s.

At the balanced T21 endpoint A=B=C=T³, K=T, this is T^(7) /G up to X^epsilon. Hence every fixed power-large G=T^eta gives strict local saving.

On the neighboring ray A=T^(3−delta), B≈C=T³, K=T^(1+4delta/3), it is T^(7+delta/3)/G, so G≥T^(delta/3+eta) gives a strict saving below T^7 for any fixed positive eta and sufficiently small epsilon.

At the historical T35 scales (A,B,C,K)=(T^4,T^5,T^5,T^3), this is T^12/G; every power-large G deletes a strict sector relative to the historical T^12 count. To reach the conjectural endpoint T^(35/3) in that particular box, it suffices that G≥T^(1/3), and a power-smaller reciprocal cutoff (larger G) gives strict saving.

These are exact normalized-equation estimates; the symbolic factor g also divides h but this does not supply another independent factor of g. In the real cubic Delone–Faddeev order, common content coming from g can reduce the maximal discriminant, but a power-large g is already sparse in the actual tuple count. This is not a generic field-discriminant cutoff.

## Weighted exact-residual and nonzero near-residual scopes

For k≈K, attach weight 1/k to each tuple. The exact e=0 sector above then has weighted count
    M_{e=0,g≥G}≪_epsilon X^epsilon A(1+C/G).
In the reviewed mixed harmonic stationary transfer, the prefactor N/J is at most O(K), while the endpoint square weights and radial decay are summable. Therefore the exact e=0, high-g harmonic contribution is
    ≪_epsilon X^epsilon K A(1+C/G).
Compared with the sufficient full harmonic target ABC K/J, its main ratio is J/(BG) when B≈C and G≪C. At balanced J≈B this is a strict saving for any fixed power-large G; on the adjacent ray J/B=T^(delta/2), it is strict for G≥T^(delta/2+eta).

It is important not to apply the exact-residue estimate unchanged to a nonzero corrected near residual e=k abc−mQ−S. In that case
    hQ=t s+a+e,
    g|S+e, hence s≡−a−e (mod g).
For each fixed integer e, the same divisor recovery works on actual positive h,Q (the divisor target is then nonzero positive). Thus a shell with |e|≤E_* has only the weaker weighted bound
    ≪_epsilon X^epsilon A(1+C/G)(1+E_*).
For the nonzero e portion, 1+E_* may be replaced by O(E_*) whenever E_*≥1, and the portion is empty when E_*<1. Substituting the stationary tolerance E_*≍W K BC/(b0 N) into the reviewed shell sum bounds this nonzero portion by
    ≪_epsilon X^epsilon A(1+C/G) K BC/J.
Its main ratio to the sufficient full target is C/G, which does not give a saving for G≤O(K)≪C. Thus the useful gcd deletion in this simple argument is genuinely an exact-e=0 result, and not a generic signed near-shell theorem.

No global exponent improvement is asserted.

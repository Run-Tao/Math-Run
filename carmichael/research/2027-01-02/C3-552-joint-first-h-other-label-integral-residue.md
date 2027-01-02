# Joint first-h projection modulo p²p': exact other-label residue from full integral k gap
Candidate for independent audit. This is a genuine necessary CRT projection of actual full distinct pairs, with positive enlargement and a newly smaller zero Fourier mode. It is not a bound on the nonzero Fourier aggregate.

## 1. Exact full arithmetic and additional residue
Use coprime positive first labels p=a1, p'=a2, L=p p', d=p'−p≠0, H_a=p+p'. Write physical Q0=bc, s=b+c, pairwise units relative to p,p' as in the direct low-gcd pair chart. The actual full vertices obey
 k_i a_i Q0=m_i(Q0+a_i s)+s+a_i,
 Q0 h_i=s(a_i m_i+1)+a_i,
 m_i+h_i=a_i k_i.
Thus (Q0+a_i s)h_i=s+a_i+a_i² s k_i. Let δ=m2−m1, u=k2−k1, and t=(Lδ−d)/Q0∈Z so Q0 t+d=L δ. The t-integrality follows by subtracting the two q-only congruences; equivalently it is the inherited exact pair chart. From the q h equations
 p h2−p' h1=s t.
Therefore
 L u=s t+p δ−d m1=s t+pδ−d p k1+d h1.                    (1)
Multiply by Ls and substitute p² s k1=(Q0+p s)h1−s−p to obtain the exact REAL identity
 d p' Q0 h1=t s(Ls+p Q0)+d H_a s+d L−L² s u.              (2)
In particular reducing (2) mod c yields B's c-local k-gap projection, but we keep h1 and introduce a different actual necessary residue.

Multiply (1) only by s and reduce modulo p'. Since d≡−p mod p', and using the exact first relation to substitute p² s k1,
 0 ≡ s² t+pδ s+p² s k1−p s h1
   ≡ s² t+pδ s+Q0 h1−s−p mod p'.
Hence the full pair necessarily satisfies
 h1 ≡ Q0bar_{p'} (s+p−s² t−pδ s) mod p'.                  (3)
No division by s is performed; (Q0,p')=1 is the physical unit mask. The new residue uses actual integer u but u itself disappears modulo p'. It is not implied by the first h congruence modulo p² alone (no independence assertion; only both necessary for the actual full pair).

The first equation gives exact
  h1≡(s+p) overline(Q0+p s) mod p²
     ≡ L_p(b,c):=bbar+cbar−p(bbar²+cbar²+bbar cbar) mod p². (4)
The second equality follows by inverse expansion and Q0=bc (pairwise units p). Since (p,p')=1, (3),(4) combine into a unique residue `H1` modulo P=p²p'. The actual positive h1 lies in the fixed short H window (H~A M/B≈Z16 at the cap), which is much shorter than P; it is the unique h1 representative in that window. Let W_H be a nonnegative smooth periodic majorant of that window after scaling /P. Then for each actual raw tuple (p,p',b,c,t,δ) the majorant W_H(H1/P)≥1. The actual m/k/h1 reconstruction remains necessary only; other raw tuples may pass without full vertices. We do not count them as actual pairs, only use this positive upper bound. Since δ=(Q0 t+d)/L is unique once raw physical p,p',b,c,t satisfy the exact congruence, no extra δ multiplicity is introduced. Raw t bounds and all physical unit masks stay in force.

For fixed a pair, raw b,c,t count ≤X^ε T(1+Q/L) by the divisor count on Q0 in its one class mod L for each unit t; benchmark Z18. P exponent Z39, H exponent Z16, so the exact Fourier zero mode is O(H/P) times this raw count, Z^(−23+18)=Z^-5 per pair, dramatically smaller than direct target Z8. This is a real zero coefficient with actual raw positive support, not product of hypothetical independent densities. The Fourier index k has scale P/H=Z23 and Schwartz tails; all nonzero modes are still required.

## 2. Exact separable lift of the new p' character
Fourier expand W_H with scalar H/P, k integer. CRT gives phase
 e_{p²}(n L_p(b,c)) · e_{p'}(ω Q0bar (s+p−s²t−pδ s)),
 n=k overline(p') mod p², ω=k overline(p²) mod p'.
Choose any integer representative ω. Since pδ=(Q0 t+d)/p' is integer on raw support, its contribution can be lifted exactly:
 e_{p'}(−ω Q0bar pδ s)
 =e_{p'²}(−ω Q0bar_{p'²} s(Q0 t+d))
 =e_{p'²}(−ω [t b+d bbar+t c+d cbar]).                   (5)
Replacing the inverse by its p'² lift is legitimate because the argument multiplying it is divisible by p'. Shifting ω by p' also leaves the ORIGINAL product of characters invariant on the raw mask; no lift-dependent phase is omitted.

The remaining p' phase also becomes separated USING the actual raw mask Q0 t≡−d mod p'. Because δ, t, d etc come from raw unit support, t,d units modulo p'. Then
 Q0bar(s+p)−t Q0bar s²
 ≡ bbar+cbar−p t dbar+t²dbar(b²+c²)−2t
 ≡ bbar+cbar+t²dbar(b²+c²)−t mod p',                      (6)
since p≡−d mod p'. This uses no inversion of s. The full extra character is thus exactly
 e_{p'²}(−ω[t b+d bbar+t c+d cbar])
 e_{p'}(ω[bbar+cbar+t²dbar(b²+c²)−t]).
On raw support this factors into own b and c p'² inverse-linear phases and p' quadratic/inverse phases, with t-only scalar. It is valid to substitute (5)–(6) BEFORE expanding the raw t Q0 congruences; after expansion, individual terms need not satisfy them, but the complete sum does. Do not assert (6) on arbitrary tuples without that mask.

Use inverse product congruence t+d bbar_p cbar_p≡0 mod p and physical product tbc+d≡0 mod p' in the exact Fourier mask. Then the low-p cross kernel is again e_p(−(n−m d)x y) for m mod p, and the generic n−md unit branch remains a Fourier kernel. Other-label h digit retains e_{p'}(h t b c), with t unit. The new own p'² phase (5) varies in the high p digits of b,c; one cannot simply apply the previous tensor theorem that required smooth high p digit coefficients. Its local stationarity over p'² is explicit: for ω unit p', the Fourier transform in b mod p'² has high-digit derivative condition ξ≡ω(d bbar²−t) mod p', at most two low roots (prime p'), with completed coefficient ≤2/p' after normalization. This observation is not yet a proof of joint tensor transfer.

## 3. Exact auxiliary stationary subspace and warning on normalization
For prime p', ω unit and t,d units, denote own p'² factor including the own p' terms by g(z). If z=z0+p' j, inverse expansion gives
 g(z)=g_0(z0)e_{p'}(ω(d z0bar²−t) j)
on units z0. In the physical additive q'-mask kernel e_{p'}(h z w), view z,w mod p'². Its unnormalized matrix equals p'^(3/2) V_0 F_{p'} V_0^* on unit low residues, where V_0 e_{z0}=p'^-1/2 1_{z≡z0 mod p'} and F is normalized low Fourier. Multiplication by g and Fourier in full p'² coordinates replaces V_0 by an isometry V whose column for z0 is supported on high Fourier ξ with ξ≡ω(d z0bar²−t) mod p', and carries the exact high ξ phase e_{p'}(±Ξ z0) up to unit scalar. The two sides use opposite signs / conjugate factors according to the chosen Fourier convention.

For a≠0 mod p' the compressed modulation V* Mod(−p a) V has support only on z0,z0' sharing that derivative value, hence z0'=±z0, with high ξ orthogonality forcing z0−z0'≡±p a mod p'. Therefore z0'=−z0 and at most one ordered pair for a given nonzero a (for fixed sign convention). For a=0 it is the identity. A Fejér average in |a|≲U≪p', with unit operator-valued p factors, has compressed norm O(1/U) by block Schur (one diagonal coefficient and at most one matching offdiagonal per row). Same for V window. This is an exact stationary-fiber orthogonality feature, but by itself NOT a useful bound: the auxiliary full p'² Fourier kernel has unnormalized factor p'^(3/2), not √p'. The physical arrays are supported at most once in the high p' digit for fixed low labels (since B,C≪p p'), giving projection norms p'^-1/2 separately. One cannot multiply these geometric sparsity norms with the Fejér-compression gain for free (the same projection is involved), nor claim independent supports. The strongest immediate use of this observation alone is insufficient; a combined restriction estimate or actual signed average remains to be proved.

Independent mathematical AI cross-check passed Sections 1–3, including the exact second-label congruence and no s-unit assumption, the true product modulus and local separable lifted phase. No generic high signed estimate or external peer review is claimed.

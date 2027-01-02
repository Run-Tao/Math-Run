# Elementary Fourier deletions for the joint first-h CRT projection
Follow-up to the independently verified /agent_notes/c3/2027-01-02-joint-first-h-other-label-integral-residue.md. These are absolute bounds in the true raw projection, not new arithmetic density or a generic nonzero estimate.
Let P=p²p'~Z39, H~Z16, F=P/H~Z23. The exact positive projected count per fixed coprime a pair is given by Fourier expansion in integer k, coefficients O_J(F^-1 (1+|k|/F)^−J), with all physical t,b,c,δ support and unit masks retained. Raw tuple mass ≪X^ε M~Z18 by the actual divisor progression. Each phase has modulus one. Thus for any set of k frequencies, its absolute contribution is bounded by
 X^ε (M/F) Σ_{k in set} (1+|k|/F)^−J.
All aliases/tails may be retained via the exact infinite smooth Fourier expansion; in counting local modular modes below, split k into dyadic tails and use arbitrarily large J. A raw k=0 term is O(M/F)=Z^-5, as already proved.
- All |k|≤K0, with K0≥1, contribute O(X^ε M(1+K0)/F). Thus K0≤Z13 fits Z8 per pair. This is a genuine zero/low harmonic deletion.
- Nonzero k with p|k cost O(X^ε M/p)=Z5 at cap, since #nonzero multiples in shell length R is O(R/p) without artificial +1; same for p'|k. The zero k counted separately.
- More generally k≠0 and gcd(k,p')≥G costs O(X^ε M/G), sub-divisor witness g|p',g|k, using shell multiples O(R/g). This fits Z8 at cap for G≥Z10. Analogous gcd(k,p) statement when p composite (the CRT projection itself allows composite p). No conclusion about generic high-unit digits.
- In the CRT frequencies n≡k overline(p') mod p², ω≡k overline(p²) mod p', the band |ω|_{p'}≤W0, W0≥1, including ω=0, contributes
 O(X^ε (M/F)(1+W0)(1+F/p'))=O(X^ε (M/p')(1+W0))
in the cap where F≫p'. This directly counts actual short k representatives in each residue class per dyadic shell and restores the scalar. W0≤Z3 fits Z8. The condition is a selected Fourier band, not a physical deletion.
- Likewise |n|_{p²}≤N0 costs O(X^ε (M/F)(1+N0)(1+F/p²)), equaling O(X^ε M(1+N0)/F) at cap F≪p² (retain full shell bound for tails). N0≤Z13 fits Z8.
The residual high k, unit p,p' frequencies with generic high CRT residues still have raw coefficient mass ≍1 and raw count M; no aggregate beyond O(M) follows.

Independent mathematical AI review passed the stated sections. No generic signed mean, global endpoint or external peer review is claimed.

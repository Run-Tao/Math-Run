# Two shifted-square-modulus phases for the exact first residue

January 1, 2027. Exact algebra only; no discrepancy estimate, no new global exponent. Coordinator verified identity. Independent algebraic audit PASS (CRT, reciprocity, sign and correction scale).

Let a,b,c positive pairwise coprime, P=abc, Q=ab+ac+bc, S=a+b+c. The exact full-k equation kP=mQ+S defines unique residue m0∈[0,P) modulo P because gcd(Q,P)=1. Chinese remaindering gives
    m0/P ≡ −(b+c) overline{b²c²}/a
            −(a+c) overline{a²c²}/b
            −(a+b) overline{a²b²}/c   (mod 1).
Each overline is inverse for the modulus below it. Every hard first-residue count must control these exact linked residues, not three independent randomized phases.

Put q=bc, s=b+c, and use reciprocity overline{q²}/a + overline{a}/q² ≡ 1/(a q²) (mod 1). The first term becomes s overline{a}/q²−s/(a q²). Lift remaining terms to modulus q² by CRT. Modulo b², the lifted numerator is
    s overline{a} − b(a+c) overline{a²}
       ≡ c(overline{a}−b overline{a²})
       ≡ c overline{a+b} (mod b²),
where reciprocal factors c cancel from converting the b-modulus term. Modulo c² the symmetric expression is b overline{a+c}. Equivalently the lifted numerator is C_bc overline{a}−q overline{a²}, with C_bc≡c (mod b²), C_bc≡b (mod c²). Applying CRT again gives the compact identity
    m0/P ≡ overline{c(a+b)}/b²
            + overline{b(a+c)}/c²
            − (b+c)/(a b² c²)  (mod 1).
The new inverses are modulo b² and c² respectively, and all exist by pairwise coprimality. The sign of the ordinary rational term is negative. In hard comparable boxes its size is ≈1/(A B³), much smaller than M/(A B²)=M/P; it can be retained exactly, or enlarge the target interval by a rigorously bounded negligible amount.

This converts the three original modulus phases to two actual shifted reciprocal phases with squared moduli and removes a as a modulus. However fixing b,c gives composite modulus q²≈B⁴ and a interval A≲B, so completion in a alone is far too expensive. The required uniform/averaged trilinear short-window discrepancy remains unproved. The reformulation is exact and not evidence for independence or equidistribution.

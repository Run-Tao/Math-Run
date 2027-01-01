# Exact squared-phase Fourier chart and low-twist spectral deletion

1 January 2027. Internal local positive-frequency deletion for the actual pair shape, using the exact first-residue reciprocity identity. It gives no estimate for the generic short-window discrepancy or a new global C3 exponent.

## 1. Complete q-shift chart and exact aliases

Let positive pairwise coprime a,b,c lie in a dyadic box a≈A, b,c≈B, A≲B, q=bc≈Q≈B², s=b+c. Define, for an integer a unit modulo q,
    Ψ(a)=overline{c(a+b)}/b²+overline{b(a+c)}/c² (mod 1),
where the inverses use their indicated squared moduli. Then the exact first residue m0 of the full-k equation satisfies
    m0/(abc) ≡ Ψ(a)−s/(a q²) (mod 1).
This was proved in the first-residue reciprocity note.

Write e(x)=exp(2πix). For a=a0+q t, the elementary inverse expansion modulo b² gives a shift of −b t overline{a0²} in the numerator of the first term, since the c inverse cancels in the q t coefficient. Symmetrically modulo c² it gives −c t overline{a0²}. Chinese remaindering their fractions yields
    Ψ(a0+q t) ≡ Ψ(a0)−t s overline{a0²}/q  (mod 1).
All inverses exist. Consequently the complete q²-periodic twisted sum is exactly
    S(h,l)=Σ_{a mod q²,(a,q)=1} e(h Ψ(a)+l a/q²)
         =q Σ_{a0 mod q,(a0,q)=1,l a0²≡h s mod q} e(h Ψ(a0)+l a0/q²).
Here the t-sum is a complete geometric sum. In particular gcd(l,q)=gcd(h,q) is necessary, and l=0 gives zero when 0<|h|<q. For unit h,l, quadratic roots give the standard bound |S(h,l)|≪ε X^ε q; the more general bound ≪ε X^ε q gcd(h,q) follows by reducing the modulus by this common gcd. These are complete-period statements only.

Crucially, the alias grouping can be exact, not bounded in absolute value before grouping. Let w on Z/q²Z be supported on the positive a interval inside [0,q) and satisfy |w|≤1, for example an indicator times the correction phase e(−h s/(a q²)). Use discrete Fourier coefficients \hat w(l)=Σ_x w(x)e(−l x/q²). In the inversion identity q^{-2}Σ_l \hat w(l)S(h,l), group l=l0+q j, j mod q. For any root a0 mod q for l0, the j-sum equals
    e(h Ψ(a0)+l0 a0/q²)/q · Σ_j \hat w(l0+q j)e(j a0/q)
    =Σ_{x≡a0 mod q} w(x)e(h Ψ(a0)+l0(a0−x)/q²).
Since the support is in [0,q), this is just w(a0)e(h Ψ(a0)). Thus after grouping, a subset of twist residues l0 mod q corresponds precisely to the original short-a terms whose unique residue is
    l0 ≡ h s overline{a²} (mod q).
Taking absolute values on such a residue sector costs just the count of the actual a,b,c labels in it, not a completion factor or a q multiplicity. We take a signed representative l with |l|≤q/2.

## 2. Low signed residues

Assume 1≤h<min q in the row boxes (negative h is symmetric) and restrict 0<|l|≤L. There is an integer
    j=(l a²−h(b+c))/(bc)
with |j|≪ L A²/Q+h/B. The exact factorization is
    (j b+h)(j c+h)=h²+j l a².
For fixed a,l,j with j≠0 and nonzero right side, signed divisor factorizations give Oε(X^ε) possible positive b,c. All integers have polynomial height. Hence this part is bounded by
    X^ε A L (1+L A²/Q+h/B).
If j=0, then l a²/h=b+c≈B. If j≠0 but the right side vanishes, one factor on the left is zero, so one of b,c equals −h/j=l a²/h≈B. Both exceptional cases require l>0, h|l a² and l≈hB/A². At most O(1+(B/A²)gcd(h,a²)) such l exist per a. For each d|h, d|a² means a is a multiple of ∏p^{ceil(v_p(d)/2)}; the positive a-count is at most a fixed constant times A divided by this modulus, with no endpoint +1 if it exceeds the a interval. Therefore
    Σ_{a≈A} gcd(h,a²)≪ε X^ε A sqrt(h).
The exceptional (a,l)-count is ≪ε X^ε(A+(B/A)sqrt(h)); the remaining b,c split or other factor has O(B) choices. Combining, the number of actual labels in the low signed twist sector per h is
    ≪ε X^ε[A L(1+L A²/Q+h/B)+AB+B² sqrt(h)/A].       (1)
The residue l=0 cannot occur here because h<q and gcd(s,q)=1.

## 3. Reduced residues and large common gcd

Write g=gcd(h,q)=gcd(l,q), h0=h/g,l0=l/g. For fixed h, g ranges over divisor-many divisors. Because b,c are coprime, g splits as g=g1 g2 with g1|b,g2|c and coprime parts. Set b=g1 b0,c=g2 c0. The root congruence gives integer j via
    j b0 c0=l0 a²−h0(g1 b0+g2 c0).
It again factors exactly:
    (j b0+h0 g2)(j c0+h0 g1)=h0² g+j l0 a².
With |l0|≤L0 and j≠0, nonzero right side, divisor enumeration per fixed a,l0,j,g split gives
    X^ε A L0(1+g L0 A²/Q+h/B)
since |j|≪g L0 A²/Q+h/B. If j=0 then s=l0 a²/h0≈B; if the product vanishes then one of the actual factors b,c equals −h0 g/j=l0 a²/h0≈B. As previously, h0|l0 a², l0>0; the exceptional count is ≪X^ε(AB+B² sqrt(h0)/A) by the same gcd-sum argument.

Taking L0=L/sqrt(g), and summing divisor-many g and their divisor-many coprime splits, the enlarged sector |l|≤L sqrt(g) is therefore bounded by (1), with arbitrarily small losses absorbed in X^ε. If L0<1 there are no nonzero reduced residues in the sector. The equal-gcd condition rules out l0=0.

For the separate sector g≥G (regardless of l), the number of actual b,c with a fixed g|h dividing bc is ≪ε X^ε Q/g by the coprime splits and counts of positive multiples g1,g2. Thus all g≥G cost ≪ε X^ε A Q/G per h.

## 4. Adjacent hard-box scale and Fourier weight

On the adjacent ray X=T²¹, A=T^(3−δ), B=T³, Q≈T⁶, M=T^(4+δ/3), use H0=AQ/M≈T^(5−4δ/3) and L=T^(2+3δ/2). The small first-residue interval of interest has length O(M/(AQ))=O(1/H0), with harmless fixed constants. A constant times the height-one Fejér kernel of bandwidth F≈H0 (choose its constant sufficiently small to majorize the required interval) has Fourier coefficients O(1/H0) and support |h|<F. All nonzero frequencies satisfy |h|<q for large T. The zero mode contributes O(AQ/H0)=O(M).

In (1), the terms A L, A³ L²/Q, A L h/B are respectively bounded by T^(5+δ/2), T^7 and T^(7−5δ/6) for h≪H0. The two exception terms AB and B² sqrt(h)/A are at most T^(6−δ) and T^(11/2+δ/3). Therefore per nonzero h the low reduced-residue sector |l|≤L sqrt(g) contributes at most X^ε T^7 actual labels. Summing O(H0) frequencies with coefficient O(1/H0) preserves that endpoint absolute budget. The separate large-common-gcd sector g≥G=T^(2−δ) also costs ≪X^ε T^7 (constant factors are harmless). The tiny rational correction is included exactly in w, so no equidistribution approximation is presumed.

This controls a deterministic family of spectral terms in the exact grouped Fourier expansion. It does not imply that an actual label whose m0 is small belongs to that family for all frequencies, nor does it estimate the complementary generic |l|≫L sqrt(g), g<G phases or their cancellation.

## 5. Exact carry phase modulo q, and a harmless ordinary rational term

For any signed choice of derivative residue l≡h s a^{-2} (mod q), retain the same integer carry j=(l a²−h s)/q. The original CRT formula for h m0/P has first term −h s overline{q²}/a modulo one, which equals j overline q/a because j q≡−h s mod a. Reciprocity transforms it to j/(a q)−j overline a/q. The remaining terms are −h(a+c)overline{a²c²}/b and −h(a+b)overline{a²b²}/c. The derivative congruence modulo b gives h c≡l a², so the b-term simplifies to −l(a+c)overline{c³}/b, symmetrically for c. On lifting these two fractions to modulus q, their combined numerator is −l[a overline{s²}+overline s], by s≡c mod b and s≡b mod c. All inverses are units in their indicated moduli.

Thus the exact first-residue phase is also
    h m0/P ≡ j/(a q)−[j overline a+l a overline{s²}+l overline s]/q
             ≡ j/(a q)−[(j+h overline s)overline a+h overline{a²}]/q  (mod 1),
where the second equality uses l a²≡h s modulo q and all inverses in square brackets are modulo q.

As |l|≤q/2 and |h|≪H0, the signed carry satisfies |j|≪A²+H0/B. Hence |j/(a q)|≪A/Q+1/(BM). Removing the ordinary rational factor e(j/(a q)) changes the sum per frequency over at most O(AQ) actual labels by at most O(A²+AQ/(BM)), using |e(t)−1|≤2π|t|. This is below T^7 on the stated adjacent ray, and the same remains true after weighting O(H0) frequencies by O(1/H0).

The resulting modular phase involves only modulus q and an inverse-quadratic polynomial in a, with the additional integer carry j. This does not justify a completed inverse-square estimate uniformly in the short a interval: j is determined by the same h,a,b,c and the signed residue l, so it is not a free fixed coefficient. Generic carry correlation and cancellation remain unproved.
## Independent audit
The arithmetic and coordinating lanes checked the complete-period identity, grouping of aliases before absolute value, signed divisor branches (including zero-product exceptions), gcd-reduced twists, Fejér scale and carry identity with rational error. PASS. This is a restricted Fourier sector, not a full first-residue discrepancy estimate.

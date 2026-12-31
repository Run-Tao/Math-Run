# Exact product barrier for the short Eisenstein inverse-residue architecture

Research follow-up to [C3-167](C3-167-eisenstein-hermitian-triangle-and-symplectic-split.md). Independent AI-assisted mathematical audit: PASS; external human review pending. This is an obstruction to one elementary divisor-box count and a genuine sparse actual sector, not an obstruction to all Hermitian methods.

Let a<b<c be pairwise coprime positive integers of an actual normalized tuple, Q=ab+bc+ca, and k positive. All a,b,c are units modulo Q. For any nonzero integer q modulo Q, choose its least absolute representative, 0<|q|≤Q/2, and choose least absolute representatives x,y of q a^{-1}, q c^{-1} modulo Q. No coprimality of q with Q is needed to establish the following product lower bound. In particular x,y are nonzero.

## 1. The exact inverse lattice

The projected residue pairs lie in
    Λ={(x,y)∈Z² : a x≡c y mod Q}.
This has index Q (the defining linear map is surjective since a is a unit). Its basis is
    e=(c,a), f=(b,−(a+b)),
because both vectors lie in the lattice and det(e,f)=−Q. Thus if (x,y)=n e+m f,
    n=((a+b)x+b y)/Q,   m=(a x−c y)/Q.
The lift q is congruent to ac n+ab m modulo Q. In comparable B,C boxes, the basis is well conditioned at scale C: |n|+|m|≪max(|x|,|y|)/C. In particular any nonzero residue pair has max(|x|,|y|)≫C. This is an exact statement, not a random spacing estimate.

## 2. A multiplicative obstruction

Write
    a x−q=Q n0,  c y−q=Q m0.
If n0=m0=0, then ac|q, so |qxy|≥(ac)²≫aQ/c, since Q≤3c². If n0=0,m0≠0, then q=ax and |y|≥Q/(2c) by |q|≤Q/2, hence |qxy|=a x²|y|≥aQ/(2c). If m0=0,n0≠0, the bound is instead cQ/(2a)≥aQ/(2c). Lastly if both are nonzero, |x|≥Q/(2a), |y|≥Q/(2c) and |q|≥1, so |qxy|≥Q²/(4ac)≥aQ/(4c), since Q≥a². Thus uniformly
    |qxy|≥aQ/(4c).

Now suppose gcd(q,Q)=1, as required to recover a,c uniquely from x,y in the C3-167 divisor count (nonunit q was allowed only in the obstruction). The Hermitian norm residue gives
    Q | x²+xy+y²+kq²,
a positive integer, so each fixed q,x,y,k gives divisor-many Q and uniquely recovers a,c and then b. A rectangular box |q|≤V, |x|≤L1, |y|≤L2 therefore gives an upper bound Oε(X^ε K V L1 L2) if all data have polynomial height and V,L1,L2≥1.

But if the box contains even one actual tuple, V L1 L2≥aQ/(4c)≈AB. Consequently this raw divisor-box budget cannot by itself improve on AKB≈MB, even if a different multiplier is selected for every tuple. This is not a lower bound on the actual count, and does not exclude exploiting sparse parameter sets, multiplicity, signed cancellation or other Hermitian conditions. It only blocks an improvement based solely on shrinking the three residue ranges.

In particular q=a gives x=1, |y|≥Q/(2c) unless ac|a (impossible for c>1). The C3-167 bound AK(1+L) for |y|≤L is valid but its endpoint-sized window L≲(ABC)^(1/3) is empty asymptotically on the adjacent gap where B/(ABC)^(1/3) tends to infinity by a fixed power. At the balanced point it can match, but not improve, the elementary MB budget.

## 3. Actual sparse deletion of nearly minimal residue products

Assume B≈C, A≤B, and a fixed-power separated gap C/A→∞. Let Z≥1 satisfy Z=o(min((C/A)²,AC)). Count all actual tuples having any nonzero multiplier q, not necessarily a unit, with
    |qxy|≤Z aQ/c.
By the detailed case bounds above, n0 and m0 cannot both be nonzero (their lower bound relative to aQ/c is ≥Q/(4a²)≈(C/A)²), nor can n0≠0,m0=0 (ratio ≥c²/(2a²)). The case n0=m0=0 has ratio at least ac³/Q≈AC, also excluded. Hence n0=0,m0≠0 and q=ax. We have
    1≤|x|≤sqrt(2Z),    |m0|≤Z/x²+1/2≪Z/x².
The equation cy−ax=Q m0 reduced modulo c gives
    m0 b+j c=−x
for an integer j, with |j|≪|m0|+1 since B≈C and |x|=o(B). Also j is nonzero and its sign is opposite that of m0: otherwise the left magnitude is at least min(b,c), contradicting |x|=o(B).

Fix a,k,x,m0,j. Dividing m0,j by their positive gcd yields coprime positive coefficients of opposite sign for the rational relation λ b−μ c=±x/g, with λ,μ>0. The elementary C3-66 polynomial resultant gives divisor-many completions, uniformly in these fixed integer data. For clarity, put U0=λ+μ, V0=±x/g, s=b+c, t=1+a²k; then
    P(s)=U0² Q=λμ s²+[V0(λ−μ)+a U0²]s−V0²>0,
and P(s)|U0²(ts+a). Hence P(s) divides the nonzero integer U0² t² P(−a/t), where
    t² P(−a/t)=−(t V0+a(λ−μ)/2)²−a² U0²(t−1/4)<0.
Thus divisor-many P(s) and at most two s per value; b,c,h,m follow. All heights are polynomial in X by the stated box assumptions.

For a fixed x there are O((Z/x²)²) possible nonzero m0,j, so summing x gives
    N_lowprod ≪ε X^ε AK sum_{1≤|x|≤sqrt(2Z)} Z²/x⁴
              ≪ε X^ε AK Z².

This is a genuine actual deletion, not just a relaxed model. On the adjacent endpoint ray
    X=T²¹, A=T^(3−δ), B,C≈T³, M=T^(4+δ/3), K=T^(1+4δ/3), 0<δ≤1/100,
take Z=T^η with fixed 0<η<2δ. The conditions hold and the count has exponent 4+δ/3+2η<7. Thus outside a power-sparse actual sector, the best possible product of any three least residues |qxy| is even larger than the MB divisor-budget threshold by a fixed power. No generic counting upper bound follows; this is only a sharpened obstruction to the rectangular short-residue architecture.

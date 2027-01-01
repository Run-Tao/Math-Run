# An arbitrary-coefficient obstruction in the reciprocal-center Poisson chart

1 January 2027. A lower-bound example for a *uniform arbitrary-complex-coefficient operator inequality*. The allowed phases and Fourier-support scales are present in the actual unfiltered smooth reciprocal-center chart. The example uses deliberately altered coefficient phases; it is not a counterexample to the original positive center variance, the arithmetic counting problem or the C3 conjecture.

## 1. Allowed modes and normalization

Use adjacent hard boxes A=T^(3−δ), B=T³, Q≈B², M=T^(4+δ/3), K=M/A, ρ=A/B=T^(−δ), with fixed 0<δ≤.1 and X=T²¹. Thus ρ→0. A reciprocal center is
    ξ=h/n,    h=a k−m, n=a m+1,
and in the inverted variable t=1/ξ≈B the integer h at a prescribed t is
    H_{a,k}(t)=(1+a² k)/(t+a),
    m_{a,k}(t)=a k−H_{a,k}(t)=(a k t−1)/(t+a).
Bins of ξ-width Δ0≈1/(Q M) become t intervals of length ≍1/M. A permissible smooth local model for the h integer count is
    Σ_{h∈Z} ψ((h−H_{a,k}(t))/ε_{a,k}(t)),
    ε_{a,k}(t)=constant·(1+a² k)/(M(t+a)²)≈A/Q,
with ψ real, even, smooth, nonnegative, compactly supported and with positive integral. Smooth cutoffs in a,k,t and in m_{a,k}(t)/M may be multiplied into this expression, equal to one on the interior ranges used below. In that interior, an h in the support of ψ has m=a k−h in the original [M,2M] interval, since |h−H_{a,k}(t)|=O(A/Q)=o(1). Poisson in h has the actual phases and weights
    F_{a,k,ℓ}(t)=ℓ(1+a² k)/(t+a)=(a² p+ℓ)/(t+a),   p=kℓ,
    w_{a,k,ℓ}(t)=ε_{a,k}(t)·hatψ(ℓ ε_{a,k}(t)) times the cutoffs.
This is a representative local smooth block, not a claim that every possible smoothing of the original count has identical weights. The obstruction already applies to this admissible smooth block. Normalize amplitudes by the common factor A/Q.

The center variance target in t-integral units is Lρ^(−1/3)/M≈Mρ^(2/3), where L=A M²/B≈M²ρ. The main frequency block has #modes of order A K(Q/A)=KQ≈M B/ρ. Thus a tempting sufficient uniform arbitrary-coefficient diagonal-frame inequality would be
    ∫_{t≈B}|Σ c_{a,k,ℓ} [w_{a,k,ℓ}(t)/(A/Q)] e(F_{a,k,ℓ}(t))|² dt
       ≪ε X^ε Bρ^(−1/3) Σ |c_{a,k,ℓ}|².              (1)
Indeed on the unfiltered main block with all original coefficients present, multiplication by (A/Q)² and by its O(KQ) mode count gives Mρ^(2/3). We will disprove (1) for arbitrary bounded complex coefficients in a sub-block, not the upper bound with the actual coefficients.

## 2. Sub-block with common interior support

Take t0=3B/4 (or any fixed interior value in the comparable inverted reciprocal-sum interval). Take a0=1.2 A and
    k0=(1.5 M(t0+a0)+1)/(a0 t0)=(1.25+o(1))K.
Because ρ→0, fixed sufficiently narrow positive-fraction intervals around a0 and k0 are contained in [A,2A] and [K,2K], respectively, and yield m_{a,k}(t0) strictly in e.g. [1.3M,1.7M]. They stay in the same interior for t in a small fixed subinterval of length ≍B around t0. In particular all selected modes have common support with h≈Mρ and positive m,k.

Choose ℓ integer in [c0 Q/A,2c0 Q/A], where c0>0 is a sufficiently small fixed constant. Since hatψ is real and continuous with hatψ(0)>0, the real Fourier weights are positive and ≍A/Q uniformly on that common interior support. The number of (k,ℓ) choices is ≍KQ/A and each p=kℓ has at most τ(p)≪X^ε choices. If desired, keep only one pair per distinct p for each a, so no duplicate product modes are needed. The resulting count N of distinct chosen mode labels is
    N≫ε KQ X^(−ε).
All labels have real nonzero ℓ>0 in the natural main bandwidth, with p≈P=QM/A²=M/ρ². No fictitious ℓ=0 or products lacking a factorization are introduced.

On the common support,
    |F'_{a,k,ℓ}(t)|=ℓ(1+a² k)/(t+a)²≪M
uniformly. Set the allowed arbitrary complex coefficient for each selected mode to
    c_{a,k,ℓ}=e(−F_{a,k,ℓ}(t0)),
and all other coefficients to zero. On |t−t0|≤c1/M for a sufficiently small constant c1>0, each normalized weighted phase c·[w/(A/Q)] e(F(t)) has positive real part bounded below by an absolute constant. Thus the normalized sum has absolute value ≫N throughout this interval, implying
    ∫ |Σ c [w/(A/Q)] e(F(t))|² dt ≫ N²/M,
while Σ|c|²=N. The ratio of these two quantities is at least
    ≫ε N/M ≫ε (Q/A) X^(−ε)≈ Bρ^(−1) X^(−ε).
Since at every fixed δ>0, ρ^(−2/3)=T^(2δ/3) grows by a power of X, this contradicts (1) with the usual arbitrary-small-epsilon convention. At balance ρ=1 it only saturates the diagonal scale and does not contradict that scale.

## 3. Scope

The obstruction is compatible with all existing center reductions: the actual Poisson coefficients in this chosen interior block are the positive structured weights w, not the alignment phases c just constructed. This does not supply a lower bound for their centered variance and does not prove that a better estimate for those particular weights is impossible. It does show that a proof using a uniform frame bound over freely assigned bounded complex coefficients at the desired adjacent endpoint scale cannot work, even on genuine factorable p-modes with common support. Signed arithmetic cancellation or more specific coefficient structure is necessary.

Independent review PASS (review15 and coordinator): allowed factorable modes, common amplitude support, derivative, normalization and power gap. No external novelty or formal proof-verification claim.

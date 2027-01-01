# C3-320: Small primitive homogeneous denominators in the direct carrier chart

January 1, 2027. A primary-domain absolute sector for the direct r-Poisson representation, designed to complement the signed primitive-multiplier cancellation C3-318. No Poisson-reversed denominator masks are mixed into this argument.

## 1. Setup and exact primitive denominator

Use the adjacent boxes
    A=T^(3−δ), B=T³, K=T^(1+4δ/3), ρ=A/B,
    M=AK, H=BKρ², L=Bρ^(−1/3), 0≤δ≤.1,
    B≲R≲L, C₀=R/B, U=B²/R=B/C₀.
The smooth direct r-Poisson carrier for actual positive a≈A, b,c≈B, k≈K has terms indexed by integer h, with
    s=b+c, E=bc+as, D=1+a²k,
    t=hE−Ds.
Its magnitude is O_J((R/L)(1+|t-a|/U)^(-J)), from the uniformly smooth r integral in C3-318, with E≈B². Fixed smooth weights in a,b,c,k are bounded and may be retained. The target aggregate is X^ε AK B²/L=X^ε MBρ^(1/3).

We restrict the near carrier terms satisfying
    d=gcd(h,k)≤C_* C₀,
where C_* is any fixed positive constant. Write h=d h₀,k=d k₀ with positive primitive h₀,k₀, gcd(h₀,k₀)=1. For every near term with polynomially truncated |t-a|, h≈H>0, as shown below.

Let
    ℓ=h₀ E−a² s k₀=(s+t)/d,
    g₀=gcd(h₀,a²), q₀=h₀/g₀,
    p₀=(a²/g₀)k₀−a q₀, z₀=ℓ/g₀.
These are integers; z₀ may be zero or negative in wider windows. Because (h₀,k₀)=1 and g₀ extracts the entire gcd(h₀,a²), p₀/q₀ is reduced. It is the primitive homogeneous slope a²k₀/h₀−a, distinct from the rational carrier (1+a²k)/h−a after reversing Poisson in other charts. The additional mask here is q₀≤Q.

The exact identity is
    q₀ bc−p₀(b+c)=z₀,
    (q₀b−p₀)(q₀c−p₀)=p₀²+q₀ z₀.                 (1)

## 2. Dyadic near-window count

Fix a sufficiently small positive constant ζ independent of X. For a dyadic factor V=2^j between 1 and X^ζ, let U₀=VU and restrict |t-a|≤U₀. All near terms satisfy h≈H and are positive: Ds≈a² K B≈H B² while |t|≤a+U₀≲X^ζ B=o(H B²), so h=(Ds+t)/E≈H.

Moreover
    p₀/q₀ = a² k/h−a = bc/s−(s+t)/(h s).
The correction (s+t)/(h s)≪X^ζ/H=o(B), while b−bc/s=b²/s≈B and c−bc/s≈B. Hence the factors in (1) are both positive and comparable to q₀B, even if z₀ is zero or negative. The product is nonzero and has polynomial height. Consequently for fixed a,k₀,q₀,g₀,z₀ there are only divisor-many ordered pairs b,c. No coprimality of a,b,c is used.

There are O(K) possible k₀, O(Q) positive q₀, and divisor-many g₀ for each a because g₀|a². Since h=d q₀g₀≈H,
    |z₀|=|s+t|/(d g₀) ≲ (B+U₀)q₀/H ≲ V B q₀/H.
Thus for given a,k₀,q₀,g₀ there are
    O(1+V B q₀/H)
possible integer z₀, including the zero value.

After completing b,c, all these parameters fix h₀ and ℓ=g₀ z₀. We count admissible multipliers d obeying d≤C_*C₀, k=d k₀≈K, h=d h₀≈H, and
    |dℓ−(s+a)|≤U₀.                               (2)
Two cases suffice.

* If U₀<cB for a suitably small fixed c, positivity of s+a implies dℓ≈B>0. Hence ℓ≈B/d and ℓ≥c'B/(C_*C₀). The integer interval in (2) has length O(U₀/ℓ)≪V. There are at most O(1+V) possible d.
* If U₀≥cB, then V≥c'C₀. The total number of positive d≤C_*C₀ is O(V), which also covers ℓ=0 or ℓ<0 and any cancellation in (2).

In all cases at most O(V) integers d occur. Summing over a≈A and the above parameters, and using the divisor completion (1), the number of selected near carrier terms is
    ≪_ε X^ε A K V Σ_{q₀≤Q}(1+V B q₀/H)
    ≪_ε X^ε A K V² (Q+B Q²/H).                   (3)
This bounds actual integer a,b,c,h,k in the original direct carrier chart. No uniqueness of primitive near rays across k is needed to prove (3); in the power-high R/B regime the signed large-ray cancellation in C3-318 gives an additional reason to study exactly the small-multiplier complement used here.

## 3. Tail and endpoint

Weight (3) by O_J((R/L)V^(-J)) on dyadic shells, taking J>3. The absolute total near contribution is
    ≪_ε X^ε (R/L) A K (Q+B Q²/H).
For the remaining |t-a|>X^ζ U, fix a,b,c,k. The normalized Fourier arguments as h varies are a translated lattice progression of gap ≍R, so there are O(1) per unit interval. Their rapidly decreasing weights sum to O_J((R/L)X^(ζ(1-J))). Sum O(AKB²) cells and choose a sufficiently large fixed J; the tail is negligible, including every subfamily of the discarded terms. This also avoids any assumption on h sign or support in the far tail.

Comparison with the target X^ε AK B²/L gives the exact sufficient condition
    Q + B Q²/H ≲ B²/R=B/C₀.
In particular
    Q ≲ min(B/C₀, √(H/C₀))
suffices on a dyad. A uniform high-dyad cutoff is Q≲√H ρ^(1/6), since C₀≲ρ^(-1/3) and H≪B²; the first constraint is weaker on these scales. This cutoff is T^(2−δ/2) for the named H. At balance Q≈T².

For orientation only, the exact reduced denominator of the rational carrier (1+a²k)/h−a is q=h/gcd(h,D). Since d|k, gcd(d,D)=1, so q=d h₀/g₁ where g₁=gcd(h₀,D). The integer g₀ divides a² and g₁ divides D=1+a²k, hence (g₀,g₁)=1 and g₀g₁|h₀. Thus q q₀ = d h₀²/(g₀g₁)≥h. Small primitive homogeneous q₀ may therefore coexist with large exact reduced q. This algebraic comparison does not identify the masks after a Poisson transformation; all estimates above remain solely in the original direct carrier chart.

For actual exact solutions t=a, the same factorization and dℓ=s+a recover d uniquely whenever ℓ>0; hence the near-window proof also includes that special subset. It is not a theorem about the whole generic sector with large q₀ or about arbitrary discontinuous transformed masks. No global C3 exponent change is claimed.

Independent mathematical cross-check: separate inspiration and coordinating review verified the factorization, sign cases, multiplier count, tail, and endpoint normalization. The theorem concerns the primary carrier mask only.
# Thin-modulus square-sieve: exact local trace and reciprocity mean stage

Independently AI-cross-audited mathematical note, 31 December 2026. The complete finite-field estimate below has been independently cross-audited. The reciprocity mean stage is a partial estimate with prime h scope, not a new global Carmichael exponent.

## 1. Normalization and desired average

Write t=1+a²k, h=ak−m, Q=(a+b)c+ab and s=b+c. The complete equation is hQ=ts+a. Thus hQ≡a mod t and gcd(a,t)=gcd(h,t)=1. The square condition for b,c is

    D'(h,Q)=(hQ−a)²+4at(hQ−a)−4t²Q=t²(c−b)².

Conversely, the indicated congruence and a nonnegative square D' give the roots b,c when parity, positivity and box constraints hold.

In the adjacent endpoint box X=T^21, with a scale T^(3−δ), b,c scale T³, m scale T^(4+δ/3), write A,K,H,J,U for the lengths of a,k,h,Q,s. Then

    A=T^(3−δ), K=T^(1+4δ/3), H=T^(4−2δ/3),
    J=T^6, U=T³, t~T^(7−2δ/3), HJ/t~U.

For each fixed a,k the relaxed h,Q congruence with these boxes has O(U X^ε) points by fixing s and counting divisors of ts+a. Thus a square sieve with odd primes p~P, omitting primes dividing at at each tuple, has diagonal bound O(A K U X^ε/P). One needs the off-diagonal signed character mean, uniformly or on average over p≠p', to save at least T^(δ/3) from A K U=T^(7+δ/3).

## 2. Complete local trace sum

Let p be odd, p∤at, χ the quadratic character (zero at zero), e_p(v)=exp(2πiv/p), and put

    B_p(r,s)=Σ_{h,Q∈F_p} χ(D'(h,Q)) e_p(rh+sQ).

Then uniformly in all parameters r,s,

    |B_p(r,s)| ≪ p.

The axes are elementary. For Q≠0, substitute u=(hQ−a)/t. Then χ(D')=χ(u²+4au−4Q) and summing over h gives −1+p 1_{Q=−a²}. For Q=0 the character is χ(1−4t). Consequently

    B_p(0,0)=1+pχ(1−4t),
    B_p(0,s)=1+p e_p(−sa²)+pχ(1−4t)  (s≠0).

For s=0,r≠0, fix h. At h=0 the Q-polynomial is nonconstant linear, whose character sum is zero. At h≠0 its leading coefficient is h² and its discriminant is

    16t² [a²h²−ah(2t−1)+t²].

Thus

    B_p(r,0)=1+p Σ_{h≠0 : a²h²−ah(2t−1)+t²=0} e_p(rh),

again O(p).

For r,s both nonzero, χ(D')+1 counts z²=D'. Set

    x=(hQ+a(2t−1)+z)/(2t),
    y=(hQ+a(2t−1)−z)/(2t).

Then xy=Q+a² and x+y=hQ/t+a(2t−1)/t. The +1 term has total additive sum zero. The Q=0 terms cancel on summing h, and for Q≠0 the map between (h,Q,z) and (x,y) is bijective. The x=0 terms likewise cancel on summing y, since then Q=−a²≠0 and h is a nonconstant affine function of y. For x≠0 write v=Q≠0 and y=(v+a²)/x. Then

    h= t x/v + t(v+a²)/(v x) + a(1−2t)/v.

Hence the exact reduction is

    B_p(r,s)=Σ_{v≠0} e_p(sv+ra(1−2t)/v)
                    K_p(rt/v,rt(v+a²)/v),

where K_p(A,B)=Σ_{x≠0}e_p(Ax+B/x). The first parameter is a unit. In normalized form the trace function is Kl₂((rt)²(v+a²)/v²;p), multiplied by the indicated additive phase. The rational pullback of the rank-two Kloosterman sheaf is tame at v=∞ because its argument has a simple zero there. The additive Artin–Schreier phase has a simple pole at infinity since s is nonzero. Their tensor has no trivial geometric quotient. Its conductor is bounded uniformly: the map degree is two, its zero/poles are among a bounded number of points, and the standard rank-two Kloosterman sheaf is tame at zero and totally wild at infinity with Swan conductor one. The trace formula and [Deligne's Riemann Hypothesis for varieties over finite fields, Weil II](https://www.numdam.org/item/PMIHES_1980__52__137_0/) give O(√p) for the normalized sum, hence O(p) above. The omitted point v=−a², where the Kloosterman argument is zero, contributes only O(1).

Primary references for the Kloosterman sheaf properties are Fu–Wan, https://www.math.uci.edu/~dwan/robba.pdf and https://www.math.uci.edu/~dwan/kloosterman.pdf (Deligne's rank, tame zero, Swan-one infinity properties). This proves a genuinely complete local bound, not global averaging.

For squarefree ℓ=pp' with p,p'∤2at, CRT gives B_ℓ≪ℓ, with the corresponding scaled frequency parameters. In double Poisson completion modulo tℓ the complete factor is a classical Kloosterman sum modulo t times B_ℓ. Its generic Weil error per a,k is ≍√t ℓ, whereas the desired main size is U~T³; √t~T^(3.5−δ/3). The complete zero mode has size O(U/ℓ); single zero frequencies modulo t also have harmless Ramanujan bounds. The generic frequencies are unresolved by this completion.

## 3. Reciprocity and a rigorously reduced mean stage (prime h)

Take smooth nonnegative interval weights in a,k,h,Q, with the lengths specified above. Assume h is prime in its dyadic range, ℓ=pp' squarefree with smaller odd primes, ℓ≪A and gcd(h,ℓ)=1. Exclude p|at or p'|at for the square-sieve characters. The finite complete character in Q is

    C_{ℓ,h}(j)=Σ_{Q mod ℓ} χ_ℓ(D'(h,Q)) e_ℓ(jQ).

For fixed a,k,h, Poisson summation on Q≡a h^{-1} mod t gives the exact expression (up to a harmless sign convention in Fourier transform)

    J/(tℓ) Σ_{n∈Z} Ŵ(nJ/(tℓ))
              e_t(n a overline{ℓh}) C_{ℓ,h}(n overline t).

Here W is the fixed smooth Q-weight. Reciprocity gives

    e_t(n a overline{ℓh})
       = e_{ℓh}(−n a overline t) e(n a/(tℓh)).

Split the former phase by CRT at ℓ and h. All ℓ-periodic dependence on a, including masks and the first phase, forms a function F_ℓ(a). The remaining phase is

    e_h(−n overline ℓ · a/(1+k a²)),

where zero denominators are excluded. For n nonzero and |n|≪tℓ/J times a subpower factor, n<h in this endpoint regime, and k<h as well. The rational function in a has simple poles over the algebraic closure (h odd, k,n units); adding any linear phase does not cancel them. Complete Weil bounds are O(√h). Ordinary interval completion, including a further real linear phase, bounds the incomplete a-sum by O(√h log h).

For a prime p|ℓ, p∤ath, the Q-polynomial in D' is quadratic with leading coefficient h². If p∤n, the twisted quadratic-character sum C_p is O(√p) by the ordinary Weil bound (in the square-polynomial exceptional case it is O(1)). If p|n, its absolute value is at most p. Hence

    |F_ℓ(a)| ≪ √ℓ ∏_{p|(n,ℓ)} √p.

Expand the ℓ-periodic function F_ℓ in normalized discrete Fourier coefficients. Plancherel and Cauchy–Schwarz give Fourier L¹ norm at most O(ℓ∏_{p|(n,ℓ)}√p), avoiding the extra √ℓ loss incurred by splitting into ℓ residue classes and bounding each separately. Each Fourier frequency is merely an additional real linear phase in the rational h-sum. The coefficient J/(tℓ) Ŵ(nJ/(tℓ)) and the tiny reciprocity phase vary smoothly with a and can be removed by partial summation; the usual Schwartz tail truncation is harmless. Summing over n with N~tℓ/J gives

    Σ_{0<|n|≪N} ∏_{p|(n,ℓ)}√p ≪ N ℓ^ε,

since each p|n has density O(1/p) and N≫ℓ. Thus the nonzero mean over a,k,h is

    ≪ X^ε K H^(3/2) ℓ.

The n=0 term has C_p(0)=−1+p·1_{a²h²−ah(2t−1)+t²=0}. For fixed h,k, after t=1+a²k this is a polynomial in a of degree at most four and constant coefficient one, hence at most four exceptional classes modulo p. Its absolute average over a full residue system is O(1); because A≫ℓ, CRT gives the same bound over the interval up to constants. The n=0 contribution is O(X^ε A K H J/(tℓ)).

Therefore in the prime-h sector the off-diagonal bound is

    S_ℓ ≪ X^ε (A K U/ℓ + K H^(3/2) ℓ).

With ℓ=pp'~P² and a square sieve this gives the familiar scale

    N_square ≪ X^ε (A K U/P + K H^(3/2) P²),

not a new power saving. At the adjacent endpoint K H^(3/2)=T^(7+δ/3), precisely the old E exponent. Composite h requires extra gcd and local-prime-power bookkeeping; it is not included in this partial estimate.

## 4. Exact remaining averaged family

After completing a, the relevant normalized complete rational trace sums for prime h are

    C_h(n,j;k)=h^(−1/2) Σ_{a mod h, 1+k a²≠0}
                     e_h(ja−n a/(1+k a²)).

The three small frequency/parameter ranges are k~K, n≪tℓ/J, j≪h/A, all near h^(1/4) at the balanced endpoint (up to the small sieve modulus and imbalance factors). A signed gain in this triple family, or a mean over h that beats the separate Weil estimate, would improve the square-sieve cost. The need is a gain at least T^(δ/3) beyond E, plus the chosen sieve loss. Fixed-t bilinear Kloosterman results do not directly apply: the original dual lengths have product only t^(4/7+o(1)), below the standard KMS t^(3/4) regime. No such signed mean gain is established in this note.

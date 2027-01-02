# Direct light-fiber pair target: universal gcd clip, BOTH local excess labels, and exact anchor lifted trace

January 2, 2027. Independently internally cross-audited working result. The direct light-fiber Cauchy transfer C3-448 has independently passed: now S2,low≪X^ε X^(2/3)/Q suffices, rather than the stronger older K-lift target. We re-cut the exact joint qL anchor under this improved sufficient target. The key consequence is that BOTH pair labels necessarily retain genuine excess local prime powers after one universal frequency gcd clip. On the coprime-s branch the anchor itself has a new exact lifted inverse trace as well as the already-reviewed non-anchor trace. This is a reduction and local transform, NOT the missing coupled signed bound.

## 1. Universal frequency projection dominating all divisor-based conductor cutoffs

Set Sdir=X^(2/3)/Q, D₀=T(A²+Q)≈A² M, Fdir=X^(2/3)/D₀, using Q≥A² and T≈A²M/Q. For a fixed exact pair gcd r=gcd(a1,a2)<G, the reviewed joint pair necessary difference estimate is D_pair(r)≪X^ε D₀/r³ and Σ_diff 1/(qL)≪X^ε D₀/(Q A²). The smooth joint qL window has coefficient mass M/(qL)·w_hat(nM/(qL)).

For ANY auxiliary positive integer v of polynomial X-height, even one varying exactly with the difference tuple and not dividing qL, select raw e_v=v/gcd(n,v)≤F(v,r), where
    F(v,r)=c Fdir v r²/Q
for a fixed positive constant c. Lattice sampling in the smooth Fourier coefficient vector gives low absolute mass ≪X^ε(M/(qL)+F(v,r)/v). This is independent of all phase oscillation and does not require an actual unit numerator. Summing over exact r gives cost
    ≪X^ε [M D₀/(Q A²) + (Fdir D₀/Q) Σ_{r<G}1/r]
       ≪X^ε Sdir.                                    (1)
The first term is admissible because D₀≈A²M, M²≤X^(2/3), and the second because Fdir D₀=X^(2/3). If F(v,r) is below 1, the nonzero conductor set to project may be empty; the convenient bound remains valid including n=0 if desired.

Choose ONE auxiliary modulus
    V=q L lcm(L,s),     L=lcm(a1,a2), s=b+c.
This contains all of q, L, a1², a2², s, a_j L and sL as divisors, regardless of overlaps. Since (q,Ls)=1, the q part is coprime to all local/shared parts. On gcd(s,L)=1, V=q L² s. Now the residual after low-conductor pruning is equivalently
    gcd(n,V) < Q/(c Fdir r²).                         (2)
This single condition implies for every divisor v of V, e_v>c Fdir v r²/Q. Thus all the separately proposed low raw conductor projections on q, L, qs, a_i², a_i²s, qLs (when those products are actually divisors) are simultaneously enforced by (2); no union of phase cancellation assertions is involved. If a product is not a divisor, only the corresponding lcm or another actual divisor is covered. In particular one must NOT write e_{a_i² s}= e_{a_i²}e_s when gcd(s,a_i)>1.

At the maximal-G vertex X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,Q=Z^32, we have Fdir≈Z^22 and Q/Fdir≈Z^10. For coprime generic labels L≈A² and s≈C, V has exponent 101 and the raw total cutoff has exponent 91. Thus the total gcd of n with ALL the actual modular denominators is below scale Z^10/r². For example if the a_i and b,c (or s) are primes of their full respective scales, n must be a unit at every such prime. In general only primes larger than this common-gcd ceiling are automatically avoided; no assertion that n is a unit at every prime factor of arbitrary composite labels is made.

The requested explicit auxiliary modulus a_i² s on the coprime-s branch has threshold ≈Fdir A² C r²/Q, of exponent 33 at the cap when r≈1. The old target gave exponent 29. Its raw product e_{a_i²} e_s is exact only on gcd(s,a_i)=1. The universal (2) implies this combined high product and much more.

## 2. BOTH local labels have nontrivial excess even with mutual overlap

Uniformly on surviving nonempty boxes Q/Fdir≈A² M Q/X^(2/3). Since A Q M³≤X, this is ≲A X^(1/3)/M². Also M≥X^(1/6) from B₂=x−y+2w≥1/3 and x≤y. Therefore
    Q/Fdir ≲ A.
Choose the fixed cutoff constant c large enough that (2) implies gcd(n,V)<A/(4 r²), with constants absorbing any dyadic comparisons. This costs only an additional fixed factor in (1), harmless for the sufficiency bound.

Define e_i=a_i/gcd(n,a_i), and P_i=e_i/gcd(e_i,r) for i=1,2. Because a_i≥A and gcd(n,a_i)≤gcd(n,V), the residual satisfies
    e_i>4 r²,    P_i>4 r,     for BOTH i.             (3)
Also gcd(n,a_i²)≤gcd(n,V), so e_{a_i²}=a_i²/gcd(n,a_i²)>4A r². This matches the recut standalone squared-modulus threshold ≈Fdir A² r²/Q. Each P_i is thus nontrivial; its primes can occur only in the uniquely larger p-primary label, and P1,P2 are coprime. At every p contributing to P_i with α=v_p(a_i), γ=v_p(other a), ν=v_p(n), we have α>γ and ν<α−γ. We can pick either anchor now, rather than being forced to choose the label without excess. No unit property of a varying phase numerator follows solely from (3).

## 3. Actual anchor p^2 lift on the coprime-s branch

Use the exact reciprocal joint phase from the reviewed anchor note:
    r/(qL) ≡ qbar_(a_j L)/(a_j L) + qbar_(s L)/(s L)
             −s qbar_L²/L − δ_j qbar_L/L
             −1/(a_j L q) −1/(s L q) mod 1.            (4)
Here j is any chosen anchor, and reanchoring uses the previously proved smooth real shift e(−n d_1j/(qL)). Retain the exact real correction factors in (4) (normalized derivatives are small at |n|≲X^ε qL/M). Restrict now to the actual coprime-s branch gcd(s,L)=1. This ensures the s phase is an independent unit-numerator inverse-square shared factor modulo s; it also means all primes in L are odd, since b,c units at p=2 would force s even.

Take p contributing to excess P_j of the ANCHOR label a_j. Put α=v_p(a_j)>γ=v_p(other a), ν=v_p(n)<α−γ. All local q t congruences give on a nonempty label set exactly
    q≡q₀ mod d₀,    d₀=p^(α+γ),   q₀ a p-unit.
This follows by dividing the necessary pair t congruence by the smaller p exponent γ (as in the reviewed R7 trace). Define
    E=p^(α−γ−ν)>1,    D=d₀ E=p^(2α−ν),
    A'=(n/p^ν) overline((a_j L)/p^(2α)) mod D,
which is a unit. The first rational term of (4) has exactly the unique highest p-primary denominator p^(2α); its local numerator is a unit. All other MODULAR terms in (4) have p-primary denominator at most p^α, since p∤s, and δ_j≡0 mod a_j. After multiplication by n they depend only on b,c modulo p^(α−ν), and include the actual p∤s mask. Thus the true local factor on this p branch has the exact form
    F(b,c)=1_{bc≡q₀ mod d₀} e_D(A' overline(bc)_D) B(b,c), (5)
where B is periodic in both variables mod p^(α−ν), and |B|=1 on its allowed base masks, 0 elsewhere. Here the p∤s mask can be incorporated into B; it is a function of b,c mod p. No arbitrary bounded external factors are admitted into this base term.

Represent q=q₀+d₀ z mod D, c=(q₀+d₀ z) bbar_D, b a unit. The inverse expands exactly as qbar≡q₀bar−d₀ z q₀bar² mod D, since d₀² divisible by D. This is a nonzero linear lift phase e_E(−A' q₀bar² z); B becomes B(b,q₀ bbar), independent of z. The normalized two-variable transform is therefore
    Fhat(k,l)= (E/D²) e_D(A' q₀bar)
       Σ_{b mod D unit, l bbar≡−A' q₀bar² mod E}
                 B(b,q₀ bbar) e_D(−k b−l q₀ bbar).   (6)
As before, nonzero support requires l unit. The imposed class of b modulo E is b_*≡−l q₀²/A'. The stationary equation k b²≡l q₀ mod p^h, h=floor(log_p D/2), implies k unit and
    k l≡ A'^2 q₀^(−3) mod E.                         (7)
One has E≤p^h and p^(α−ν)≤p^h. Consequently B is constant on each stationary lift class b mod p^h. The restricted inverse sum in (6) is precisely the earlier elementary stationary calculation: even exponent log_p D=2h gives a linear lift (one unit root in the required mod-E class); odd exponent first enforces that root then gives a unit quadratic Gauss sum. Since p is odd, on each support pair (7) there is exactly one root of k b²=l q₀ reducing to b_*, by Hensel. If that root obeys the s-unit/base mask, the normalized Fourier magnitude is EXACTLY E/D^(3/2). If the base mask fails it is zero. Outside (7) it is zero. Thus the anchor's actual leading square-local reciprocal factor gives the same sharp flat hyperbola trace profile as the non-anchor label, but with constant A'^2 q₀^(−3), not the non-anchor constant from the difference carry.

For odd p the s-unit mask excludes at most two choices of b_* mod p (solutions b²=−q₀). This may annihilate all support at p=3 in a special residue case, consistent with there being no actual s-unit tuple then. No lower L¹ assertion in such an empty or degenerate mask case is made. The upper normalized coefficient bound and support law are unconditional on this coprime-s branch; on a nonempty regular base the exact flatness holds as indicated.

The fixed-s restriction c=s−b gives the corresponding sparse one-dimensional harmonic support by b=b₀+d₀ x:
    k ≡ −A' q₀bar² (s−2b₀) mod E,
    k² ≡ A'^2 q₀^(−4) (s²−4q₀) mod E.
On regular roots p∤(s−2b₀), the two base roots have disjoint support classes, coefficient magnitude 1/d₀ per base root and L¹≤2. This is the actual anchor counterpart of the prior non-anchor fixed-s conic; fixed-s isolated norm is not a signed bound across different labels.

## 4. Scope of the stronger direct pair residual

The improved sufficient pair target leaves the universal gcd clip (2), TWO distinct local excess labels (3), and on the genuine coprime-s branch TWO actual lifted prime-power trace families: the non-anchor difference-quotient trace already reviewed, and the anchor leading-square reciprocal trace (5)–(7). In this branch the actual shared inverse-square modulus s also has jointly large conductor by (2), with a unit numerator. Meanwhile the original exact q-side factors with variable b,c remain part of (4); high RAW e_q does not imply unit q-phase numerators, and no such claim is made.

With gcd(s,L)>1 only the universal coefficient clipping and two-excess argument of §§1–2 are asserted here; the anchor square may share its highest pole with sL and (5) need not hold. Other noncoprime-s branches require their own phase treatment. In the coprime branch, multiplying isolated complete or incomplete norm gains across these coupled trace factors is not justified. The outstanding signed joint mean over the same true difference data and n remains open.


**Independent Arithmetic FULL PASS §§1–4.** Clarification of §4 wording: the original q-primary factors and L-primary phase in the joint anchor are transformed into (4) via exact reciprocity; they are NOT additional multiplicative periodic factors to insert into (4). The actual q-phase numerator may fail to be a unit in the original representation, and high RAW e_q alone does not exclude this. In the reciprocated representation, both genuine local factors and the shared-s factor (plus real corrections) already comprise the entire original joint anchor phase.


Independent internal mathematical examination completed, stated restricted scope FULL PASS. No coupled high signed estimate or full endpoint proof; external human review pending.

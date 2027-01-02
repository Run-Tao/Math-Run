# Exact rational lift equivalence for the joint short-k-gap anchor, and selected full m-carrier Fourier involution

January 2, 2027. Independently internally audited. Builds on the all-gcd joint gap lemma [C3-472](C3-472-joint-short-k-all-gcd-phase-cancellation.md), §§1–7. The first result below is ALL-r, including q/d overlap, and purely integer arithmetic: the positively enlarged short-gap anchor is exactly a rationalized full pair with common fractional denominator dividing g0. In particular g0=1 entails BOTH integer m congruences, not merely a necessary k condition. The second result is a separate exact Fourier proof on r=1 and coprime q,D',s,L, with explicit carrier maps, real terms, determinant and lattice index. These are rigorous coordinate equivalences, not a new signed estimate. Bounds positivity/size on the original actual m,k windows must still be imposed separately.

Notation as in Geometry: a1,a2 positive comparable distinct; L=a1 a2 is their PRODUCT here, r=gcd(a1,a2), d=a1−a2=rD0 signed, q=bc,s=b+c, q unit at a_i and s; D_i=q+a_i s; c0=gcd(D1,D2)=gcd(D1,|d|), coprime q,s,a_i,r; g0=gcd(c0,|D0|/c0), D'=|D0|/g0. Thus c0|D0, g0|c0 and g0|D0/c0.

## 1. All-r arithmetic equivalence and exact fractional lift family

Keep an oriented integer t with q t≡d mod Lr, t≠0, and define the integer difference d_m=(q t−d)/L, divisible by r. The reviewed joint-gap lemma yields a SINGLE residue r_* mod q D' for integer Δk=k2−k1, equivalent to both
    a2 D1 Δk≡C_* mod q |d|,     c0|Δk,
where C_*=(t D1 D2−d[q+(a1+a2)s+L])/L. The first congruence is precisely integer existence of k1 in
    −q L d k1=t D1 D2−L a2 D1 Δk−d[q+(a1+a2)s+L].
For every compatible integer gap lift, this fixes integer k1 and k2=k1+Δk, with no sign/size assertion.

Define rational m_i from the two exact full row equations
    m_i=(k_i a_i q−a_i−s)/D_i.                         (A)
All denominators are positive. The t identity used to derive the gap congruence is algebraic in these row equations and holds on rational m_i as well; thus the chosen k_i satisfy
    L(m2−m1)+d=q t,
so m2−m1=d_m ∈Z. One can verify by substituting (A), clearing D1 D2, and obtaining precisely the displayed equation for k1. Therefore the denominator of m1=m2−d_m divides gcd(D1,D2)=c0.

The exact gap identity from the same two rows, valid over the rationals, is
    L Δk=a1 d_m+d m1+s t.                             (B)
Indeed k_i=m_i/a_i+s m_i/q+1/q+s/(a_i q); subtract and use L d_m+d=q t. Reducing (B) modulo integer c0 on its right after isolating d m1, use c0|Δk,d and q≡−a1 s mod c0 with a1≡a2 units. The exact d_m relation gives d_m≡−s t a2bar mod c0, so −a1 d_m−s t≡0 mod c0. Hence (d/c0)m1 is integral. Its rational denominator divides BOTH c0 and d/c0; as r is a c0-unit, their gcd is exactly g0. This proves
    g0 m1,g0 m2∈Z.                                    (1)
In particular g0=1 forces both full m_i integers, without assuming their positive size.

More precisely let m_i^0 be any representative of the unique genuine full first/second m residue modulo a_i q (these exist by the two ordinary CRT congruences), and k_i^0 the corresponding integer k_i. Multiply (A) by g0. The unit coefficient D_i mod a_i q shows g0 m_i≡g0 m_i^0 mod a_i q. Thus every resulting rational pair has the form
    m_i=m_i^0 + a_i q z_i/g0,       z_i∈Z,
    z_1≡z_2 mod g0.                                  (2)
The last condition follows because the difference is integral, q and a_i are units mod g0, and a1≡a2 mod g0. Conversely EVERY pair in (2) arises from the exact gap residue with its own t, as follows.

Write z_i=g0 l_i+λ, common λ mod g0. Since g0|D_i, the induced
    k_i=k_i^0+D_i z_i/g0
are integers. Their difference is divisible by c0: k2^0−k1^0≡0 mod c0 by reducing the full integer row at c0 (coefficient a_i q unit and a1≡a2); the integer-lift shifts D_i l_i are divisible c0; the common fractional shift is (D2−D1)λ/g0=−d s λ/g0, divisible c0 because g0|D0/c0.

The m difference is integral by (2), and differs from m2^0−m1^0 by a multiple of q. Hence t=(L(m2−m1)+d)/q is integral by the q-only first congruences of m_i^0. It also has m2−m1 divisible by r: the integer original difference has that divisibility by the full mod-a_i congruences; the fractional-lift difference is q(a2 z2−a1 z1)/g0, with numerator divisible r and gcd(r,g0)=1. Therefore q t≡d mod Lr. The exact row identity for these rational m,k now enforces the joint gap congruence, and the c0 divisibility above enforces its second residue condition. The map from a compatible (t,Δk) to (m1,m2) is injective (t fixes their difference, equation (B) fixes m1 since d≠0). This proves the bijection (2).

Thus for every fixed actual physical b,c,a_i, and every scalar nonnegative compact smooth gap weight w(Δk/K) and difference weight ψ(t/T), the positively enlarged sum over the joint gap residue and necessary t is EXACTLY the sum over the rational common-fractional lift family (2) with those same weights. This statement is for all actual masks independent of t and Δk; any extra gap/t-dependent restriction can also be retained under the explicit map, rather than removed after signing. The forbidden Δk=0 or original positive/size conditions may be imposed on either side equivalently, but are not automatic.

On the indicated bounded gap and t windows,
    |m2−m1|≪M,     |d m_i|≪A M
by (B), using sT≪A M and L K≪A M. Hence when |d|≈A all these rational lifts have |m_i|≪M; for much smaller d the weight permits broader lifts. Their signs need not be positive. At fixed a_i,b,c the spacing of fractional lifts of either m_i is a_i q/g0, while the permitted interval has length O(A M/|d|); since g0≤|d| and M<Q, at most O(1) candidates occur uniformly. This is not a count over the labels q,d.

A genuinely nonintegral lift requires a denominator v>1 dividing g0, hence v²|D0 (since g0 divides both c0 and D0/c0). In particular squarefree primitive gap D0 forces g0=1 and both m integral. This necessary square divisor is a concrete new arithmetic restriction on any extra nonintegral sectors; no aggregate pruning of those sectors is asserted yet.

## 2. Selected reciprocal phase: all-n label separation without a fractional carry

Now use r=1, gcd(s,L)=1, gcd(q,D')=1, gcd(s,D')=1. Here D' divides d and is automatically coprime L; g0 need not be 1. Let σ=sign(d), d=σg0 D'. The reviewed all-r d-side cancellation, choosing U2≡0 mod L, gives the exact joint phase
    e(n r_*/(qD'))= e_{D'}(n t C0)
          e(n t s/(q D'L))
          e(n[Theta(a1)−Theta(a2)]),                  (3)
where C0≡overline(a1 a2²) mod D' is a fixed chosen integer lift (a1≡a2 mod D'), and define the single-label real lift of the phase
    Theta(a)=−overline(qD')_(a²)/a²
             −overline(qD')_(a s)/(a s)
             +s D'bar_a qbar_a²/a
             +(1/(qD'))(1/a²+1/(a s)).                (4)
All inverses in (4) are unit inverses in their own modulus. To verify (3): after d-side cancellation the variable phase is
    e_{L²}(σ n g0 (a1+a2) qbar) ·
    e_{Ls}(σ n g0 qbar) · e_L(−σ n g0 s qbar²)
times the exact real correction
    e(−σ n g0 [(a1+a2)/(q L²)+1/(q Ls)])
and the fixed t/d' and t-real factors above. The difference in (4) reproduces these modular terms by replacing the local inverse representatives with the corresponding common inverse modulo L², Ls, L; the coefficient differences are 1/a2²−1/a1²=d(a1+a2)/L², 1/(a2s)−1/(a1s)=d/(Ls), and 1/a1−1/a2=−d/L. Then d D'bar=σg0 at each of those unit moduli. The real difference in (4) gives precisely the real correction displayed. Thus the phase separation holds for ALL integers n, not only n divisible D', with no untracked fractional integer lift.

For comparison define the ordinary full m frequency
    theta(a)=−qbar_(a²)/a²−qbar_(a s)/(a s)+s qbar_a²/a
                 +(1/q)(1/a²+1/(a s))
             ≡−m_i^0/(a q) mod 1.
The latter exact full CRT identity is already reviewed. Direct multiplication gives D'Theta(a)≡theta(a) mod 1, but merely dividing this last congruence by D' would be invalid; (4) and the exact calculation above avoid that error.

## 3. Exact t Poisson and change to two full m carriers

Take smooth compact nonnegative even ψ(t/T), and short-gap w, which may also be chosen even. Remove any optional t-dependent masks only in the initial positive enlargement. All remaining a_i,q,s,D',c0,g0 and raw n projector conditions are independent of t (for this exact transform one may restore the admissible low projector at known additive error, or keep it as a weight; the exact positive inversion at the end is for the FULL Fourier sum). With
    ω(a)=qbar_a/a,
complete t along q t≡d mod L using the exact first two factors of (3). Put α=n C0/D'+n s/(qD'L). Ordinary progression Poisson gives
    Σ_t ψ(t/T) 1_{q t≡d (L)} e(α t)
      =(T/L) Σ_{κ∈Z} ψ_hat(T[κ/L+α])
                   e_L(−κ d qbar_L)
      =(T/L) Σ_κ ψ_hat(T[κ/L+α])
                   e(κ[ω(a1)−ω(a2)]).                (5)
Here even ψ permits the chosen minus sign in the dual index, and ω difference≡−d qbar_L/L. t=0 is automatically excluded by the exact nonzero difference congruence. The short-gap Poisson coefficient before this step is K/(qD')·w_hat(nK/(qD')).

Now define the exact integer shear
    ell=D' κ+L n C0,    j_i=(n−a_i ell)/D'.
Since L C0≡a1bar≡a2bar mod D', ell a_i≡n mod D', so both j_i integers. They satisfy
    j2−j1=σ g0 ell.                                  (6)
The map (n,κ)→(j1,j2) has determinant σ g0 (composition with ell has determinant D', then the second determinant is d/D'^2). Its image is exactly the lattice Γ={j2−j1≡0 mod g0}: given j1,j2 there, set ell=(j2−j1)/(σg0), n=a1 ell+D' j1, κ=(ell−L n C0)/D' integral. Thus bijective at g0=1 and index g0 otherwise.

The weight in (5) becomes exactly
    ψ_hat((T/(D'L))(ell+n s/q)),
with no modular center, and the phase n(Theta1−Theta2)+κ(ω1−ω2) separates into the label terms
    n Theta(a)+ell ω(a)/D'−n overline(a²)_(D') qbar_a/D'.
Indeed C0 L/a ≡ overline(a²) mod D' for either label (use that the other a equals a mod D'). For each a write n=a ell+D'j_a. The last two terms become, modulo1, ell overline(qD')_a/a: the integer j_a part vanishes and the identity (1/a−a·overline(a²)_(D'))/D'≡D'bar_a/a is ordinary Bézout reciprocity. This term cancels the a ell contribution from the leading inverse square in n Theta. The third term of a ell Theta is integral. The remaining a-dependent terms are exactly
    j_a theta(a) −ell overline(qD')_s/s
                    +ell/(qD') (1/a+1/s) mod1.
Subtracting the labels cancels the common shared s term and gives total phase
    j1 theta(a1)−j2 theta(a2)−σg0 ell/(q L)
     = j1[theta(a1)+1/(qL)]−j2[theta(a2)+1/(qL)].    (7)
This is an exact all-n two-full-m-carrier phase, not a heuristic parameter match. It explains why merely completing t and changing n residue cannot create an independent extra d oscillator.

## 4. Weights, dual lattice and explicit inverse Poisson

From (6) we have n/D'=(a1 j2−a2 j1)/d and ell/D'=(j2−j1)/d. Thus the two smooth Fourier arguments are precisely the linear forms
    X_j= K/(q d)·(a1 j2−a2 j1),
    Y_j= T/(L d)·[(1+a1 s/q)j2−(1+a2 s/q)j1].
Let Mcal be their 2x2 matrix on j=(j1,j2). Its determinant is K T/(q L d), signed. The exact prefactor from the two Poisson steps is
    K T/(q D' L)=g0 |det Mcal|.
The tails force both j_i≲X^ε q/K: X bounds n/D'≲q/K; Y then bounds ell/D'≲L/T+s/K≲Q/M since A≤B, and j_i=n/D'−a_i ell/D'. Small d can make weight narrower in some direction; we do not call it uniformly separate in normalized j_i on all gaps.

The dual of Γ is exactly
    Γ^*={ (l1−λ/g0,l2+λ/g0) : l_i∈Z, λ mod g0 }.
Use (7) and two-dimensional lattice Poisson with the Schwartz product w_hat(X_j)ψ_hat(Y_j). For the FULL n series, the lattice index g0 cancels the prefactor g0 |det Mcal|, leaving the NONNEGATIVE sum over Γ^* of w(x)ψ(y), where
    Mcal^T(x,y) =
       (theta(a1)+1/(qL), −theta(a2)−1/(qL)) + Γ^*.
Fourier convention may choose the opposite dual shift; Γ^* is symmetric and the weights can be chosen consistently. Using theta(a)≡−m_i^0/(a_i q), each point of the RHS is precisely
    (−m1/(a1 q)+1/(qL),  m2/(a2 q)−1/(qL))
with m_i as in the common fractional family (2). Indeed λ increments both rational m_i by a_i q λ/g0 after absorbing the signs of the independent integer lifts.

Solving the two linear equations gives EXACTLY
    x=Δk/K,    y=−t/T.
For example multiply the component equations by qLd, then by a1,a2 respectively and add. The x terms cancel; resulting y equation is −T q d y=d[L(m2−m1)+d]=d q t, giving y=−t/T. Substitution into the first component gives K a2 L x=q t−d+a2 d m1+a2 s t, which equals a2 L Δk by (B) or the explicit row k formula. Since ψ is even the physical weight is w(Δk/K) ψ(t/T). This exactly matches the all-r arithmetic equivalence of §1 on the selected reciprocal branch. Every sign, scalar determinant and g0>1 lattice index survives.

This explicit inverse Poisson is for the full smooth Fourier series. One cannot drop an arbitrary high projector in the SIGNED expression and still assert positive equality; restore the specifically bounded low modes as an additive error if needed. Nor does (7) make fixed d a positive square: the weights couple the carriers, the labels are distinct and shifted by d, and the necessary full endpoint remains their off-diagonal actual count.

## 5. Scope and consequence

On all-r physical joint gap data, the extra rational lift sectors have denominator dividing g0, and g0=1 already imposes full integer m. On the selected r=1/coprime reciprocal branch even the exact Fourier t-completed short-k phase reduces bijectively to the two original full m carriers, with proper g0 lattice and smooth weights. This is a concrete mechanism-level cycle: completing these two carriers inversely reproduces the positive fractional/integer pair window, not a new independent factorization. It does not rule out genuinely new signed cross-label/carrier means or arithmetic bounds for the g0>1 rational sectors. Neither actual positive m sizes nor the direct pair endpoint have been proved here.

An independent internal audit passed the all-r converse rational lift family, exact modular identity (3)–(4), sign of (5), bijection and determinant (6), residual real phase (7), and the physical inverse weights.


## 6. Exactly one integral class, improved broad-gap low cutoff, and physical affine interval identity (all r)

Fix the actual necessary difference t and its d_m. On the joint compatible gap progression of step P=q|D0|/g0, equation (B) shows that increasing Δk by P increases BOTH rational m_i by
    L P/d = σ q (L/r)/g0.
The integer q L/r is coprime to g0 (since g0|c0, which is coprime to q and both a_i). Hence among the g0 residue classes of the gap progression index modulo g0 there is EXACTLY one which makes both m_i integral. Its gap period is therefore
    P_int=g0 P=q |D0|=q |d|/r.                        (8)
This amounts to λ=0 in the common fractional family (2). It can be imposed on the enlarged true difference labels without knowing whether a physical positive m lift exists. An alternative direct derivation is to take the unique integral joint m_1 congruence modulo q L/r (CRT of both full anchor conditions using d_m divisible r); set m2=m1+d_m. The affine exact formula (B) sends its integer lift step q L/r to signed gap step σ P_int. Thus one integral class always exists on the exact necessary difference congruence, not only when an actual short positive lift exists.

For the BROAD short gap window of width K=M/A, use this necessary integral residue rather than the old rational one, if the aim is actual integer pairs. Geometry's positive bound for fixed r and dyadic D≈|D0|,
    #D_pair(r,D)≪X^ε A D M/r²,
now implies
    Σ_diff 1/P_int≪X^ε A M/Q,
since dividing by q D costs AM/(Q r²) per fixed r,D, summing dyadic D and exact r. On r dyad R_g this gains R_g^-1. Hence the exact short-window coefficient sampling with width K may use low total raw conductor threshold H_int a fixed multiple of
    H_int=X^(2/3)/(A M), 
or H_int R_g on that r dyad; the aggregate low cost fits the direct target X^(2/3)/Q. Indeed (K+H_int)Σ 1/P_int is ≪X^ε(M²/Q+X^(2/3)/Q), and M²≤X^(2/3). Compared with the rational majorant's H_gap=X^(2/3)/M², this improves the cap Z^30 to Z^35 by removing the possible fractional multiplicity. This is a necessary low-sector deletion only, not a high signed bound.

However the exact PHYSICAL m interval changes the picture of independent scale gain. With the actual fixed difference d_m, both m_i in [M,2M] mean
    m1 ∈ [M,2M] ∩ [M−d_m,2M−d_m].
If |d_m|<M its center is (3M−d_m)/2 and length M−|d_m| (endpoint conventions harmless); otherwise it is empty except a boundary. Under the exact affine relation
    Δk=(d/L)m1 + (a1 d_m+s t)/L,                    (9)
this becomes a gap interval of center
    (d/L)(3M−d_m)/2+(a1 d_m+s t)/L
and length |d|(M−|d_m|)/L. In particular its general scale is K_d=|d| M/L≈(|d|/A)K; the formal broad K window can admit m_i larger by A/|d| as above.

For exact smooth positive physical weights w1(m1/M) w2((m1+d_m)/M), the affine gap weight is a smooth function on scale K_d, with the actual d_m/M parameter and center. Its Fourier coefficient width relative to the integral period is precisely
    K_d/P_int = M/(q L/r).
Indeed the common step identity above gives
    e(n Δk/P_int) =
      e(n (a1 d_m+s t)/(L P_int)) · e(σ n m1/(q L/r)).
The first factor is a fixed real carrier at the exact t label. Thus taking the physical gap window and its integral residue is just taking the original full m_1 joint anchor window, with identical normalized Fourier scale q L/(r M) and the corresponding affine sign/center. This is an ALL-r, all-overlap identity independent of the reciprocal coprime assumptions in §§2–4. It does not depend on approximating an actual positive weight by separate independent intervals.

Conclusion: one may either use the broader K window and the improved integral low cutoff above (a genuine selected majorant), or retain the exact physical m intervals, which returns the original joint m-anchor problem with no independent new d-carrier cancellation. In particular the extra fractional lift family is not unavoidable, and removing it is a precise mathematical correction/strengthening of that positive majorant. These identities isolate the need to exploit actual arithmetic beyond just switching between gap and m coordinates; they still do not supply a high signed estimate.

Independent internal audit passed (8)–(9), weighted low cutoff, and the exact physical Fourier-scale identity.

## Finite independent check and scope

A separate exact-integer enumeration verified the rational denominator and unique integral lift on 63,260 eligible necessary-data samples, including 384 with g0>1 and 30,460 with overlap gcd(q,D0)>1. This does not require positivity of the reconstructed rational rows, and is not a proof of any asymptotic estimate. The algebraic proofs above and the independent review establish the scoped exact identities, not a new signed upper bound or the endpoint.

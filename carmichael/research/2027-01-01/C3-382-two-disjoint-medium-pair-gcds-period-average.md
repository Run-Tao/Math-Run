# Finite signed fourth sector with two disjoint medium pair gcds

January 1, 2027. This covers a genuine class of modulus tuples in which all four singleton shares may be weak. It is different from the paired-shared-divisor sector: here the useful shares can be completely INTERNAL to two disjoint pairs, with no shared primes between them. The key is to average the first CRT period as an ordinary integer variable after the signed progression estimate, rather than apply an absolute second-moment bound over remaining pair frequencies.

## 1. Result and hypotheses

Let Q=TK, X_0=T²Y, Y≫K² by a fixed power, with the actual centered short-product pulse combs and normalized numerator bands |b|≍K. Select two disjoint pairs q_1,q_2 and q_3,q_4, with
    d=(q_1,q_2)≍D,     h=(q_3,q_4)≍E,
    1≤D≤E≤cT,
where c is a sufficiently small fixed constant in terms of the compact frequency and modulus supports. Comparable constants in D≤E are harmless. The mask may impose arbitrary additional conditions on the actual four moduli and on the remaining two numerator labels b_3,b_4, but not on x or on arbitrary first-pair numerator frequencies b_1,b_2. The latter are expanded in their actual physical Schwartz pulse form.

The selected signed contribution to the mixed or self fourth expansion satisfies
    ≪_eps X^eps T(1+T/D) L_*
        [ Q²/E + H²/T ],                                   (1)
where L_*=Q²/D and H=X_0/L_*≍YD/K². Under D≤cT its ratio to the desired X_0T² is at most
    X^eps [ T² K⁴/(Y D² E) + Y/(T K²) ].                   (2)
Thus (1) is endpoint-scale whenever
    D² E ≳ T² K⁴/Y,     Y≲T K².                            (3)
At the highest balance dyad T≈K³ and Y≈K⁴, condition (3) is simply D²E≳T². In particular both disjoint pair gcds at least of size T^(2/3) suffice, even when all their singleton shares are below a fixed small multiple of T. These are real additional cases, for example two internally shared but mutually coprime pairs, each internal gcd of size T^(2/3). No assumption that all tuples have this property is made.

## 2. Signed progression and positive period enlargement

Work first with the integer sampling variable x_0 in x=x_0+theta, theta∈[0,1); all constants are uniform in theta. Expand only the first two factors in the physical pulse form, truncate their effective displacement widths at T X^zeta with rapid tails, and fix q_1,q_2 and their short shifts. Compatibility imposes the common CRT progression x_0=x_*+L_0u, with
    L_0=[q_1,q_2]≍Q²/D=L_*.
The number of compatible ordered first-pair shifts is ≪_eps X^eps T(1+T/D). For any prescribed L_0, the number of ordered first-pair moduli is divisor-bounded. These statements include composite moduli and arbitrary prime powers.

On the actual progression, retain the two remaining centered rational combs. For each remaining label pair their phase is e((x_*+L_0u)β), where
    β=b_3/q_3 ± b_4/q_4,
and the signs are determined by the original conjugations. Ordinary smooth Poisson in u, on an interval of normalized observed length X_0/L_0≍H≫1, bounds the SIGNED progression contribution by
    O_J( K^(-2) H (1+H ||L_0 β||)^(-J) ).                 (4)
The normalized derivatives of its fixed smooth coefficients are uniformly bounded on the observed scale; the first-pair offset is harmless. As usual all nonnearest dual terms are absorbed by the rapid decay and H≫1.

The bound (4) is pointwise nonnegative. We may now drop all further restrictions on the remaining pair except its gcd dyad and prescribed support, and enlarge L_0 from the actual periods to ALL positive integers in a fixed comparable interval L≍L_*. This is done only after the signed progression estimate. The first-pair divisor multiplicities and maximal shift factor are paid once. It suffices to bound
    sum_{q_3,q_4:(q_3,q_4)≍E} sum_{b_3,b_4}
        K^(-2) sum_{L≍L_*} H (1+H ||L β||)^(-J).           (5)
Smooth numerator magnitudes can be replaced by a single nonnegative bounded envelope in this expression. This enlargement respects the explicitly allowed mask scopes.

## 3. Exact beta denominators and the period average

A key fact is that β in (5) is never zero. If b_3/q_3 ± b_4/q_4=0, the quotient q_3/(q_3,q_4) divides b_3 by coprimality of the two quotients. This is impossible because q_3/h≫K when h≤c'T and |b_3|≲K, with c chosen sufficiently small relative to the fixed dyadic constants. There are no zero numerators in the centered comb.

Write the reduced β=P/e, with (P,e)=1 and P≠0. Then
    c'T≤e≤[q_3,q_4]≲Q²/E≲L_*,
and |P|/e≲1/T. The lower bound follows from nonzero β and the frequency band. The upper bound follows from E≥D.

For each such rational β the complete set of residues L P mod e is a permutation of Z/eZ. An interval of L length O(L_*) meets each residue at most O(1+L_*/e)=O(L_*/e) times because e≲L_*. For J>2,
    sum_{a mod e} H (1+H ||a/e||)^(-J) ≪ H+e.
Indeed the zero residue contributes H, and the nonzero residues are bounded by the integral of the decreasing tail with integer spacing 1/e (the same estimate holds for either relative size of H and e). Therefore
    sum_{L≍L_*} H (1+H ||Lβ||)^(-J)
       ≪ L_* (1+H/e).                                      (6)
This is a positive rational period count in the enlarged L variable only, not an assertion that the original x progression samples complete cycles. The important point is that this additional period variable ranges through more than the reduced remaining pair denominator, even though the original common x period can be very long.

## 4. Large and small remaining rational denominators

The total coefficient mass of the remaining pair with h≈E is ≪Q²/E: there are at most
    sum_{h≍E} O((Q/h)²) ≪ Q²/E
ordered modulus pairs, and the two numerator counts O(K²) cancel the coefficient scale K^(-2). Hence the e≥H sector of (5) contributes ≪L_* Q²/E by (6). The same raw mass handles the 1-term of (6) for e<H.

For the extra H/e term with e<H, we use the exact rational pair-mass identity, here included for self-containedness. Group each input frequency b/q into its reduced signed fraction p_i/d_i; the grouped weight is O(T/d_i) since q≈Q and the possible common multipliers cost O(Q/d_i) against the coefficient K^-1. For given nonzero exact center β=P/e and fixed numerator dyads d_i≈V_i, enumerate O(V_1 V_2/T²) signed nonzero p_1,p_2. If p_1/d_1+p_2/d_2=P/e, then
    (P d_1-e p_1)(P d_2-e p_2)=e² p_1 p_2.
The integer on the right is NONZERO. All heights are polynomial, so signed divisor enumeration gives X^eps possibilities for d_1,d_2 for each fixed p_1,p_2 (P≠0). The coefficient product O(T²/(V_1 V_2)) cancels their enumeration cost. Summing dyads gives
    R_β := total coefficient mass at this exact β ≪_eps X^eps.
This holds for either sign after reflection, and allowing all input moduli only enlarges the mass. It applies in particular to any selected pair gcd dyad.

For each e≥c'T, there are O(e/T) possible signed nonzero numerators P with |P|/e≲1/T, including the case e comparable to T; if no numerator exists the sum is empty. Thus the extra H/e factor in (6) for e<H has total weighted cost at most
    X^eps sum_{c'T≤e<H} (e/T) (H/e)
       ≪ X^eps H²/T.
It follows that (5) is ≪_eps X^eps L_*[Q²/E+H²/T]. Combining with §2 gives (1).

For D≤cT, T(1+T/D)≪T²/D. Since Q=TK, X_0=T²Y, H=X_0/L_*,
    [T²/D * L_* * Q²/E] / (X_0T²)
       = Q⁴/(D² E X_0)=T²K⁴/(Y D²E),
    [T²/D * L_* * H²/T] / (X_0T²)
       = H/(DT)=Y/(T K²).
This proves (2)--(3).

The pointwise positive enlargement in §2 is limited to the true signed progression remainder. It does not assume any random offsets or independent numerator distributions, and does not complete the original x interval. Arbitrary first-pair numerator masks remain excluded. If a pair gcd is already ≳T, the earlier large-pair theorem may instead be used at Y≳K⁴. The generic all-small disjoint-pair sector and generic one-strong singleton tuples not satisfying (3) remain open.

Independent mathematical cross-check passed the nonzero rational center, period enlargement following signed summation, exact pair-mass divisor count, small-denominator contribution and scale comparison. Internal AI review, not human peer review.


## 5. Stronger reciprocal-denominator average removes the H²/T term

The exact pair-mass estimate in §4 is not needed for the small denominator loss. In fact a stronger weighted reciprocal-denominator average holds on the entire nonzero remaining-pair sector. Fix its exact gcd h=(q_3,q_4)≈E and write q_i=h n_i, with (n_3,n_4)=1 and n_i≈Q/E. The numerator
    s=b_3 n_4 ± b_4 n_3
is NONZERO by the same weak-pair argument, and independent of h. The reduced denominator of β=s/(h n_3 n_4) satisfies
    1/e = gcd(s,h n_3 n_4)/(h n_3 n_4)
        ≤ gcd(s,h) gcd(b_3,n_3) gcd(b_4,n_4)/(h n_3 n_4).    (9)
Indeed gcd(s,n_3)=gcd(b_3,n_3), since n_4 is coprime to n_3, and similarly for n_4; gcd with a product is bounded by the product of the separate gcds prime by prime, even when h shares primes with n_i.

For fixed n_i,b_i with s≠0, divisor expansion gives
    sum_{h≈E} gcd(s,h)/h ≪_eps X^eps.
To see this use gcd(s,h)=sum_{l|s,l|h} φ(l). A nonempty divisor l is at most O(E), and the sum of l/h over multiples h≈E is bounded by an absolute constant. There are divisor-many l|s since |s| is nonzero of polynomial height. All exact h conditions may be discarded in this positive upper bound. Also for each fixed nonzero b≈K and any nonempty N_0≈Q/E,
    sum_{n≈N_0} gcd(b,n)/n ≪_eps X^eps,
by the identical divisor expansion over l|b. After (9) has been established on the coprime actual n_i, the remaining positive n_i sums may be enlarged to independent ranges. Multiplying these estimates and summing O(K²) signed numerator tuples cancels the coefficient K^-2. Consequently
    sum_{q_3,q_4:(q_3,q_4)≈E} sum_{b_3,b_4} K^(-2) / e ≪_eps X^eps, (10)
with β=0 excluded. This is a uniform genuinely arithmetic mean, not a spacing assumption.

Use (10) directly in (6), over ALL remaining rational denominators. Together with the unchanged raw mass Q²/E this strengthens (1) to
    ≪_eps X^eps T(1+T/D) L_* [ Q²/E + H ].                 (11)
Its ratio to X_0T² for D≤cT is
    ≪_eps X^eps [T² K⁴/(Y D² E)+1/D].                     (12)
In particular the side condition Y≲T K² in (3) can be REMOVED altogether. The other hypotheses and masks are unchanged, and the first term's genuine divisibility threshold is still needed. This proof supersedes the small-denominator mass estimate of §4 for this particular application.

Independent mathematical cross-check passed the nonzero numerator, gcd separation, divisor expansion and resulting removal of the upper Y condition. Internal AI review.

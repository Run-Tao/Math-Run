# Retained-sector extension of common-class Eisenstein completion

Independently AI-cross-audited restricted theorem, 31 December 2026. This is an extension of the proven fundamental-discriminant, norm-coprime-Delta theorem. Its scope is explicitly restricted and independently checked. The new count still only excludes small reduced minima, not generic classes or the endpoint.

## 1. Common ideal factors and orientational pairing

Let Delta=3m²+4k=f² Delta_sf, Delta_sf positive squarefree. Since Delta ≡3m² (mod 4), the maximal-order discriminant may be -Delta_sf or -4 Delta_sf; in this note write -Delta_K for the actual *fundamental field discriminant* and let F be the positive integer conductor of Z[omega], so Delta=F² Delta_K, F≤f. This distinction matters if m is even. We use F (not the squarepart root f) in all exact lattice formulas below; estimates F subpower follow from f subpower.

Let O be the maximal order of K=Q(sqrt(-Delta)), omega=(m+i sqrt(Delta))/2, A_t=1+t omega. Let

    G_t = gcd((A_t), (bar A_t)),  J_t=(A_t) G_t^{-1}.

All ideals are integral and invertible in O. G_t is conjugation-stable. At split primes J_t has at most one orientation; at inert or ramified primes J_t has zero valuation because the prime is fixed by conjugation. Real product A_a A_b A_c ensures that the orientation valuations of the three J_t balance. Define oriented edge ideals

    J_ab=gcd(J_a,bar J_b), J_bc=gcd(J_b,bar J_c), J_ca=gcd(J_c,bar J_a).

By opposite-valuation pairing at each split prime,

    (A_a)=G_a J_ab bar J_ca,
    (A_b)=G_b J_bc bar J_ab,
    (A_c)=G_c J_ca bar J_bc.

Since G_t stable, G_t²=G_t bar G_t=(Norm G_t). Write g_t=sqrt(Norm G_t), possibly irrational. The edge identity A_a A_b=−U_ab bar A_c and cancellation gives

    (U_ab)=G_a G_b G_c^{-1} (Norm J_ab),

so Norm J_ab=U_ab g_c/(g_a g_b), and cyclic permutations. These expressions denote actual integers despite the use of square roots.

The shared prime factors G_t divide the principal ideal (sqrt(-Delta)): indeed they divide A_t−bar A_t=t sqrt(-Delta) and are coprime to t. Thus for fixed m,k there are X^epsilon possible choices of all G_t, with polynomial heights. The all-prime valuation audit from the intrinsic torus monomial obstruction gives g_t≤gcd(Delta,mt+2). Restrict to the sectors F≤f<X^epsilon0 for arbitrarily small fixed epsilon0, and g_a≤T^(2+eta),g_b,g_c≤T^(3+eta) at T35, or all g_t≤T^(1+eta) at T21 (after the corresponding sparse deletions). Orientations involving fields Q(i) or Q(sqrt(-3)) cannot occur here for large M, since then F≈M (contradicts subpower F); thus maximal-order units are ±1.

## 2. Recover a common lattice with controlled ratio

The ideal class identity [G_a][J_ab][J_ca]^{-1}=1 gives [J_ca]=[G_a][J_ab]. Choose integral representative I of class J_ab. Write

    J_ab=(z_u) I,   J_ca=(z_w) G_a I.

Then z_u∈I⁻¹, z_w∈G_a⁻¹ I⁻¹. The principal identity for A_a becomes

    (A_a)=( N(I) N(G_a) z_u bar z_w ).

Since units are ±1, after a generator sign change one gets the positive product
A_a=N(I) z_u bar(w_tilde), where w_tilde=N(G_a) z_w belongs to I⁻¹ because N(G_a) G_a⁻¹=bar G_a=G_a is integral.

The norm form on I⁻¹ yields

    Q(u)=Norm J_ab=U_ab g_c/(g_a g_b),
    Q(w)=N(G_a) Norm J_ca=U_ac g_a g_b/g_c.

Alternatively choose I in class J_ca, write J_ab=(z_u)G_a I, J_ca=(z_w)I and scale z_u instead. The norm ratio multipliers become g_a g_c/g_b and its reciprocal. Choose the option whose ratio multiplier L is closer to one logarithmically. Indeed log L choices are log g_c−log g_b ±log g_a, so min absolute ≤max(log g_a,log g_b,log g_c). Thus

    Q(u)=U_ab L, Q(w)=U_ac/L,
    max(L,1/L)≤max(g_a,g_b,g_c),

with product of norms unchanged. Include both choices when counting; choose for each tuple one satisfying this bound.

Take a reduced positively oriented basis of I⁻¹, norm form Q=[r,B,C0] discriminant -Delta_K=−Delta/F². It is primitive integral, r≤sqrt(Delta_K/3)≪M/F, C0≫Delta/(F²r). The imaginary part of N(I) z_u bar z_w is sqrt(Delta_K)/2 det(u,w), hence det(u,w)=F a. The real constant equation is

    u^T H_F w=F,
    H_F=[[F r,(F B−m)/2],[(F B+m)/2,F C0]],

since A_a=1+a omega. The entries are integral because F² B²≡−Delta≡m² mod4, and det H_F=D. Norms remain Q(u),Q(w) as above.

The coordinate bounds become

    |u2| ≪ sqrt(A F² r B_box L/(M C_box)),
    |w2| ≪ sqrt(A F² r C_box/(M B_box L)),
    |u2 w2| ≪ A F² r/M,

since U_ab≈M A B_box/C_box and U_ac≈M A C_box/B_box. Here B_box,C_box denote original dyadic widths, not form cross coefficient B. On our near-balanced critical neighborhoods B_box/C_box is subpower/comparable; retained max g gives max second-coordinate width ≪F sqrt(r) times an arbitrarily small power loss (Ar/M contributes T^-3 or T^-1, canceled by T³ or T). Using r≪M/F gives max width ≪sqrt(F M) T^small. This is strictly less than a≈T4 in T35 or a≈T3 in T21. Therefore neither second coordinate can be zero: if u2=0, the integral pairing u^T H_F w=F forces u1|F, whereas det(u,w)=F a forces |w2|>=a; contradiction. Same if w2=0. Thus P=u2w2 is nonzero in the retained hard neighborhoods.

## 3. Scaled positive norm completion

Set P=u2w2≠0, Z=u1w2+u2w1. Then Z²−F²a²=4u1w1P. Multiply u^T H_F w=F by 4P/F to obtain

    r(Z²−F²a²)+2 B P Z−2m a P+4 C0 P²=4P.

Put Y=rZ+B P. By the norm-form discriminant,

    Y²=F² r² a²+2rmaP+4rP−(Delta/F²) P².

Multiplying by 3F² and completing the square gives the exact identity

    (3mP−F² r a)²+3(FY)²
       =4F⁴r²a²+12F²rP−12kP².

Fix a,r,k,F,P. This is an Eisenstein norm equation of polynomial height, with divisor-many representations for positive RHS, one for zero and none for negative. Recover m from the first coordinate and require the second divisible by F to recover Y. Check Delta=F² Delta_K for the resulting actual conductor. Then determine B by BP≡Y mod r, at most O(gcd(P,r)) choices in |B|≤r, and Z=(Y−BP)/r. Enumerate signed divisor pairs u2,w2 of P, recover u1,w1 from (Z±F a)/2, and C0 via discr. At this point m,k,Delta are known, so enumerate divisor-many possibilities of G_t and the class-orientation choice, recover U_ab,U_ac from the exact norm ratio L and hence original b,c uniquely as (U_ab+p0)/h,(U_ac+p0)/h. This may count extra integral candidates, harmless for an upper bound. There is no need to enumerate G_t prior to fixing the norm representation, which is why their possible polynomial-size norms create no counting loss.

Sum the nonzero |P|≪A F²r/M with gcd(P,r): the sum is ≪(A F²r/M)tau(r), no additive one. Sum a,k,r and F up to an arbitrarily small power (an additional restriction, not a consequence of the existing squarepart pruning). Thus

    N_sector ≪ X^(epsilon+O(epsilon0)) A R²,

where the sector is defined by the reduced minimum r<=R of the common lattice chosen by the smaller norm-ratio option, together with the stated retained F,g bounds. By choosing epsilon0,eta sufficiently small relative to a strict desired margin, this has the same T35 r<=T^(4−delta) and T21 r<=T^(2−delta) strict power-saving cutoffs as the fundamental theorem, now without requiring any norm coprimality to Delta or fundamental Delta. It remains a small-class-minimum restriction. Generic r≈M/F remains uncontrolled. The proof is an exact correction for conductor and stable ideals, not an assumption that they were originally absent.

## Audit and essential scope correction

Newmethod independently audited all ideal, lattice, norm-ratio, conductor, parity, pairing, completion, recovery and P=0 steps and returned PASS. The algebra is valid on the explicitly small-conductor sector. **Do not assume subpower conductor for all generic tuples**: the separately proved Delta squarepart deletion has bound M²/F0+M^(5/3), which only deletes F0>T^(2+delta) at T35 or >T^(1+delta) at T21, not all positive exponent F0. Prior C3-104 subpower conductor pruning for D_t=4a²k+3 concerns a different discriminant. Thus 'retained sector' here always means an explicitly retained subpower/sufficiently small conductor F plus the f_t caps. For general F in a dyadic range F0, the summation cost F² per conductor and F0 possible conductors gives count X^epsilon F0³ A R², conditional on the P=0 width exclusion (adjust margins accordingly). No full generic extension follows. The original fundamental, norm-coprime theorem remains independently proved. At T35/T21 the stronger Eisenstein count is meaningful above elementary nonempty thresholds; generic r≈M/F remains open.

## Further independently cross-audited correction: all conductor ranges


The positive norm count actually applies in every conductor range on the retained g_t caps near the hard boxes; no subpower conductor hypothesis is needed for P!=0. The earlier small-conductor argument can be strengthened as follows. Call a vector unadjusted if its corresponding integral ideal zI is J_edge; adjusted if zI=G_a J_edge after the above rational scaling. The first supports at most one split orientation and no inert/ramified primes, so has no nontrivial rational-integer ideal divisor. If an unadjusted vector has second coordinate zero, its first is therefore ±1, and det(u,w)=F a forces the other second coordinate to have absolute value F a. But its squared width is at most O(A F (C_box/B_box) max g_t) using r≪M/F. This would force F A≪(C_box/B_box) max g_t, impossible on retained near-balanced hard regions where max g_t≪A by a power margin.

If the adjusted vector has zero second coordinate, its first coordinate d divides F by the integral pairing F; also (d) divides G_a J_edge, with the minimum rational-prime valuation supplied entirely by the stable G_a (the J edge has one orientation only). Thus d²≤Norm G_a=g_a², i.e. |d|≤g_a. If the adjusted vector is u, its norm is comparable to M A (B_box/C_box) g_a g_c/g_b, while r d²≪(M/F) min(F²,g_a²). Cancel M g_a and deduce A(B_box/C_box)g_c/g_b≪min(F/g_a,g_a/F)≤1, impossible by g_b≪A in the same hard neighborhoods. If the adjusted vector is w, swap b,c in this argument. Therefore P!=0 irrespective of conductor. Extra-unit fields Q(i) or Q(sqrt(-3)) cause no difficulty even for large F: when the pair generators yield A_a up to a unit, absorb that unit into z_u. Multiplication by any unit preserves I⁻¹, ideal and norm; only this one pair identity is needed, so the assumption of units ±1 in Section 1 is unnecessary.

Consequently the exact positive norm completion estimate in a DYADIC conductor range F0≤F<2F0 is X^epsilon F0³ A R²: the factor F0³ comes from summing O(F0) possible conductors and the P-width factor F². It holds on the g_t caps (and near-balanced hard ranges), without assuming F0 subpower. For the genuinely small conductor regime F=X^{o(1)} this gives the stronger AR², but large conductor cannot be absorbed as subpower, nor does the reduced bound r≪M/F itself close the generic count (plugging R≈M/F gives F A M²). Combining with the separate squarepart pruning gives only restricted-sector gains. No global high-r coverage is claimed.

## Medium-conductor hybrid with the independent squarepart count

There is a useful second bound when F is dyadic between F0 and 2F0 and F≪M (with a fixed power margin, so F²r≪FM<D). For fixed m,k the conductor F is fixed. Enumerate the divisor-many G_t and two class orientations. Each reduced form of minimum r has at most X^epsilon A F² r/M pairs of u2,w2: both are nonzero by the all-conductor exclusion, hence the product of widths gives this bound without additive ones. The nonsymmetric pairing has the direct identity

    (2F r u1+(F B+m)u2)(2F r w1+(F B−m)w2)=4(F² r−D u2w2).

Its RHS is nonzero in F≪M because u2w2 is a nonzero integer and F²r<D. Thus divisor-many first coordinates for each second-coordinate pair. For each r, the fundamental discriminant −Delta_K gives divisor-many reduced B modulo 2r (the ramified odd prime exponent is at most one, and the 2-adic factor is bounded). Sum reduced forms r<=R to obtain X^epsilon A F² R²/M tuples per fixed m,k.

The separate Delta squarepart count, before multiplying A completions, bounds all such base pairs (m,k) with some conductor F~F0 by K(M/F0+F0) X^epsilon, or by K M²/F0² X^epsilon through the Pell switch. Multiply the per-base count to obtain the hybrid

    N_F(R) <<_epsilon X^epsilon min{
        F0³ A R²,
        (M F0+F0³) R²,
        M² R²,
        M²/F0+M^(5/3)
    }.

The first term is the Eisenstein completion; the second and third are the new base-pair hybrid; the last is the independent squarepart deletion. The per-base hybrid needs F≪M, satisfied on the hard retained conductor ranges. This is a meaningful medium-conductor improvement: in the T35 balanced box retained conductor exponent phi≤2, the Eisenstein cutoff for strict savings is rho<4−1.5phi for R=T^rho, while the hybrid gives rho<(5−phi)/2 and is better for phi>1.5. In the T21 balanced box retained phi≤1, the cutoffs are rho<2−1.5phi and rho<(3−phi)/2, with the hybrid better for phi>.5. The generic upper r≈M/F remains far above; these are strictly sectional gains, not a new global exponent or an endpoint proof.

Newmethod independently cross-audited the medium-conductor hybrid: PASS. In particular f, the squarepart root of Delta, is F or 2F, so base-pair dyadic conductor bounds follow directly from squarepart divisor/Pell counting. For the actual conjectural target L=M(ABC)^{1/3}, the first term A F³ R² is within L when R≤[M(ABC)^{1/3}/(A F³)]^{1/2}; when F²≤M the hybrid term MF R² is within L for R≤[(ABC)^{1/3}/F]^{1/2}. The whole conductor sector is covered by the squarepart deletion when F≥M/(ABC)^{1/3} and M²≤ABC. In T35 units the true target is T^(35/3), not the historical T^12: the cutoffs become rho≤23/6−3phi/2 and rho≤7/3−phi/2 (F=T^phi,R=T^rho), with crossover phi=3/2. The conductor sector phi≥7/3 is at most target+epsilon by squarepart pruning (M^(5/3) ties target, not a strict saving). At T21 target T^7, cutoffs remain 2−3phi/2 and 3/2−phi/2, crossover phi=1/2, and phi≥1 covered. These are scale-specific illustrations of the exact general formulas; high reduced minima comparable to M/F remain open. All hypotheses of the retained-sector theorem (g_t caps, near-balanced ranges) are still required.

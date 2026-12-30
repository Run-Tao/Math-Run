# Uniform removal of large common first-edge gcd

This note combines the audited squarepart estimate C3-81 with the primitive lattice estimate C3-87 (Blind). It concerns actual tuples only in the critical box X=T^35, A=T^4, B=C=T^5, M=T^7, H=T^6, K=T^3; it is not a complete improvement of C3(X). The argument works for all integer gcds, not only primes.

Let normalized a,b,c be pairwise coprime, h=ak-m>0, s=b+c, Q=ab+ac+bc, t=1+a^2 k, p0=am+1=t-ah. The exact equations are hbc=p0s+a and hQ=ts+a. The positive first-edge factors are U_ab=hb-p0, U_ac=hc-p0. Their product P(a)=p0^2+ah=a^2m^2+am+1+a^2k. Put g=gcd(U_ab,U_ac). In particular g^2 divides P(a). Also gcd(h,p0)=1: any common prime would divide a by hbc=p0s+a, contradicting p0=am+1. Consequently gcd(g,h)=1 and g divides c-b. Thus 1<=g<=O(C) and ell=(c-b)/g is a positive integer.

## 1. Overlapping estimates

C3-81 gives, uniformly in a dyadic G>=1, the following bound on the number of actual tuples with a witness g0~G such that g0^2|P(a):

    N_squarepart(G) <<_eps X^eps AK(G+H/G).

It applies to the common gcd g itself, or to any divisor of g. Recall the short proof: for fixed a,k, complete the square 4P(a)=(2am+1)^2+D_t, D_t=4a^2k+3, and (a,g0)=1 by P(a)=1 mod a. Standard prime-power roots have multiplicity X^eps gcd(g0,f_t), where f_t^2 is the full squarepart of D_t (odd insufficient valuations forbid roots, and the factor at 2 is bounded). h is therefore in at most that many classes modulo g0^2. The h interval contributes (1+H/G^2); sum over positive g0~G via Σ_{d|f_t}d floor(2G/d)<<G tau(f_t); each fixed a,k,h gives divisor-many b,c. This proves the stated bound and all endpoint terms.

C3-87 gives for the actual common gcd in the dyadic box g~G the independent estimate

    N_common(G) <<_eps X^eps (BC+ABH/G).

For completeness, hb^2+a=s(hb-p0), hence g s divides hb^2+a. Fix (g,b,ell), with c=b+g ell and s=b+c determined. From hQ=ts+a modulo a, hbc=s mod a, and gcd(a,bc)=1, we have d=gcd(a,h)=gcd(a,s), so d|s. Write (a,h)=d(a',h') with gcd(a',h')=1. The lattice congruence is a'+b^2h'=0 mod gs/d, a homogeneous rank-two lattice of index gs/d because the first coefficient is 1. In the scaled centered box of widths O(A/d),O(H/d), its covolume is comparable to gs d/(AH). If the box contains no two independent lattice vectors, the vectors lie on one line through the origin and at most two are ambient primitive, since a primitive Z^2 vector on a rational line is unique up to sign. Otherwise the second successive minimum is O(1) and Minkowski plus the fixed-dimensional lattice point bound give O(1+AH/(dgs)) candidates. Sum over the divisor-many d|s to obtain O(X^eps(1+AH/(gs))). Each such a,h determines at most one k=(hQ-s-a)/(a^2s) and m=ak-h, so no multiplicity is lost. For g~G, the number of triples (g,b,ell) with positive ell and c~C is O(G * B * C/G)=O(BC), because G<=O(C) if any tuple exists and positive multiples have no spurious endpoint term. Since s~C, this proves BC+ABH/G. No discriminant, prime or unit root hypothesis beyond actual pairwise coprimality was added.

## 2. Full overlap and exact saving

For any fixed delta>0 consider g>=T^(1+delta). Dyadically partition the possible g with G<=O(C). If G<=T^4, C3-81 at the wing gives

    AK G + AKH/G <= O(T^11 + T^(12-delta)),

where G at the lower threshold may differ by a fixed factor, immaterial to the bound. If G>=T^4, C3-87 gives

    BC+ABH/G <= O(T^10+T^11).

Summing logarithmically many dyadic ranges yields

    # actual tuples with gcd(U_ab,U_ac)>=T^(1+delta)
       <<_eps T^(12-min(delta,1)+eps).

This includes the top G~T^5 sector at the even stronger T^(10+eps) scale. All inequalities have a fixed strict margin for every fixed delta>0; the exponents vary continuously, so the same power-sparse conclusion holds in a sufficiently small neighborhood of the critical exponent box. The generic surviving first-edge gcd is only g<T^(1+delta). The prime-g Fourier and collision questions are therefore unnecessary for deleting the actual top common factor, but may remain meaningful for other relaxations.

## 3. Do not extrapolate to the other shared vertices

If instead g=gcd(U_ab,U_bc) is a common factor at vertex b, the analogous auxiliary h_b=bk-m has size H_b~T^8 at this wing, not H~T^6. The other vertices have widths A,C, and the same primitive-lattice algebra gives AC+AB H_b/G, whose second term is T^17/G. Since G<=C~T^5, this only ties T^12 at its very top and does not give a strict saving throughout. Likewise the common factor at vertex c leads to AB+AC H_c/G with H_c~T^8. Even the norm squarepart analogue at vertex b, B K(G+H_b/G), minimizes at T^12. The asymmetric first-vertex scale is essential to the positive overlap. No statement removing large common gcds at all three vertices has been proved here.

Review: C3-81 independently audited by Iteration, English/Paper, Blind and root. C3-87 primitive vector bound and automatic d|s simplification independently audited by Iteration and root (rank-one and recovery checks explicit above). The overlap is a direct exact comparison of these bounds; it is not a probabilistic independence argument.

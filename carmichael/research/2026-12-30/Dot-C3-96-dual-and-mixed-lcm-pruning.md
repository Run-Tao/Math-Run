# Dual linear-form norm-gcd pruning

**Scope.** This is an unconditional restricted-sector estimate for actual three-prime Carmichael tuples. It is complementary to the double primitive lattice estimates for common edge gcd and for gcd of the norm with forms in b,c. It uses forms in the other pair a,h. It does not improve the generic counting exponent by itself.

Use the critical box X=T^35, (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3), and the exact normalized identities for pairwise coprime a,b,c:

    h=ak-m, s=b+c, t=1+a^2k, p0=am+1=t-ah,
    Q=ab+ac+bc, hbc=p0s+a, hQ=ts+a,
    U=hb-p0>0, V=hc-p0>0,
    P=P(a)=UV=p0^2+ah,
    sU=hb^2+a, sV=hc^2+a.

These give gcd(a,h)=gcd(a,s), gcd(p0,ah)=1, hence gcd(P,ah)=1. The common edge gcd g=gcd(U,V) divides c-b because V-U=h(c-b) and gcd(h,p0)=1. Also gcd(g,s) divides gcd(c-b,b+c) and is at most 2. All variables have polynomial height in X. Use \(\preccurlyeq\) for an upper bound with an arbitrarily small X^epsilon factor.

## 1. Single dual form

Fix a primitive integer pair (lambda,mu) with both entries nonzero, coefficients bounded independently of X, and let

    L(a,h)=lambda a+mu h.

For a dyadic R>=1, count actual tuples for which there exists a positive integer r~R with r|P and r|L. Since P is coprime to ah, lambda,mu are units modulo r: if a prime of r divides lambda, it cannot divide mu by primitivity, and L=0 modulo that prime would force it to divide h, a contradiction; similarly for mu. In particular no losses in the forthcoming quadratic-root bound depend on coefficient size.

**Theorem.** Uniformly in R,

    N_dual(R) preccurlyeq BC + C R + AH + ABH/R.

Since L is nonzero and O(H) at the wing (H/A=T^2), any occurring R is O(H)=O(T^6). Thus every range R>=T^{3+delta}, for fixed delta>0, is strictly power sparse: the displayed terms give at most T^{max(11,12-delta)+eps}. The proof counts all possible witnesses and therefore also handles the full gcd. Forms with one coefficient zero have gcd 1 and need no treatment.

### First lattice-side root conditions and the overlap with s

Split r=r_U r_V with r_U|U,r_V|V, by allocating prime powers in P=UV. This need not be a coprime split. From the exact edge identities and lambda a+mu h=0 modulo r, we derive

    lambda b^2 = mu mod r_U,
    lambda c^2 = mu mod r_V.

Since lambda,mu are units there are divisor-many possibilities for these root classes, including the bounded factor at 2. Put q=gcd(r,s). For candidate b,c also require b+c=0 modulo q.

For every fixed pair of root classes we now obtain O(1) pairs of extended residue classes modulo

    M_b=lcm(r_U,q),      M_c=lcm(r_V,q).

Here are the full local details, important when g is not small. For p^e||q put f_b=v_p(r_U), f_c=v_p(r_V), so e<=f_b+f_c. If max(f_b,f_c)>=e, one of b,c is already fixed modulo p^e, and the sum condition fixes the other modulo p^e (or is inconsistent). If both f_b,f_c<e, the prime divides both edge factors and s, hence p|gcd(g,s), which is at most 2. Thus p=2 and min(f_b,f_c)<=1. In this case e−max(f_b,f_c)<=1, so there are at most two possible extensions of the root class with larger exponent before the sum condition fixes the other. Such a branch can occur only at 2. CRT over the primes gives the asserted O(1) class extensions. Likewise

    M_b M_c = r q^2/[gcd(r_U,q) gcd(r_V,q)] >= r q/2,

because for odd primes of q at most one split carries that prime (and e<=f_b+f_c), while the product of the two gcds has at most one extra factor 2. Therefore the number of b,c in the physical boxes for fixed witnesses r_U,r_V,q is at most

    X^eps (1+B/M_b+C/M_c+BC/(R q)).                 (1)

The exact condition q=gcd(r,s) may be ignored for this upper count except for its necessary sum congruence; only points with the exact q are used in the second estimate.

### Second homogeneous primitive lattice

For fixed b,c,witnesses put d=gcd(a,h)=gcd(a,s)|s and (a,h)=d(a',h'), with ambient gcd(a',h')=1. Because r|P and gcd(P,ah)=1, gcd(d,r)=1. The two necessary congruences are

    a'+b^2 h' =0 mod s/d,
    lambda a'+mu h' =0 mod r.

The first homogeneous lattice has index s/d (coefficient of a' is 1), the second index r (primitive coefficients). Their intersection index is divisible by lcm(s/d,r)=sr/(dq). No stronger independence is needed. After scaling widths A/d,H/d, its covolume is at least sr d/(q AH). For the centered enclosing box, if it contains only collinear lattice vectors there are at most two ambient primitive vectors on that line through the origin; otherwise both successive minima are bounded and Minkowski gives O(1+AH q/(d sr)). Summing over positive d|s costs only a divisor factor. For actual b,c,witnesses the number of a,h is thus bounded by

    X^eps (1+AH q/(s R)).                            (2)

Each a,h determines k=(hQ-s-a)/(a^2s) and m=ak-h uniquely if actual, so the count has no omitted multiplicity.

### Summing witnesses

For dyadic r_U,r_V with product R up to constants there are O(R) witness pairs; q|r adds a divisor factor. Use s~C, M_b>=r_U,q, M_c>=r_V,q, q<=O(C). Multiplying (1),(2) and the witness factor R, then absorbing constants, gives

    R + B R/M_b + C R/M_c + BC/q
      + AH q/C + ABH q/(C M_b) + AH q/M_c + ABH/R
    << BC + C R + AH + ABH/R.

Positive dyadic factors have no large endpoint loss; r=1 or q=1 is included. The logarithmic decompositions are absorbed by X^eps. This proves the theorem. No coprimality of r and s was assumed, and g may be arbitrary.

## 2. Fixed finite family of dual forms

Let L_i(a,h)=lambda_i a+mu_i h be a fixed finite family of primitive integer forms, nonzero coefficients, pairwise nonproportional. Then for every fixed delta>0, the actual tuples with

    product_i gcd(P,L_i(a,h)) >= T^{3+delta}

are strictly power sparse at the same critical wing.

For witness divisors r_i|gcd(P,L_i), let W=product r_i and r=lcm_i r_i. Pairwise gcd(r_i,r_j) divides the nonzero constant determinant lambda_i mu_j−lambda_j mu_i: a common divisor divides that determinant times both a,h; these are units modulo every divisor of P. Thus W/C_family<=r<=W. Split each r_i between U,V as above, and let r_U,r_V be the least common multiples of all assigned factors for U,V respectively. By bounded intersections between distinct i, their product is >=W/C_family and <=W. Each prime-power of r divides r_U r_V (the witness attaining its maximum exponent is split between those factors). Their overlap with s satisfies gcd(r_U,r_V,s)<=2 as before.

The congruences from distinct i for b or c either conflict or give divisor-many classes modulo the relevant least common multiple r_U or r_V, since each quadratic-root congruence has divisor-many unit roots. Put q=(r,s). The same local residue extension proof (using e<=f_b+f_c) gives classes modulo M_b=lcm(r_U,q), M_c=lcm(r_V,q), with M_b M_c>=W q/(2 C_family), M_b,M_c>=q. The first count is (1) with W in place of R. The second lattice imposes the baseline s/d congruence and all homogeneous dual-form congruences with respective indices r_i, because gcd(d,r)=1. The index is divisible by lcm(s/d,r)>=sW/(d q C_family), giving (2) with W. There are O(W) dyadic witnesses and divisor-many splits (fixed finite family). The same termwise estimate yields

    N_family(W) preccurlyeq BC + C W + AH + ABH/W.

To apply it to the full product, choose delta'=min(delta,1/4), delta0=delta'/2. First use the single-form theorem to delete any tuple having one full component >=T^{3+delta0}; this is a finite union of power-sparse sets. On the survivors each component is smaller than that threshold. If the full product exceeds T^{3+delta'}, choose a subset of full components accumulating until this threshold is crossed. The resulting witness product W is between that threshold and T^{6+delta'+delta0}, in particular W<<T^7, so C W is strictly below T^12 and ABH/W≤T^{12-delta'}. This proves the assertion for the family; numerical overshoot and all dyadic factors are harmless. It is important to use the individual pruning before selecting the subset: a naive overshoot by O(H) alone would be too large. There is no arbitrary growing-family uniformity here.

## 3. One growing primitive dual form

For any fixed 0<=theta<1/3, one may union over all primitive nonzero coefficient pairs with both entries nonzero and |lambda|,|mu|<=L0=T^theta. The single-witness proof is uniform in these coefficients: lambda,mu are units modulo r automatically, root multiplicity is independent of their size, the first residue-extension proof depends only on actual gcd(g,s)<=2, and the individual lattice indices follow from primitivity. Each occurring R is O(L0 H)=O(T^{6+theta}); the form cannot vanish at the wing since |mu h|>=cH dominates |lambda a|<=O(L0 A), for theta<2. There are O(L0^2) forms. Thus for any fixed dyadic R

    N_any(R) preccurlyeq L0^2(BC+C R+AH+ABH/R).

Using R<=O(L0 H), the terms other than the last are bounded at the wing by O(T^{11+3theta}), strictly below T^12 for theta<1/3. Consequently the sector admitting any such form with gcd(P,L)>=T^{3+2theta+delta} is power-sparse, for fixed delta>0. If the threshold exceeds all possible norms of the forms the statement is simply vacuous. This is one growing-form union, not a growing family product result.

## 4. Mixed primal/dual least-common-multiple pruning, with the extra gap divisor G

The preceding product estimates for *one fixed type of linear form* cannot simply be multiplied across primal forms in (b,c) and dual forms in (a,h): their norm gcds can have large overlaps. The correct mixed conclusion below concerns their least common multiple. It also incorporates the separate actual divisor

    G = gcd(2 m b+1, 2 m c+1).

This is odd, coprime to m,b,c, and divides c-b by subtracting the defining forms. Consequently gcd(G,s)=1. The actual equation hbc=p0s+a, reduced modulo G using b=c and 2mb=-1, gives hb^2=2b and hence hb=2 mod G. This is an affine (rather than homogeneous) congruence in (a,h) at fixed b,c.

Let a fixed finite family of primitive pairwise nonproportional primal forms be L_i(b,c)=lambda_i b+mu_i c, none proportional to c-b; their coefficients are bounded independently of X. Let a fixed finite family of dual forms M_j(a,h)=eta_j a+zeta_j h satisfy the conditions of Section 2. Define the mixed integer

    W_full = lcm(g, G, all gcd(P,L_i), all gcd(P,M_j)).

**Mixed theorem.** For every fixed delta>0, the actual tuples with W_full>=T^{3+delta} form a strictly power-sparse sector at the critical wing. No product across overlapping primal and dual families is asserted.

First select pairwise-coprime witnesses: assign each prime power attaining the maximum valuation in W_full to one component attaining that valuation. This gives witnesses g0|g, G0|G, r_i|gcd(P,L_i), d_j|gcd(P,M_j), all pairwise coprime, and their product is W_full. We may keep any subset of these witnesses (setting others to 1). Write

    W_P=g0 product r_i,     R_D=product d_j,     W=W_P G0 R_D.

We now bound any dyadic box of such witnesses with W<<T^{7−c0} for some fixed c0>0, eventually obtained by subset selection. In all formulas equalities of dyadic products are understood up to constant factors.

### First lattice: affine root classes combined with homogeneous primal and gap constraints

The primal conditions L_i(b,c)=0 mod r_i each have lattice index r_i by primitivity. The gap condition c−b=0 mod g0 G0 holds since g0 and G0 are coprime witnesses. Their homogeneous intersection therefore has index W_P G0 exactly, by CRT independence of the assigned witness moduli.

For the dual witnesses, split into U,V factors and aggregate least common multiples D_U,D_V; their product is R_D since the witnesses d_j are mutually coprime. Put q=gcd(R_D,s). As in Sections 1--2, root classes of the quadratic congruences for b,c extend through the sum s=0 mod q in divisor-many ways to classes modulo M_b=lcm(D_U,q), M_c=lcm(D_V,q), with M_b M_c>=R_D q/2; each M>=q. The stated residue-extension proof at 2 still applies because gcd(D_U,D_V,s)<=2. All these moduli are coprime to the primal/gap indices.

Intersect the two coordinate residue classes with the primal/gap lattice. If nonempty this is an affine coset whose difference lattice has index W_P G0 M_b M_c >= W q/2, by CRT. We do NOT apply a homogeneous primitive-vector bound to this first affine coset. Instead, if differences span rank two in the scaled B×C box, the two bounded successive minima give the usual O(1+BC/(Wq)) count. If differences have rank at most one, every pair of different points has some nonzero coordinate difference a multiple of M_b or M_c; along the single affine line the number is O(1+B/M_b+C/M_c). Thus in either case the first count for fixed witnesses and root choices is

    X^eps (1+B/M_b+C/M_c+BC/(W q)).                 (3)

### Actual affine lattice bound in (a,h)

This elementary lemma (the C3-95 actual affine argument) will handle the second coset without a primitive division. Fix actual pairwise coprime b,c and an arbitrary affine lattice coset of index I in integer (a,h). If the actual points in the scaled A×H box have rank-two differences, the underlying scaled lattice has both successive minima bounded, and its total points in the anchored box number O(1+AH/I). If actual points are collinear, take their primitive integer direction (u,v) with |u|<<A. Multiple points with u!=0 give the integer invariant J=u h-v a. Since actual a|h bc-s, all these a divide bc J-u s. This fixed integer is nonzero: otherwise bc|u since gcd(bc,s)=1, contradicting 0<|u|<<A<<bc. It has polynomial height, so divisor-many a occur, each determining h on the line. If u=0, a is fixed and hQ=s+a mod a^2 s has at most one h in its interval, because gcd(Q,a^2s)=1 by pairwise coprimality of a,b,c and H<<a^2s. Singleton points also satisfy the bound. Thus in all cases the number of *actual* tuples on this coset is

    X^eps (1+AH/I).                                  (4)

Each (a,h) gives k,m uniquely as before. The unqualified affine primitive point count would not in general be true; (4) uses the actual equations in the collinear case.

### Second affine coset and total product

Split each primal r_i between U,V. Their overlap divides g and L_i, hence divides |lambda_i+mu_i| (because every divisor of c−b is coprime to b). Include g0 in both edge moduli and take the two least common multiples d_U|U,d_V|V. Pairwise coprime assignment across distinct witnesses ensures lcm(d_U,d_V)>=W_P/C_family for a fixed coefficient constant C_family. The two edge congruences a+b^2 h=0 mod s d_U, a+c^2 h=0 mod s d_V are compatible: gcd(d_U,d_V)|g|c−b. CRT combines them as a+B0 h=0 mod L_P, where L_P=s lcm(d_U,d_V)>=s W_P/C_family, for an integer B0. With no primal witnesses this is just the baseline modulus s.

Include the affine condition h b=2 mod G0. Since b is a unit mod G0 and G0 is coprime to both s and all assigned primal witnesses, the resulting coset has index L_P G0 exactly. Finally impose all dual homogeneous congruences eta_j a+zeta_j h=0 mod d_j. Their individual indices are d_j and their moduli mutually coprime, so the difference lattice of any surviving coset has index at least

    lcm(L_P G0,R_D)=L_P G0 R_D/q >= s W/(C_family q).

The equality uses gcd(L_P,R_D)=gcd(s,R_D)=q, from disjoint assigned witness parts. Estimate (4) now gives the second count X^eps(1+AH q/(s W)). No division by a common gcd in a translated lattice is required.

There are O(W) dyadic witness choices and only divisor-many splits, q choices and root choices (the families are fixed). Multiplying (3) by the second bound and W gives

    W + B W/M_b + C W/M_c + BC/q
      + AH q/C + ABH q/(C M_b)+AH q/M_c+ABH/W
    << BC + C W + AH + ABH/W,

using M_b,M_c>=q, q<=O(C). Thus the same mixed dyadic count holds uniformly for the pairwise-coprime witness assignment. The bound is intentionally loose in W for the first affine lattice, but enough below T^7.

### Subset crossing and no independence assumption

Every full individual component is already power-sparse if it exceeds T^{3+delta0} for a fixed delta0>0, by C3-81/87, the fixed primal-form theorem, and the single dual theorem above. For G this also follows immediately from the same argument with W=G0 alone: primal gap index G0, no dual roots, second index sG0, hence the stronger BC+ABH/G0 when assigning the first homogeneous primitive count (rank-one line through origin has at most two primitive pairs). Alternatively the displayed mixed bound suffices since G0<=C.

Let delta'=min(delta,1/4), delta0=delta'/2. Delete these finitely many individually large full components, a finite union of strictly power-sparse sectors. If W_full>=T^{3+delta'}, the coprime maximum prime-power assignment has product W_full and each witness is <=T^{3+delta0}. Select a subset accumulating until it crosses the lower threshold T^{3+delta'}. The resulting W obeys

    T^{3+delta'} <= W <= T^{6+delta'+delta0} < T^7.

At the wing the bound BC+C W+AH+ABH/W is strictly below T^12: in particular C W<=T^{11+delta'+delta0}<T^12 and the last term <=T^{12-delta'}. Strictness survives dyadic factors and gives the neighborhood conclusion. The assignment is only of max prime powers, not of the whole possibly overlapping product, and the proof never multiplies correlated congruence densities.

All stated strict sector savings persist in a sufficiently small neighborhood of the critical exponent box by their strict finite inequalities and the fixed parameter gaps. Root, Iteration and Final-Lean have independently checked the single-form, finite-family, dynamic union, and prime-power residue-extension algebra; English/Paper independently checked the dual single/family proof. The mixed least-common-multiple extension with G and its actual affine point bound was independently audited by Iteration, Final-Lean and root. These estimates do not claim a count for all remaining tuples or an improved global C3 exponent.

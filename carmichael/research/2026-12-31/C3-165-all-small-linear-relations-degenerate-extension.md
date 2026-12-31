# Completing the small-linear-relation sector on the adjacent endpoint ray: degenerate d and e

Status: extension of the independently audited arbitrary small linear relation theorem. Two independent mathematical AI audits returned full PASS, and the root reviewer checked the algebra, reductions, and margins; external human review pending. This removes its two nonzero-invariant restrictions only on the specified near-balanced endpoint ray after elementary sparse-sector deletions. **No generic small-relation covering theorem is asserted.**

## 1. Precise union and margins

Write X=T^21 and take fixed 0<delta<=1/100. On the adjacent endpoint box
    A=T^(3-delta), B,C~T^3, M=T^(4+delta/3), K=T^(1+4delta/3)
use the unconditional common integral reduced lattice chart (C3-153/C3-155). Retain notation S,H,u,w,Q,Delta=3m^2+4k,D=m^2+k from the small-linear-relation note; all actual tuples satisfy its balanced norm widths and pairing/recovery identities. Thus m~M, 0<k<<K<m and D is nonsquare for T large.

Put
    L=T^(delta/10), G0=T^(delta/2),
    F0=T^(1+2delta/3+1/20).
We count tuples for which at least one reduced chart admits a primitive nonzero integral relation
    ell dot (r,C0,m,B0)=0, ||ell||<=L,
without assuming d=ell1 ell2-ell4^2 and e=d+ell3^2 nonzero. Also the low-minimum sector and the two explicitly pruned sparse sectors below are counted independently. On this union the count is O_epsilon(T^(7-c delta+epsilon)), for example any fixed c<1/15 after allowing harmless logarithms and sufficiently small epsilon.

Indeed C3-161 already bounds all r<=T^(16/5) by
    K(ABC)^(3/4)(T^(16/5)/M)^(5/4)=T^(27/4+delta/6)
up to T^epsilon. This is a strict local endpoint count well inside its general cutoff R<=M A^(4/5)(ABC)^(-1/3)=T^(17/5-2delta/15). Hence we may restrict the new degenerate arguments to dyadic R~r>=T^(16/5) and R<=O(M). The earlier small-linear-relation proof with d,e!=0 gives MK L^4+MA L^5, whose larger endpoint-sensitive term is T^(7-delta/6). We handle d=0 and e=0 below.

## 2. Two elementary sparse deletions

(A) Large gcd(m,k). If g=gcd(m,k), the complete equation gives g|a+b+c=a+s, and g|k. For fixed a,s,k, the positive Q=bc+a(b+c) divides (1+a^2 k)s+a, so divisor-many Q, at most two b,c per Q, then h and m uniquely. Summing over all possible g>=G0 up to O(K), k multiples of g, and s~B satisfying s=-a mod g, gives
    N_g <<_epsilon T^epsilon A sum_{g>=G0} (K/g)(B/g)
         <<_epsilon T^epsilon MB/G0
         = T^(7-delta/6+epsilon).
The interval length B dominates K, so the additive one in the s count is harmless. This is a bound for the actual large-gcd sector; double-counting divisors g only enlarges it. Retain G=gcd(m,k)<G0.

(B) Large squarepart of D=m^2+k, not Delta. Let f_D be the positive squarepart root of D, so D/f_D^2 squarefree. The same elementary root/Pell method as in C3-146 (which there treated Delta) proves
    N(f_D>=F0) <<_epsilon T^epsilon (M^2/F0+M^(5/3)).
Here is the proof for D. For f~F<=O(M), f^2|m^2+k gives m^2=-k mod f^2. At p^j||f, if v_p(k)>=2j the roots number p^j; otherwise v_p(k) must equal 2t<2j to have roots, and their number is <=4 p^t (at most two unit roots at odd p, four at p=2, with p^t lifts). Thus by CRT the number of roots modulo f^2 is <=f^epsilon sqrt(gcd(f^2,k)). Averaging over 1<=k<<K,
    sum_k sqrt(gcd(f^2,k))
      <= sum_{d|f^2} sqrt(d) floor(O(K)/d)
      <<_epsilon K f^epsilon.
There are O(1+M/f^2) m per root. For each a,m,k, use the exact factorization
    (hb-am-1)(hc-am-1)=(am+1)^2+ah
to recover divisor-many b,c (h=ak-m>0). Multiplying A choices of a and summing f~F therefore gives T^epsilon(M^2/F+M F).

For large F write D=f^2 d0 with d0<=O(M^2/F^2). For fixed k,d0, m^2-d0 f^2=-k has divisor-many integer solutions of polynomial height by difference of squares if d0 is square, otherwise by the uniform quadratic norm and unit count (Section 2 of the general relation note). Sum k,d0 and A divisor completions to get T^epsilon M^3/F^2. For F<=M^(2/3) use the former bound, otherwise the latter, and sum dyadic ranges. This proves the displayed total bound for f_D>=F0, even without any fundamental discriminant hypothesis. At our F0 it is
    <<_epsilon T^epsilon (T^(7-1/20)+T^(20/3+5delta/9)),
strictly below T^7. Retain f_D<F0.

These two pruning arguments use actual equations, not randomness, and can be performed before counting relations. Neither relies on a corresponding squarepart result for Delta.

## 3. The d=0 relation sector: fixing a norm multiple of m

The relation now has ell1 ell2=ell4^2. For a nonzero triple (ell1,ell2,ell4) there are integers g!=0 and coprime p,q such that
    (ell1,ell2,ell4)=g(p^2,q^2,pq)
(including one of p,q=0). To see this, remove the signed gcd of the three coordinates. The remaining first two entries are nonnegative coprime integers with square product, hence squares; signs can be put in p,q. If that triple were zero, the relation would force ell3 m=0, hence ell=0. Thus the parametrization applies, and
    g Q(p,q)=-ell3 m.
Positive definiteness implies ell3!=0. In particular e=ell3^2>0; the other degenerate case never occurs simultaneously. Counting p,q with p^2+q^2<=O(L), then |g|<<L/(p^2+q^2) and |ell3|<=L, gives O(L^2 log(2L)) possible ell (dropping coprimality only enlarges this bound).

Fix m,k,ell. The primitive vector v=(p,q) has fixed positive integer norm
    r'=Q(v)=-ell3 m/g.
Extend v to any unimodular integral basis of Z^2. The transformed form has leading coefficient r', and cross coefficient B'. By shifting the companion by an integer multiple of v, reduce B' to [-r',r']; always
    B'^2=-Delta mod 4r',
    C'=(B'^2+Delta)/(4r').
The prime-power square-root bound used above gives at most X^epsilon sqrt(gcd(4r',Delta)) choices of B' in this interval. Since r' divides |ell3|m,
    gcd(4r',Delta) <= 4|ell3| gcd(m,Delta)
        <=16 L gcd(m,k) <=16 L G0.
Thus there are O_epsilon(T^epsilon sqrt(L G0)) transformed forms, each defining an integral equivalence class. There are O(1) reduced forms in each class even with boundary conventions: in a reduced positive form the leading coefficient is a shortest nonzero vector norm (check |y|>=2 from completing the square and |y|=1 from |B|<=r<=C). A Euclidean rank-two lattice has at most six shortest vectors, since their angles are >=60 degrees. For each fixed shortest vector, integral basis companions of a given orientation differ by its multiples; the reduced cross-coefficient interval has length 2r and the step is 2r, so at most two choices. Include both orientations if desired. Thus at most a universal constant of reduced bases per class, without requiring a bound for the shear parameter used to reduce B'.

For each resulting reduced form we may use unchanged the quotient projection and rank-one arguments of the general relation note: they only need e!=0 and the nonsquare -De condition (here e>0, so automatic), not d!=0. Use the independently audited dyadic width variant, which bounds vector pairs per form by T^epsilon(1+A^2 L/M). Summing ell,m,k and the form factor gives
    N_(d=0) <<_epsilon T^epsilon sqrt(L G0) (MK L^2+MA L^3).
At L=T^(delta/10), G0=T^(delta/2), the larger endpoint-sensitive exponent is
    7-2delta/3+3delta/10+3delta/10 = 7-delta/15,
and the other exponent is 5+13delta/6 <7. This proves the desired restricted saving for all d=0 relations.

## 4. The e=0 relation sector: isotropic quotient direction

Now e=0. The case d=0 was shown incompatible with this. Thus d!=0, and the original form-fixing affine conic argument applies, with divisor-many forms for fixed m,k,ell (the tangent equality impossible since L^2 K<<m^2). Retain f_D<F0 and R~r>=T^(16/5).

Use the quotient notation of the general relation note:
    V=(2u1w1,2u2w2,-det(u,w),cross),
    R(V)=(1/2)[[V1,V4-V3],[V4+V3,V2]],
    det R(V)=0, tr(H^T R(V))=1.
The integer relation ell lies in the pairing kernel and satisfies det R(ell)=e/4=0. The same orthogonal projection along ell has quotient covolume ~M^2/(R||ell||) and rank-two hull area O(MA^2/R), hence O(1+A^2 L/M) projected points in rank two.

The fibers V=V0+t ell now have determinant polynomial linear or constant. If identically zero, this entire affine matrix line has determinant zero. As in the earlier note, its nonzero matrices share a row or column direction (mixed determinant of two rank-one points), fixing one original primitive vector up to sign. The pairing line for the other has step >=Q(u)/||u||>>sqrt(MAR), while its diameter is O(sqrt(MA/R)); the ratio is >>R>=1, so O(1) possibilities. Otherwise there is at most one determinant-zero preimage, with divisor-many vector lifts. Thus the rank-two and rank-zero cases are harmless even though e=0.

In rank one, lift the projected affine line to
    V=V0+t W+j ell, t,j integers,
exactly as in the earlier note (W in the integer pairing kernel, independent of ell, polynomial-height). In trace-zero coordinates T=H^T R(V), the homogeneous quadratic restriction may be nondegenerate, in which case the earlier binary norm count and split-line treatment apply directly; no exceptional square condition is needed to actually check a fixed restriction. It remains to treat a degenerate restriction.

## 5. Rank-one lifted plane with degenerate determinant: exact arithmetic

The nonzero rational rank-one R(ell) can be written as a nonzero rational scalar times a0 b0^T for primitive integral nonzero a0,b0 (take integer matrix 2R(ell), remove primitive column then row content). These vectors have polynomial height. The pairing-kernel condition gives a0^T H b0=0. Therefore, with J as above,
    H^T a0=lambda J b0, H b0=mu J a0
for nonzero integers lambda,mu: each right direction is primitive and spans the integral orthogonal line. The identity H J H^T=D J gives
    lambda mu=-D.
Thus gcd(lambda,mu)<=f_D.

The trace-zero matrix H^T R(ell) is a nonzero nilpotent with image and kernel in the primitive direction z=J b0. Choose an integral unimodular basis P with first column z. Conjugation P^(-1)(H^T R(ell))P puts it in strictly upper triangular form, and all actual conjugated matrices
    T'(V)=P^(-1)H^T R(V)P
are integral of trace one and rank one. Since det(H^T R(ell))=0, degeneracy of the homogeneous binary determinant restriction on span{ell,W} is exactly orthogonality of these two trace-zero matrices in the determinant polar form (a binary form with one null direction is degenerate precisely when the mixed term is zero). In these conjugated coordinates the mixed condition says the lower-left entry of W's matrix vanishes, using the polar formula -tr(TU)/2 for trace-zero matrices. Consequently the lower-left entry rho of T'(V) is a constant integer throughout the affine two-plane.

If rho=0, T'(V) is upper triangular of trace one, so determinant zero requires its upper-left entry to be 0 or 1. This entry varies nontrivially with t: W is trace-zero upper triangular and independent of the strictly upper triangular ell, so its diagonal cannot vanish. There are at most two t, each giving an affine determinant-zero fiber along ell; the fixed-direction argument in Section 4 gives O(1) original vector pairs.

Suppose rho!=0. Write the actual matrix as
    T'(V)=alpha beta^T, alpha=P^(-1)H^T u, beta=P^T w,
with integer vectors alpha,beta. Then alpha2 beta1=rho, so divisor-many choices of the fixed nonzero integer pair (alpha2,beta1). Since P's first column is J b0 and det P=1, its inverse's second row is b0^T. Thus fixing the pair imposes the two linear equations
    u^T H b0=alpha2, (J b0)^T w=beta1.
Given a viable anchor u0,w0 for that pair, all its integral vectors have
    u=u0+t1 a0, w=w0+t2 b0, t1,t2 integers.
The pairing equation becomes
    t1 lambda beta1+t2 alpha2=0.
We need a precise gcd bound here. Extend a0,b0 separately to unimodular bases (a0,a1),(b0,b1), and write the anchor coordinates as u0=x0 a0+p0 a1, w0=y0 b0+q0 b1. In these bases the pairing matrix is
    [[0,-lambda],[-mu,nu]]
with nu integer and
    1=-lambda x0 q0-mu p0 y0+nu p0 q0.
Moreover beta1=-q0 and alpha2=-mu p0. For every prime dividing both lambda beta1 and alpha2, the first two displayed pairing terms vanish modulo that prime, so nu p0 q0 is a unit. Thus p0 and q0 are units at that prime. Its valuation in gcd(lambda beta1,alpha2) is exactly min(v_p(lambda),v_p(mu)). Therefore
    g1=gcd(lambda beta1,alpha2) divides gcd(lambda,mu) and is <=f_D.
No coprimality assumption on D, or on a0 and b0 beyond primitive directions, is used.

The solutions for t1,t2 of the homogeneous pair relation vary with step t2=+/-lambda beta1/g1. Since beta1!=0, their corresponding step in w has length at least
    |lambda| ||b0||/g1 = ||H^T a0||/g1
       >= Q(a0)/(||a0|| f_D) >= r||a0||/(2f_D) >> R/f_D.
The available w-diameter is O(sqrt(MA/R)); their ratio is
    >> R^(3/2)/(f_D sqrt(MA))
    >> T^(24/5-(1+2delta/3+1/20)-(7-2delta/3)/2)
    = T^(1/4-delta/3),
which tends to infinity on the stated ray. Thus at most O(1) viable anchors per divisor pair (indeed at most one for large T up to harmless endpoint constants). This handles the degenerate affine two-plane with rho!=0. The actual R(V) is recovered from u,w; no extra factor-count is needed.

All rank cases for e=0 therefore have the same bound T^epsilon(1+A^2 L/M) per fixed form as before. Summing all ell (even the wasteful O(L^4)), m,k and divisor-many forms gives T^epsilon(MK L^4+MA L^5), strict as in Section 1. This proof crucially uses the sparse D-squarepart deletion and high-R range; without them the long line step is not established.

## 6. Scope and conclusion

Combining Sections 1–5 with the two-nonzero-invariant theorem proves the same restricted endpoint objective for every primitive small linear relation on the adjacent ray, together with all tuples in the two sparse sectors and low-R cutoff. For fixed delta in (0,1/100], the displayed margins are at least delta/15 before T^epsilon losses (the other fixed margins are much larger). We may choose epsilon accordingly. The theorem does not assert the existence of such a small relation on every actual tuple, and it therefore gives no new global exponent. The generic region with reduced minimum above the known cutoff, D squarepart and gcd small, and no primitive relation with norm <=T^(delta/10), remains entirely open.

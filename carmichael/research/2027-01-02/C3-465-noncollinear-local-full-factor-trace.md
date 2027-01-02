# Exact noncollinear local k3 trace with both actual factor equations

January 2, 2027. Candidate local structural theorem, requested independent audit. Start from the actual primitive normal in the reviewed noncollinear-content-height note. This is an exact finite-field completion of the full row equations AND q=bc,s=b+c, at good primes. It does not itself provide a global short-k interval estimate or a new endpoint.

## 1. Integer skeleton and two-variable hyperbola

Use a_i distinct positive, actual b,c>a_i, q=bc,s=b+c, and full rows
 a_i=q h_i−s n_i,   n_i+a_i h_i=a_i² k_i+1.
Set r=(t_23,−t_13,t_12)/g primitive signed normal, so r·a=r·h=r·n=0, and let t=t_12=g r_3≠0. Fix a_i,r,g,k_1,k_2, with r·a=0 (as on the actual skeleton). Write S_i=a_i² k_i+1 and
 d=a_1−a_2, P=r_1(a_1−a_3), P'=r_2(a_2−a_3).
Then the third k_i is the local frequency variable. Put
 U=d h_1−S_1, V=d h_2+S_2, C=d t−S_1 S_2.
The actual determinant t=h_1 n_2−h_2 n_1 gives exactly
 UV=C.                                                        (1)
Indeed n_i=S_i−a_i h_i. Also r·h=r·n=0 gives
 P h_1+P' h_2=Σ_i r_i S_i,
and hence
 P U+P' V=W(k_3):=d Σ_i r_i S_i−P S_1+P'S_2.                  (2)
The coefficient of k_3 in W is J=d r_3 a_3²≠0. On a skeleton coming from an actual pair, U=−(n_1+a_2 h_1)<0, V=n_2+a_1 h_2>0, so C<0.

Fix an odd prime p not dividing
 B_bad=2 a_1 a_2 a_3 r_1 r_2 r_3 g d (a_1−a_3)(a_2−a_3) C F_0,
where F_0 is defined below and this product is nonzero for actual ordered skeletons. Work over F_p. Every U∈F_p^× uniquely gives V=C/U, k_3 via (2), then h_1=(U+S_1)/d, h_2=(V−S_2)/d, h_3=−(r_1h_1+r_2h_2)/r_3, and n_i=S_i−a_i h_i. These satisfy the stated normal and determinant constraints, and all full row equations once q,s are defined as below. Conversely any such local solution gives exactly one U (with k_3 not fixed), because C is a unit. This is a bijection; no positivity or archimedean interval claim is made about its completion.

## 2. Actual factor relation gives a quartic character

The first two independent rows determine q,s:
 s=(a_1h_2−a_2h_1)/t,
 q=(a_1n_2−a_2n_1)/t.
With V=C/U these become
 s=[a_1 V−a_2 U−a_1 S_2−a_2 S_1]/(d t),
 q=[a_1a_2(U−V)+a_1² S_2+a_2² S_1]/(d t).                  (3)
The third relation a_3=q h_3−s n_3 follows by r·a=0 and r_3 unit. Since a_i units, m_i=(n_i−1)/a_i are uniquely determined local values and h_i=a_i k_i−m_i. Now impose BOTH q=bc and s=b+c. The number of ordered local (b,c) is exactly 1+χ(s²−4q), where χ is the quadratic character extended by χ(0)=0. The denominator (dt U)² is a unit square. Put A=a_1, B=a_2, L_0=d t, D=A S_2+B S_1, E_0=A² S_2+B² S_1. Then this number equals 1+χ(F(U)), where
 F(U)=[A C−B U²−D U]²
      −4 L_0 U [A B(U²−C)+E_0 U].                           (4)
This is the exact factor relation, not a replacement of q and s by independent local variables. The condition (b,c) both zero is impossible because a_i units and a_i=q h_i−s n_i; thus local coprimality with one another at p is automatic. Actual pairwise coprimality with a_i is automatic since a_i units. Ordered b,c may coincide mod p; actual strict order is an archimedean restriction not imposed here.

## 3. Generic nonsquare, with explicit nonzero exceptional integer

Define F_0=D−L_0(A+B). At a good prime assume p∤F_0. Then F is not a square over the algebraic closure of F_p. To see, its leading coefficient B² and constant coefficient A² C² are both nonzero squares, so a hypothetical square can be written G(U)^2 with
 G(U)=−B U²+v U+ε A C,   ε=±1
after possibly changing sign. Write L(U)=−B U²−D U+A C. The identity
 (L−G)(L+G)=4 L_0 U[A B(U²−C)+E_0 U]
forces v=2L_0 A−D by the U³ coefficient, regardless of ε. If ε=+1, the U coefficient gives −4L_0 A² C=−4L_0 A B C, impossible since A−B=d is a unit. If ε=−1, the U coefficient gives v−D=−2L_0 B. Combining with v=2L_0 A−D forces D=L_0(A+B), contrary to p∤F_0. Hence no square, including constant times square over the algebraic closure.

For actual ordered a_i,b,c the integer F_0 is strictly positive. If L_0≤0 immediate. For A<B and t<0 (the only L_0>0 case), use q t=A n_2−B n_1 and q=bc>B² to get
 (A+B)L_0=(B²−A²)(B n_1−A n_2)/q < B n_1.
Thus F_0>A S_2+B(S_1−n_1)>0. The case B<A follows by interchanging the first two rows. This establishes the excluded product B_bad is an explicit nonzero integer of polynomial height on the actual boxes. We have not claimed cancellation at its prime divisors.

## 4. Exact complete k3 trace and square-root bound

Let C_p(k_3) count local (h_i,n_i,m_i,b,c,q,s) for the fixed skeleton above, satisfying every stated row, normal, determinant and factor equation. Then for every additive character frequency ν mod p, exact bijection gives
 Σ_{k_3 mod p} C_p(k_3) e_p(ν k_3)
  = e_p(−ν W(0)/J) Σ_{U∈F_p^×}
        [1+χ(F(U))] e_p((ν/J)(P U+P'C/U)).                 (5)
Here all quotients in phase are field inverses. At ν=0 the right side is p−1+O(sqrt p) by the Weil quadratic-character sum bound for nonsquare quartic F (omitting U=0 costs O(1)). At every ν≠0 it is O(sqrt p), uniformly in all good skeleton data, by the classical Kloosterman bound for the 1-term and the standard bounded-degree mixed multiplicative/additive rational Weil bound for the χ(F) term. Indeed both additive coefficients are units, so the rational function has simple poles at 0 and infinity and is not an Artin–Schreier difference plus constant; the multiplicative polynomial is not a square. All degrees and numbers of poles/zeros are fixed. This can equivalently be read via the quadratic curve Y²=F(U) and the nontrivial additive trace on that curve. The theorem applies over odd good primes; no claim here about arbitrary composite/prime-power bad moduli.

The local count is not the global actual triple count: k_3 is completed modulo p; q,s,b,c are completed modulo p and may vary with U. The integer identity UV=C already gives divisor-many branches for a fixed full skeleton. The potential use of (5) is as an actual finite-field signed kernel when averaging skeleton variables or completing coupled moduli; an isolated completion of the short k_3 dyad gives only standard square-root-scale error and need not improve its trivial count. At present no transfer is proved to the generic actual factorial-triple target or to a full anchor modulus, especially for p large compared with K² or dividing B_bad. No endpoint claim.

Independent internal mathematical audit completed.

Independent internal FULL PASS (Review): exact finite-field bijection including factor relation, quartic nonsquare coefficient test and actual F_0 positivity, good-prime Kloosterman/mixed-character bounds. No short interval/global transfer.


No human peer review or complete global endpoint result.
# Dot-C3-08 — Full-Korselt affine-lattice proof of 9/26

2026-12-30, Round 2. **New elementary unconditional proof candidate, independently audited in this development.** Origin: Dot's independent geometric/arithmetic subagent developed the affine-lattice and anisotropic second successive minimum argument; root independently checked the proof, concentration bounds, exceptions, exact exponents and prior strip lemma. Not a claim of external peer review or priority. This improves the Antigravity 8/23 bound if the proof below passes further review. The result is for the full integer Korselt equation, hence for 3-Carmichael numbers; it does not prove a third moment upper bound for the relaxed set.

## Theorem

Let \(C_3(X)\) count Carmichael integers at most X with exactly three prime factors. For every \(\varepsilon>0\),
\[
\boxed{C_3(X)\ll_\varepsilon X^{9/26+\varepsilon}.}
\]

Use the full equation from Heath-Brown and Antigravity:
\(1\le a<b<c\), pairwise coprime, \(m,k>0\),
\[
m(ab+ac+bc)+a+b+c=abck,\qquad
a\sim A,\ b\sim B,\ c\sim C,\ m\sim M,\quad A\le B\le C,\ ACM^3B\le X.
\]
We cover dyadic boxes with \(O(\log^4 X)\) choices. (As usual factors am+1 imply the product bound.) All counts below are for the full equation unless relaxed explicitly. Write \(q=bc,\ s=b+c,\ h=ak-m,\ t=a^2k+1\). Then
\[
h q=(am+1)s+a,\qquad h(q+as)=ts+a,\qquad
s\mid h b^2+a,\qquad
h(q+as)\equiv s+a\pmod{a^2}.
\]
The third identity follows from q≡−b² mod s and the first, and no primality is used once the full equation is given. Throughout concentrated boxes \(0<h\ll H=AM/B\) and \(k\ll M/A\).

## 1. Localize only the previously difficult branch

From C3-03 and its corrected real-vs-relaxed formulation:
\[
N\ll X^\varepsilon\min(BM,M^2A/B,\ Q+A^2M^{2/3}+AM^{2/3}Q^{1/3}),\quad Q=BC
\]
when M<Q; when M≥Q, N≪AM≤X^{1/3}. Bound the sum branches separately in the min. The Q branch is at most X^{1/3}; the A M^{2/3} Q^{1/3} branch at most X^{9/26}, by the exact geometric means in C3-03. Thus only boxes with
\[
z=\min(\beta+\mu,2\mu+\alpha-\beta,2\alpha+2\mu/3)>9/26
\]
need new work, where \(\alpha=\log_X A,\beta=\log_X B,\gamma=\log_X C,\mu=\log_X M\). In these boxes \(z\le8/23\). Define \(\delta=8/23-z<1/598\). The nonnegative slacks \(v=1-\alpha-\beta-\gamma-3\mu,\ d=\gamma-\beta,\ s_1=\beta+\mu-z,\ s_2=2\mu+\alpha-\beta-z,\ s_3=2\alpha+2\mu/3-z\) obey the exact budget
\[
\delta=(8v+8d+18s_1+2s_2+3s_3)/23.
\]
Solving the three equations for \(\alpha,\beta,\mu\) and using this budget (C3-04) gives the following closed ranges, with the endpoints at δ=1/598:
\[
\frac{11}{104}\le\alpha\le\frac3{26},\quad
\frac{15}{104}\le\beta\le\frac2{13},\quad
\frac{15}{104}\le\gamma\le\frac5{32},\quad
\frac5{26}\le\mu\le\frac{21}{104}.
\tag{1}
\]

## 2. The affine lattice in each residue cell

Fix a, residues \(v,w\pmod a\) of b,c (both units). Write \(b=v+a i,\ c=w+a j,\ h=u+a n\), where u∈[0,a) is the unique class \(u\equiv v^{-1}+w^{-1}\pmod a\). Modulo a² the last congruence above is exactly an affine congruence
\[
 n+\overline v^{\,2}i+\overline w^{\,2}j\equiv c_0\pmod a.
\tag{2}
\]
Indeed expand \((u+an)[(v+ai)(w+aj)+a(v+w+a(i+j))]\equiv v+w+a(i+j)+a\) mod a²; divide by a after subtracting the constant, and multiply by (vw)^{-1} mod a. Coefficients of i,j are respectively −v^{-2},−w^{-2} on the right before transferring to the left. Thus the possible (i,j,n) are contained in one translate of the determinant-a lattice
\[
\Lambda_{a,v,w}=\{(I,K,N)\in\mathbb Z^3:N+\bar v^2 I+\bar w^2K\equiv0\bmod a\}.
\]

Normalize coordinates by the fixed box widths
\[
U=B/A,\quad V=C/A,\quad W=M/B=H/A,\quad P=UVW=CM/A^2,\quad r_0=(A/P)^{1/3}.
\]
The scaled lattice has Euclidean covolume a/P, and each affine box is contained in a translate of a ball of absolute constant radius. By (1), the logarithms of U,V,W all lie in [3/104,3/52]. For each pair of widths \(U_i,U_j\) (third width \(U_\ell\)), 
\[
\log_X(r_0^2 U_iU_j)=\tfrac23\alpha+
\tfrac13(\log_X U_i+\log_X U_j-2\log_X U_\ell)
\le \alpha-5/312.
\tag{3}
\]
Therefore for sufficiently large X any two integer directions of scaled length ≤r0 have **every** two-by-two minor of absolute size <a (even allowing fixed absolute constants).

Let \(\lambda_1\le\lambda_2\le\lambda_3\) be the Euclidean successive minima in this scaled lattice. Minkowski's first theorem (or the usual volume argument) gives \(\lambda_1\ll r_0\). By Hadamard applied to three independent vectors of successive minimum lengths, \(\lambda_1\lambda_2\lambda_3\gg a/P\).

## 3. Average second minimum: the key saving

For \(0<r\le r_0\), count cells (a,v,w) with \(\lambda_2\le r\). Choose two independent integer directions (I,K,N),(I',K',N') of scaled length ≤r. Let \(\Delta=IK'-KI'\). Then \(\Delta\ne0\): if zero, eliminate the coefficients in (2) to deduce the other two minors are multiples of a; by (3) they must vanish, contradicting independence. Moreover if any of rU,rV,rW<1, no such pair exists. For either of the first two coordinates this follows from \(\Delta\ne0\). For the last it follows because N=N'=0 means the matrix of first two coordinates times the vector of unit coefficients is zero modulo a; multiply by its adjugate and use (3) to force \(\Delta=0\).

Otherwise use Smith normal form of the two-by-two matrix of (I,K),(I',K'), whose invariant factors are \(e_1=\gcd(I,K,I',K')>0,\ e_2=|\Delta|/e_1\). For a fixed direction pair, the number of coefficient tuples \((x,y)\pmod a\) solving the two affine linear equations with right sides −N,−N' is at most \((e_1,a)(e_2,a)\) (zero if inconsistent). For each admissible unit coefficient tuple x,y, the possible unit residues v,w such that v^{-2}=x,w^{-2}=y are at most \(O(4^{\omega(a)})=X^{o(1)}\), by the elementary prime-power square-root counts.

Summing over \(a\sim A\) by the identity gcd(e,a)=Σ_{d|e,d|a} φ(d),
\[
\sum_{a\sim A}(e_1,a)(e_2,a)\le
O\left(A\sum_{d_1\mid e_1,d_2\mid e_2}\frac{\varphi(d_1)\varphi(d_2)}{\operatorname{lcm}(d_1,d_2)}\right)
\ll_\varepsilon X^\varepsilon A e_1.
\]
Here \(\mathrm{lcm}(d_1,d_2)\le|\Delta|<A\) up to the harmless dyadic constants from (3). Also \(\varphi(d_1)\varphi(d_2)/\mathrm{lcm}(d_1,d_2)\le\gcd(d_1,d_2)\le e_1\). The divisor-function bound applies to polynomially bounded integers. The number of direction choices, weighted by e_1, is at most
\[
\sum_{\substack{|I|,|I'|\le rU\\|K|,|K'|\le rV\\\Delta\ne0}} e_1
\ll (rU)^2(rV)^2.
\]
To see this, write e_1 as sum of φ(g) over common divisors, note both columns are nonzero so g≤min(rU,rV), and sum the bound \(O((rU/g)^2(rV/g)^2)\) over g, using Σg^{-3}<∞. The two last coordinates N,N' contribute \(O((rW)^2)\). Consequently
\[
\#\{(a,v,w):\lambda_2\le r\}
\ll_\varepsilon X^\varepsilon A r^6 P^2.
\tag{4}
\]
There are O(A³) cells total. Split at r0 and sum dyadically below r0 with (4); it is a convergent geometric sum of powers r^5. Above r0, bound each reciprocal by 1/r0. This proves
\[
\sum_{a,v,w} \lambda_2^{-1}\ll_\varepsilon X^\varepsilon A^3/r_0 .
\tag{5}
\]
In fact \(A P^2r_0^5=A^3/r_0\). This average, rather than an unproved uniform distribution assumption, is the new ingredient.

## 4. Number of parallel lines

In each cell choose a scaled Euclidean shortest nonzero vector \(d\), with integer coordinates before scaling (I,K,N); it is primitive in the lattice. Project the affine lattice orthogonally perpendicular to d. The projected lattice has rank two, and its first and second minima are \(\gg\lambda_2,\lambda_3\), respectively: lift each projected vector and subtract the nearest integer multiple of d, bounding the lift length by \((\|\pi v\|^2+\lambda_1^2/4)^{1/2}\); independent projected vectors lift to vectors independent together with d. This also proves the projection lattice is discrete (or use a basis extending primitive d). In rank two the number of points in any fixed-radius translated ball is \(O((1+\lambda_2^{-1})(1+\lambda_3^{-1}))\): project again along a shortest rank-two vector and count separated lines and points on each line. We obtain \(O(1+\lambda_2^{-1}+\lambda_1 P/a)\) lines parallel to d intersecting the affine box.

Using (5), \(\lambda_1\ll r_0\), and \(a\sim A\), the TOTAL number of lines across all cells is at most
\[
\begin{aligned}
X^\varepsilon [A^3+A^3/r_0+A^3r_0P/A]
&\ll X^\varepsilon [A^3+A^3(P/A)^{2/3}]\\
&=X^\varepsilon[A^3+A(CM)^{2/3}].
\end{aligned}
\tag{6}
\]
The middle power is absorbed because \(y^{1/3}\le1+y^{2/3}\). It remains to bound actual points residing on these lines; simply counting lattice points by volume would not suffice.

## 5. Regular and exceptional lines: divisor and CRT estimates

Actual lattice points on a chosen line are of form
\((b,c,h)=(b_0,c_0,h_0)+a\ell(I,K,N)\), integer \(\ell\) (choose any lattice point on the line as origin). Put \(D=I+K\), and \(s=b+c\).

**Case D≠0.** The integer
\[
\mathcal R=(Dh-Ns)(Db-Is)^2+aD^3
\]
is constant on the line, and \(s\mid\mathcal R\), by \(s\mid hb^2+a\). When \(\mathcal R\ne0\), \(|\mathcal R|=X^{O(1)}\); since s changes injectively along the line, the divisor bound gives \(X^\varepsilon\) actual points.

When \(\mathcal R=0\), \(V'=Db-Is\ne0\) and \((V')^2\mid aD^3\) (with absolute signs). This sector can be counted globally without a per-line bound. Fix a,k,I,D,V' as above. Then
\[
b=(Is+V')/D,\quad c=((D-I)s-V')/D,\quad
P_2(s)=D^2(q+as)
=I(D-I)s^2+[V'(D-2I)+aD^2]s-(V')^2.
\]
At actual points P_2(s)>0, and \(P_2(s)\mid D^2(ts+a)\), with \(t=a^2k+1>0\). P_2 is nonconstant because its constant term is negative and it is positive somewhere. At real \(s=-a/t\) we have \(bc\le s^2/4\), hence \(P_2(-a/t)/D^2\le a^2/(4t^2)-a^2/t<0\). The nonzero integer resultant \(D^4t^2 P_2(-a/t)\) is divisible by P_2(s) at each solution (substitute \(D^2ts\equiv-D^2a\bmod P_2(s)\)). For every positive divisor there are ≤2 values of s and the parameters are recovered. There are \(X^{o(1)}\) choices of V' since \((V')^2\mid aD^3\). On any shortest vector, \(|I|,|D|\ll r_0\max(U,V)\). Using (1), \(\log_X(r_0\max(U,V))\le3/52\). The total exceptional count is
\[
\ll_\varepsilon X^\varepsilon M(1+r_0\max(U,V))^2
\ll X^{33/104+\varepsilon}<X^{9/26+\varepsilon}.
\tag{7}
\]
Here the count of (a,k) is O(M) and no direction sign restriction is needed.

**Case D=0.** The sum s is constant. On the line actual points obey the polynomial congruence
\[
(h_0+aN\ell)(b_0+aI\ell)^2+a\equiv0\bmod s.
\]
For every prime p|s with p∤a, at least one of I,N is not divisible by p: otherwise the entire direction (I,−I,N) could be divided by p in the lattice (p invertible mod a), contradicting shortest length. If I is nonzero mod p, this polynomial is nonzero (evaluate at the unique root of b0+aIℓ), of degree ≤3. If I=0 mod p then N≠0 mod p and b0 is a unit mod p on a line containing any valid point (gcd(b,c)=1), so the polynomial is nonconstant linear. In either case ≤3 roots mod p.

Discard actual solutions where \(\gcd(a,s)>G=X^{3/100}\) or s has a square divisor >\(S_0=X^{3/100}\). The previously proved C3-02 bounds give
\[
N_{\rm gcd}\ll X^\varepsilon M^2 A/(B G),\qquad
N_{\rm square}\ll X^\varepsilon MC/S_0^{1/2}.
\]
For self-containment: gcd(a,s)=gcd(a,m)|gcd(m,h) from the full equation and gcd(a,q)=1; use divisor bound 2 by fixing (m,h), then count their common divisors ≥G via Σ M H/d². For square divisor, fix a,k,s: from h(q+as)=ts+a positive divisor choices recover b,c,m; the number of s having a square divisor >S0 is \(O(C/\sqrt{S_0})\) by summing over square roots. By (1) these exponents are ≤69/200 and 3569/10400 respectively, both <9/26.

The product of primes dividing s exactly once and not dividing a is ≥ \(s/(G S_0^{3/2})\), since the full support of repeated prime powers is bounded by (maximal square divisor)^{3/2}. Its exponent is at least 9/130 > 3/52, the maximum exponent of U,V,W. The range of ℓ on a line has length \(O(\max(U,V,W))\), since some integer direction coordinate is nonzero. Thus CRT yields at most \(3^{\omega(s)}=X^{o(1)}\) actual points on each remaining D=0 line. This accounts for every line and both exceptional sectors.

## 6. Exact final exponent

Equations (6)-(7) and the exception estimates prove in every concentrated box
\[
N\ll_\varepsilon X^\varepsilon[A^3+A(CM)^{2/3}]+X^{9/26+\varepsilon}.
\]
By (1) \(A^3\le X^{9/26}\). For the other branch combine with HB1 and HB2 using weights (17,3,6)/26:
\[
(BM)^{17/26}(M^2A/B)^{3/26}(A(CM)^{2/3})^{6/26}
=(ABCM^3)^{9/26}(B/C)^{5/26}\le X^{9/26}.
\]
Sum dyadic boxes, absorb log factors and ε losses. The non-concentrated boxes were already controlled. This proves the stated 9/26 bound conditional only on the original independently audited 8/23 *box estimates*, which have elementary proofs (not RH or a statistical heuristic).

## Verification and limitations

- Exact normalization-congruence check on all 3,284 uploaded records ≤10¹⁴ passed: 1,180 nontrivial a>1 rows and 2,104 trivial a=1. These are algebra checks only.
- Root independently recomputed exact fractions in (1), (3), (7), and the exception exponents. The previous 8/23 formal proof covers the exact modulus and finite exponent certificates, not global asymptotic theory. Future formalization should cover the new affine lattice and exact parameter arithmetic; geometric and counting arguments still require mathematical review.
- New 9/26 is exactly e_2 in Taoli's sequence; it is a new route for the **full** count, not a proof of K_2 nor a recurrence step. At the balanced e_2 scale, P/A=1 and A³ is critical; the next e_k (k>2) makes P/A<1. Then one must control occupancy of sparse affine translates rather than count all possible residue cells. No claim of 10/29 is made.
- Further independent review and priority search are necessary before public announcement or submission.

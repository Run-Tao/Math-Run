# Dot-C3-14 — Inverse-residue square sieve: unconditional candidate 58/169

2026-12-30, Round 3. User explicitly requested not to fit the proposed fraction sequence. This proof yields the successive exponents 10/29, 32/93, 11/32, and finally 58/169=0.343195...; they arise from different levels of Fourier control, not from a conjectural sequence. Independent subagents discovered the switched-modulus square sieve, two-dimensional Fourier refinement, and flat-column character-sum estimate. Root checked the arguments and all global localization inequalities by exact rational arithmetic. Additional independent reviews of the simpler and full-interval analytic variants passed. The strongest proof is an internally supported new theorem candidate, not a claim of publication priority.

\[
\boxed{C_3(X)\ll_\varepsilon X^{58/169+\varepsilon}.}
\]
Only an upper bound is claimed. No inference of infinitely many 3-Carmichael integers, a sharp lower bound, or an already-proved iteration to 1/3.

## 1. Switch the modulus and require a square

Use C3-03/08 notation. Count the actual full-integer Korselt equation, with pairwise coprime a<b<c, box A≤B≤C, M³ABC≤X. Put \(q=bc,\ s=b+c,\ h=ak-m,\ t=a^2k+1\). Then
\[
h(q+as)=ts+a,\qquad h\asymp H=AM/B,\quad 1\le k\ll K=M/A.
\]
In the concentrated boxes H,K are large and the h comparison follows from \(h=(am+1)(1/b+1/c)+a/(bc)\). Since gcd(t,a)=1, the equality forces gcd(t,h)=1. Fix h,k. It follows that
\[
s\equiv f_k(a):=-a/(1+ka^2)\pmod h,\qquad
G(a,s):=h^2s^2+4h(ah-t)s-4ah=h^2(c-b)^2>0.
\tag{1}
\]
For fixed a,h,k,s the product q is determined and there is at most one b<c; m=ak−h. Thus counting ALL unit-congruence candidates with G a nonzero square is an upper bound for the actual solutions. Use an interval J of length O(C), including [C,4C], for s. This is not a statement about prime distribution.

## 2. Complete inverse-residue estimate, including all composite h

Write h=d g j with d its full powerful support (prime powers of exponent at least 2), g the product of primes of exponent one dividing 2k, j the remaining squarefree factor. Define D_h=dg, h_good=j. For ν nonzero mod h, all complete sums of \(e_h(\nu f_k(a)+n a)\) over a mod h with denominator a unit are
\[
\ll_\varepsilon X^\varepsilon\sqrt{hD_h}\,(\nu,h_{\rm good})^{1/2}.\tag{2}
\]
For p|h_good with p∤ν the rational phase has two distinct geometric simple poles (p odd, p∤k), which cannot cancel with the linear term. It is not Artin–Schreier-degenerate; the classical Bombieri–Weil bound gives O(√p). See C. J. Moreno and O. Moreno, Exponential sums and Goppa codes I, Proc. AMS 111 (1991), 523–531, Theorem 2, https://doi.org/10.2307/2048345. Primes p|ν contribute at most p and bad prime powers at most D_h; CRT and divisor-type factors give (2). This also holds for incomplete a~A≪h with an arbitrary real linear twist \(e(\theta a)\), by completion with O(log(2h)) normalized geometric coefficient L¹. We verify A≪H in the live boxes.

Let \(\rho(h,k)=\prod_{p|h}(1-\#\{a\bmod p:1+ka^2=0\}/p)\). Counting unit denominator a in each residue class modulo L coprime to h by inclusion-exclusion over squarefree divisors gives \(\rho\, |I_A|/L+O_\varepsilon(X^\varepsilon)\): each local root count is at most two, and the sum of divisor-root errors is X^{o(1)}.

## 3. A uniform-in-s-length character correlation

Let L be a product of two distinct odd probes coprime to h. Write f(a,s)=χ_L(G(a,s)), periodically mod L in two variables, with normalized Fourier coefficients c_{v,w}. Here χ_L is the product of Legendre symbols, taking value zero at nonunits. For every prime ℓ|L, the polynomial in (1) is a quadratic in s of square unit leading coefficient h². Its discriminant is
\(16h^2[(ah-t)^2+ah]\),
a nonzero polynomial of degree at most four in a after division by 16h², since its constant term is 1. The complete quadratic character sum over s is −1 except at ≤4 exceptional a, where it is ℓ−1. Thus the complete two-variable mean is O(1/ℓ), and the sum over all a of the absolute row sums is O(ℓ). CRT gives mean O(1/L) and absolute row sums total O(L).

**Flat Fourier column lemma.** Also for every w modulo ℓ,
\[
T_a(w)=\sum_{s\bmod\ell}\chi_\ell(G(a,s))e_\ell(-ws)
\quad\text{satisfies}\quad \sum_a|T_a(w)|^2\ll\ell^2 .
\]
For w=0 this was just proved using at most four exceptional a. For w≠0, complete the square, translating to χ(x²-d). If d=0 its Fourier sum has size 1. Otherwise count y with y²=x²-d: (x−y)(x+y)=d gives x=(u+d/u)/2 with nonzero u. The constant subtraction vanishes at nonzero frequency, leaving a classical Kloosterman sum, bounded by 2√ℓ. For each a, this suffices. CRT yields the same column norm bound O(L²) modulo L even for frequencies sharing a prime factor with L. Parseval in the a-frequency then gives
\[
\sum_v|c_{v,w}|^2=L^{-3}\sum_{a\bmod L}|T_a(w)|^2\ll L^{-1},
\qquad \sum_v |c_{v,w}|\ll 1\quad\text{for every }w.\tag{3}
\]
This is the new ingredient. It avoids using a two-dimensional Deligne sheaf theorem or an unsupported random-phase assumption.

For the whole actual s interval J, not split into separate h-period lifts, let
\[
b_v(\nu)=\sum_{w\bmod L}c_{v,w}\,h^{-1}\sum_{s\in J}e(ws/L-\nu s/h).
\]
Claim the uniform error-weight inequality
\[
\sum_v\sum_{\nu=1}^{h-1}(\nu,h)^{1/2}|b_v(\nu)|\ll_\varepsilon X^\varepsilon L.\tag{4}
\]
For each divisor g|h restrict to ν multiples of g. On this frequency grid the absolute geometric kernel is bounded by \(1/[h\|w/L-\nu/h\|]\) (or the smaller interval-length bound). Nonnearest grid points have aggregate O(log(2h)/g) per w; for w=0 the closest frequency ν=0 is excluded. For w≠0 the closest term is at most \(1/(g\|w(h/g)/L\|)\). Since gcd(h/g,L)=1, these distances permute the nonzero residues mod L, so their reciprocal sum over w is O(L log(2L)/g), independent of the length C of J. Using (3), sum over v and w, gives O(L log(2hL)/g) on the grid. Finally use \((\nu,h)^{1/2}\le\sum_{g|(\nu,h)}\sqrt g\). The divisor sum costs X^ε and proves (4).

For the exact congruence character sum, Fourier orthogonality modulo h and expansion of f lead to \(\sum_{\nu,v} b_v(\nu)\sum_{a\sim A}^{*} e(va/L)e_h(\nu f_k(a))\). Nonzero ν by (2),(4) are bounded by \(X^\varepsilon L\sqrt{hD_h}\). For ν=0, sum over s complete L-blocks and O(L) remainder, then use the pole-density count in a. The main term is O(AC/(hL)); the residue-class counting error on complete blocks is O(X^ε C/h), using the absolute-row-sum O(L) above; the incomplete s-block error is O(AL/h). Consequently
\[
\left|\sum_{\substack{a\sim A,\ s\in J\\s\equiv f_k(a)\bmod h}}^{*}\chi_L(G(a,s))\right|
\ll_\varepsilon X^\varepsilon
 [AC/(hL)+L\sqrt{hD_h}+C/h+AL/h].
\tag{5}
\]
No linear dependence of the nonzero-frequency error on C/H remains. The analogous unweighted raw count is \(O_\varepsilon(X^\varepsilon[AC/h+\sqrt{hD_h}+1])\) by setting w=0 and excluding ν=0; full h periods cancel for every nonzero frequency.

For context, without (3), direct two-dimensional Cauchy and Parseval yield (4) with \(\sqrt{\max(1,C/h)}\) extra, giving 11/32. Separately cutting s into O(1+C/H) periods and using normalized two-dimensional Parseval yields 32/93; taking a coarse residue-cell triangle bound instead yields 10/29. The different exponents are consequences, not target fitting.

## 4. Square sieve, all bad moduli averaged

Choose auxiliary primes p∼P_0 excluding p|2h, with P_0 at least a sufficiently large power of log X and at most A. Nonzero G is polynomially bounded; any true square gives character sum comparable to the number of probes since its prime divisors omit only a much smaller number. Squaring this sum and expanding yields the classical square-sieve inequality: diagonal costs the raw count divided by number of probes and off-diagonal costs the maximal correlation (5) for a pair of distinct probes. This is the usual elementary argument from Heath-Brown, The square sieve and consecutive square-free numbers, Math. Ann. 266 (1984), https://doi.org/10.1007/BF01475576. Applying (5), L~P_0², with log factors absorbed, and summing over h,k gives
\[
N\ll_\varepsilon X^\varepsilon
 [CM/P_0+ P_0^2 K H^{3/2} + KC + A K P_0^2].
\]
Indeed for each k,
\[
\sum_{h\asymp H}\sqrt{D_h}\ll H\sum_{d\ll H,\; d\ {\rm powerful}}d^{-1/2}\sum_{g\mid 2k}g^{-1/2}\ll_\varepsilon H X^\varepsilon,
\]
using d=u²v³ with v squarefree and Σv^{-3/2}<∞, Σ1/u≪log H. The number of multiples of dg≤O(H) is O(H/(dg)), even if near the endpoint. Thus no factorization restriction on h is needed. The last two terms are absorbed since P_0≤A and A≪H. This proves
\[
\boxed{N\ll_\varepsilon X^\varepsilon\left[CM/P_0+K H^{3/2}P_0^2\right].}\tag{6}
\]
Use \(P_0=\max((CM/(KH^{3/2}))^{1/3},(\log X)^3)\) (polylog lower boundary harmless). All candidate boxes below have A a positive power and unconstrained optimal P_0≤A by a strict margin. Define logarithms α,β,γ,μ base X and f=μ+γ, e_raw=α/2−3β/2+5μ/2 (log of KH^{3/2}). For f≤e_raw, (6) gives exponent e_raw plus ε. For f≥e_raw it gives
\[
e_{\rm opt}=(2f+e_{\rm raw})/3=\alpha/6-\beta/2+2\gamma/3+3\mu/2 .
\tag{7}
\]
The small ratio / polylog boundary is covered by \(X^\varepsilon\) in either case.

## 5. Exact global exponent with extended full-equation lattice

This is not a proof restricted to the old extremal scale. Put z=58/169. The old HB1,HB2 plus the three third-moment branches (C3-03, with proper true count vs relaxed distinction) imply that potential boxes where N may exceed \(X^{z+\varepsilon}\) have
\[
\alpha\le\beta\le\gamma,\quad \mu\ge0,\quad \alpha+\beta+\gamma+3\mu\le1,\quad
\beta+\mu,\ \alpha-\beta+2\mu\ge z,\quad
2\alpha+2\mu/3\ge z\quad\text{or}\quad \alpha+(\beta+\gamma)/3+2\mu/3\ge z.
\tag{8}
\]
The Q=BC branch is already ≤X^{1/3} after taking min with the two divisor bounds, and M≥Q gives \(N\ll AM\le X^{1/3}\). The finite rational certificate enumerates all vertices of each bounded polytope in (8), checking α has positive lower bound, A/H has a strict saving and (f−e_raw)/3<α. Hence all analytic assumptions of (6) are satisfied on (8). Subdividing by f≤e_raw or f≥e_raw, we may now add the corresponding square-sieve exponent e_raw≥z or e_opt≥z (otherwise (6) already finishes). The second old branch has no feasible vertex in either case. For the first old branch the two live polyhedra have 5 and 6 vertices, respectively.

On these two live polyhedra extend the full-equation lattice bound C3-08. Set normalized log-widths \(u=\beta-\alpha,v=\gamma-\alpha,w=\mu-\beta\) all positive, \(r_0\) exponent \(\alpha-(\gamma+\mu)/3\). The exact certificate checks:
- All 2-by-2 minor exponents below α by at least 8/507 on the raw and 107/4563 on the optimized branch. Thus the same Smith-form and averaged second-minimum proof works.
- Use box-adaptive exceptional cutoffs \(\log_X G_0=\alpha-\beta+2\mu-z+\eta\), \(\log_X S_0=2(\mu+\gamma-z)+\eta\), with η=1/1000. They are positive from (8) and C≥B. They give actual exceptional counts ≤X^{z−η/2+ε} by the same gcd and square-factor divisor arguments as C3-08.
- For D=0 and horizontal component I nonzero, the integer line parameter runs through at most O(B/A), not the maximum of all widths. If I=0, then K_direction=−I=0, so b,c fixed; the mod-a² condition uniquely specifies h mod a², and H≪a² with strict power margin on both live polyhedra, so ≤1 h. The remaining CRT modulus has exponent at least \(\gamma-(\alpha-\beta+2\mu-z)-3(\mu+\gamma-z)-5\eta/2\); it exceeds both horizontal widths u,v by ≥8/169 or ≥29/507 before the η correction, checked exactly. Thus all D=0 regular lines contribute X^ε actual points.
- Zero-resultant strips still contribute \(\ll X^\varepsilon M(1+r_0 V)^2<X^{z+\varepsilon}\), as checked by maximization of both linear exponents. All other proof details of C3-08 are identical.

The extended lattice result is thus \(N\ll X^\varepsilon[A^3+A(CM)^{2/3}+X^z]\) on the live regions. Splitting this sum into branches, we need only consider \(3\alpha\ge z\) or \(\alpha+2(\gamma+\mu)/3\ge z\). Both are infeasible in the raw region; in the optimized region the former is infeasible, and the latter has exactly one feasible vertex
\[
(\alpha,\beta,\gamma,\mu)=(18,25,27,33)/169.
\]
At this vertex the latter exponent equals 58/169. This proves all boxes bounded by \(X^{58/169+\varepsilon}\). Summing dyadic boxes completes the internal theorem candidate.

The attached c3_square_sieve_certificate.py is a reproducible exact finite certificate for this bounded-polytope calculation and the earlier three square-sieve stages. It enumerates every choice of four active independent constraints in four variables using rational Gaussian elimination, discards nonfeasible vertices, and maximizes all indicated linear forms over the vertices. The domains are bounded, so extrema occur at vertices. Root executed the script: every assertion passed. It certifies arithmetic and linear optimization, not the full analytic proof.

## 6. Next research direction, independently of guessed fractions

The 58/169 extremal box differs from the user's original rational sequence. Even optimizing P_0 or the lattice's weights cannot improve the current estimates at that scale. A concrete obstacle to achieving a limit purely by reducing probe-frequency costs is the box \(A=T^4,B=C=T^5,M=T^7,H=T^6,K=T^3,\ X=T^{35}\). The raw affine expectations per h,k are \(AC/H=T^3\), identical to square-root completion error √H=T³. Even replacing the probe error factor P^2 by 1 leaves cost T^{12}=X^{12/35}>X^{1/3}, simultaneous with the old HB1 and lattice branches. This is a barrier for current estimates, not a lower bound on full Korselt counts. To progress toward 1/3, exploit cancellation **across varying h,k**, rather than taking absolute values separately for every h; or find a new exact relation/parametric transformation of the full equation. We do not assume that such a gain is provable from old bounds.

Status: internally checked proof candidate of 58/169, no external peer review. Subsequent English manuscript will explicitly state the theorem and detailed proofs, include standard references, and distinguish conjecture from what is proved.

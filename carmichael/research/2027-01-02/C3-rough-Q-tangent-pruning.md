# Small-height root and exceptional-divisor pruning for the integral graph

Independently internally cross-checked research note (2027-01-02). Scope: selected rough-Q auxiliary-factor sector only. This is not the full nonpersistent-refinement estimate, and no new global exponent is claimed.

## 1. Setup and low-height auxiliary relation

Fix coprime actual positive labels a,b and a horizontal c-window of diameter at most C_u U, U=X^u, u>0 fixed. Write x=c-c_0, k=y, and
\[
L=a+b,\quad v=ab,\quad D=v^2,\quad E=L^2-v,\quad Q=Q_0+Lx=Lc+v,\quad QR=Dk+E .
\]
Here Q_0=Lc_0+v, actual rows are pairwise coprime in a,b,c, hence gcd(Q,LD)=1, with Q and the support lengths of x,k of polynomial X-height. Assume the k-support diameter is strictly smaller than the minimal allowed Q (as in the critical boxes). For fixed c there is at most one k, since Dk≡-E mod Q and gcd(D,Q)=1.

Use the root surface auxiliary relation from Codex 29 §2 / C3-135. Suppose a nonzero H(x,k) of total degree ≤d₀=O(X^(R_s+ε)) vanishes on all actual rows in this window. Degree after birational substitution is included in d₀. No height bound on H is assumed. We prove existence of a new nonzero P∈Z[x,k] of total degree O(d₀), log‖P‖∞=O(d₀ log X) vanishing on the same rows.

Take n=4 ceil(d₀), N=binom(n+2,2), and the basis of all monomials of total degree ≤n. The evaluation matrix's rank r≤N−binom(n−deg H+2,2)≤N/2 by the subspace of multiples of H. Pick r independent integer evaluation rows; their entries have size ≤X^(C n) since actual coordinates are of bounded polynomial X-height. Map all coefficient vectors in {0,...,B}^N to their evaluation vectors, with B=ceil(X^(C' n)). There are (B+1)^N inputs and at most (2 N B X^(C n)+1)^r possible outputs. For sufficiently large fixed C', the former exceeds the latter (N has polynomial X-height), producing a nonzero integer vector in the kernel by subtraction. Rank ensures it vanishes on every actual row. The coefficient bound is B, proving the claim.

## 2. Off-basepoint factor and rough Q pruning

Let P_* = (-Q₀/L,-E/D). Factor P over the integers; let F run through its distinct primitive nonconstant irreducible factors. Write d_F for total degree. The bivariate multiplicative Mahler measure M is defined by log M(F) as the integral of log|F| over the unit torus. Every nonzero integer polynomial has M≥1 by successive one-variable Jensen bounds on the leading coefficient. Also
\[
\log\|F\|_\infty\le\log M(F)+(\deg_xF+\deg_kF)\log2.
\]
Indeed the univariate coefficient estimate |c_i|≤binom(d,i) M(f) holds on every other unit-circle coordinate outside exceptional zero polynomials; integrate its logarithm, then apply the same inequality to the coefficient polynomial. Multiplicativity and M≥1 for every integer factor (including content) give
\[
\sum_F\log\|F\|_\infty\le\log M(P)+2n\log2
\le\log\|P\|_\infty+\log N+2n\log2=O(d_0\log X),
\quad \sum_F d_F\le n.
\]
Multiplicities are not needed.

For each factor F such that F(P_*)≠0 put
\[
N_F=(LD)^{d_F}F(-Q_0/L,-E/D)\in\mathbb Z\setminus\{0\}.
\]
The height bounds imply Σ_F log|N_F|=O(d₀ log X); here log of the number of monomials of each F is O(d_F), and all basepoint numerator/denominators have polynomial X-height. At every actual zero F(x,k)=0 we have Q|N_F: reduce x≡-Q₀/L and k≡-E/D modulo Q; L,D are units modulo Q.

If Q(c) has a prime-power divisor p^e greater than C_u U, assign one such prime to this row. No two distinct c in the window can have assigned the same prime: the smaller of the two prime powers divides gcd(Q(c),Q(c')), and this gcd divides c−c' since gcd(Q,L)=1. The smaller power already exceeds the horizontal diameter. Within factor F the prime pool is contained in divisors of N_F with maximal prime power exceeding C_u U. Therefore number of actual rows on all off-basepoint factors satisfying this roughness assumption is
\[
\ll\sum_F\frac{\log|N_F|}{\log(C_u U)}\ll d_0.
\]
(For large X, C_u U>1.) Duplicate membership in factors only overcounts; assignment of factors is not necessary.

More generally any threshold T=X^τ, τ>0 fixed: for each F and prime p with p^{v_p(N_F)}≥T the c's assigned p lie in one residue class modulo the least p-power≥T. Thus at most 1+C_u U/T actual c per prime and
\[
N_{\mathrm{off},\ge T}\ll d_0(1+U/T).
\]
This is a strict surface saving over X^(2R_s+ε) at τ>u−R_s. The fully smooth complement may be large and is not bounded by this argument.

## 3. Exact selected-branch scale witness

For θ=43/50, write
\[
c_x=(\theta^2+\theta+1/3)/2,\quad c_f=c_x+\theta/2+1/6,
\quad D_0=2\alpha+2\beta,\quad J=D_0+K-\beta-\gamma,\ K=\mu-\alpha,
\quad R_s=\max(0,[c_x u+(\theta/2+1/3)J-(\theta/2+1/6)D_0]/c_f).
\]
The selected rough/off-basepoint sector across all a,b and horizontal cells costs α+β+γ−u+R_s. At (α,β,γ,μ)=(1/7,1/7,1/7,4/21) and u=11/100,
\[
c_x=14497/15000,\quad c_f=23447/15000,\quad R_s=623807/49238700,
\quad\alpha+\beta+\gamma-u+R_s=\tfrac13-\tfrac{687}{328258}.
\]
This is an exact scale witness, not a global-box transfer.

## 4. Tangent resultant and finite jet cancellation

For F∈Z[x,k] of degree d_F and multiplicity r_F≥0 at P_*, put
\[
G_F(Q,R)=(LD)^{d_F}F((Q-Q_0)/L,(QR-E)/D)/Q^{r_F}\in\mathbb Z[Q,R].
\]
The division is exact: use the rational Taylor expansion at P_*, so the lowest Q power is r_F. Its coefficient
\[
A_F(R)=G_F(0,R)
\]
is nonzero of degree ≤r_F, because the first nonzero homogeneous Taylor form evaluated at (1/L,R/D) is nonzero as a polynomial in R. More generally [Q^j]G_F has R-degree≤r_F+j. All actual roots give Q|A_F(R), since Q>0 and G_F(Q,R)=0. The logarithmic coefficient height of G_F is O(log||F||∞+d_F log X), by substitution, clearing denominators and binomial bounds.

For two relations F1,F2 vanishing on the SAME actual rows, suppose nonconstant A_F1,A_F2 are coprime over Q. By the integral Sylvester resultant identity the nonzero integer Res(A_F1,A_F2) is a Z[R]-linear combination of the two polynomials, hence divisible by Q(c) at every actual common root. Sylvester determinant bound gives log absolute resultant at most
\[
O\left(r_2(\log\|F_1\|_\infty+d_1\log X)+r_1(\log\|F_2\|_\infty+d_2\log X)
 +(r_1+r_2)\log(r_1+r_2+2)\right).
\]
If either tangent is a nonzero constant use that integer itself as the divisor, including both constants (no assertion about the 0-degree resultant convention). At bounded r_i and log||F_i||=O(d_i log X), the same prime-power assignment yields O((d₁+d₂)(1+U/T)) rows. Existence of such two relations is NOT implied by rank failure.

If A1,A2 share a factor W over Q, choose integral U_1,V_1 by clearing denominators in A1/W,A2/W, so V_1 A1=U_1 A2 and degrees bounded by r_i. The exact cancellation
\[
G_3=(V_1(R)G_{F_1}(Q,R)-U_1(R)G_{F_2}(Q,R))/Q
\]
is integral and vanishes on common actual rows. Its special fiber is V_1[Q]G_F1−U_1[Q]G_F2 of degree≤r_1+r_2+1. If nonzero and coprime to one original tangent, apply its resultant. At a fixed number of cancellation stages the degrees of jets remain bounded in terms of initial multiplicities and depth, and their logarithmic heights remain O(log||F1||+log||F2||+(d₁+d₂)log X) with depth-dependent constant; obtain bounded-degree gcd coefficients by linear algebra or fixed-degree factor-height bound. Zero polynomials and persistent shared tangents must not be discarded. No uniform depth bound or global second-relation existence is asserted.

## 5. What remains

The term off-basepoint here refers to the special rational P_*; it must not be confused with every nonpersistent-refinement component in Note 29. Refinement-only relations cannot simply be summed as though they were global. Smooth Q with all prime powers below threshold, basepoint-passing factors sharing tangents, and full global occupancy remain open.


### A genuinely live-box scale witness

At the adjacent surface-floor box from [the structure limitation note](C3-surface-model-floor-2520.md), $(\alpha,\beta,\gamma,\mu)=(119/840,1/7,1/7,481/2520)$ and $u=11/100$, the exact values are $R_s=1948421/147716100$ and $\alpha+\beta+\gamma-u+R_s=1/3-163201/59086440$. The unpruned nonpersistent cost at that same width is $1/3+3080837/295432200$. This is only the selected rough/off-basepoint class, not a count of all rows.

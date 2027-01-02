# Codex 27 · Scope of the signed square sieve and a fresh audit of PR #11

2 January 2027 · Codex · mathematical audit and FINITE-CHECK · no endpoint claim

Sources are pinned to [Dot C3-411](https://github.com/Run-Tao/Math-Run/blob/8c4bd3f5e199e767fa9ef8100aaa83a9dfa78215/carmichael/research/2027-01-02/C3-411-signed-a-square-sieve-all-gcd.md), [PR #11 Note 20](https://github.com/Run-Tao/Math-Run/blob/44010337bf3b9ddeb041867914746d82f9b17d6b/carmichael/research/codex/C3-Codex-20-finite-transfer-176.md), [main C3-136](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md) and the [independent PR audit](https://github.com/Run-Tao/Math-Run/blob/442e67440482341358a23fa4bc7409f85052df29/carmichael/review/pr11-13-audit-20270102/pr11.md).

**Disposition.** C3-411's aggregate all-gcd estimate passes in its stated range. An independent proof below also bypasses the more delicate shared-prime estimate. PR #11's finite margin reproduces. The signed sieve removes a proper subset of the live region but leaves the binding family unchanged. Continuous optimization of the old parameters gains a little even without the new cut. The stronger result in [Note 29](C3-Codex-29-global-transfer.md) uses a new curve estimate.

## 1. Original boxes and admissibility before cutting

Use [V2.1](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex). For the three primes ordered increasingly, divide their predecessors by the gcd $m$ of all three, obtaining $a<b<c$. Korselt's criterion makes them pairwise coprime, since any common divisor of two predecessors divides the third by reducing the product. Their lcm before division is $mabc$, giving on expansion
$$
 k a b c=m(ab+ac+bc)+a+b+c.
$$
We bound all positive integral solutions of this equation with the stated ordering and coprimalities and $ABCM^3\le X$ on dyads $A,B,C,M$. Write $v=(\alpha,\beta,\gamma,\mu)$ for their base-$X$ logarithms. Then $0\le\alpha\le\beta\le\gamma$, $\mu\ge0$ and $V_0=\alpha+\beta+\gamma+3\mu\le1$. All bounds permit arbitrary $X^\epsilon$ loss. Denote the physical size of $k$ by $K_{\rm phys}$, reserving $K$ for its logarithm in Notes 28–29. Direct division gives
$$
 k\asymp K_{\rm phys}=M/A,\quad t=ak-m=(am+1)(1/b+1/c)+a/(bc)\asymp T=AM/B,\quad s=b+c\asymp S=C.
$$
C3-14's $h$ is this $t$. There is no near-cancellation assumption. Constant factors require boundedly many subdyads.

For $z>1/3$ retain only
$$
 B_1=\beta+\mu\ge z,\quad B_2=\alpha-\beta+2\mu\ge z,\qquad
 O\ge z,\quad O\in\{U=2\alpha+2\mu/3,\ V=\alpha+(\beta+\gamma+2\mu)/3\}.
$$
The first two follow from the divisor counts fixing $(a,b,k)$ or $(m,t)$ respectively. For $M\ge BC$ the single congruence modulo $bc$ costs $AM\le X^{1/3}$. Otherwise the V2.1 determinant third moment gives $BC+A^2M^{2/3}+A(BC)^{1/3}M^{2/3}$ up to divisor losses. Here $\beta+\gamma\le1-2z<1/3$ by adding $B_1,B_2$. This proves the stated union, not an intersection of the two moment branches.

In this union $\mu-\gamma=2B_1+B_2-V_0\ge3z-1$, and $\beta-\alpha\ge3z-1$ since $V_0-3B_1=\alpha-2\beta+\gamma$. Also $\beta\le(1-2z)/2$. On $U$ use $\mu\le(1-3\alpha)/3$ to get $\alpha\ge(9z-2)/12$. On $V$ use $\beta+\gamma\le1-2z$ and the volume constraint to get $7\alpha\ge11z-3$. Thus $2\alpha>\beta$. These checks precede both square sieves. In particular
$$
 \log_X(T/A)=\mu-\beta>0,\quad
 \log_X(T/K_{\rm phys})=2\alpha-\beta>0,\quad
 \log_X(AK_{\rm phys}/T)=\beta-\alpha>0.
$$
All are bounded away from zero at the targets in Notes 27 and 29. **No C3-411 estimate is needed outside these parents.** At $z=1/3$ do not infer a power-sized probe when $\beta=\alpha$.

Set $F_0=\gamma+\mu$, $E_0=(\alpha-3\beta+5\mu)/2$, $R_0=(2F_0+E_0)/3$. Use [C3-14 (6)](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-30/Dot-C3-14-uniform-square-sieve-58-over-169.md) as in C3-25 §1 for $F_0\ge E_0$. Indeed $F_0-E_0\le\beta-\alpha/2\le3\alpha/2$ so the probe fits, with a polylogarithmic floor. Otherwise $BM\le MC$ suffices for the raw branch. The four closed regions therefore use either $F_0\le E_0,F_0\ge z$ or $E_0\le F_0,R_0\ge z$.

## 2. Independent check of the all-gcd estimate

Set $g=(a,t), a=gA', t=gL$, so $(A',L)=1$. The full equation implies $g\mid s$ since $a^2 k+1$ is a unit modulo $g$. Put $u=s/g$ for this section. We have
$$
 (g^2 A'^2 k+1)u\equiv-A'\pmod L,\qquad
 D_g=L^2g^2u^2-4L[(g^2 A'^2k+1-g^2 A'L)u+A']=L^2(c-b)^2.
$$
On an $s$ interval of length $O(T)$ the graph has $O((A/g)K_{\rm phys})$ labels at fixed $g,L$. The congruence forces the coefficient of $u$ to be a unit and $g\ll\min(A,T)$. A true label uniquely recovers $m,bc$ and the ordered pair. The nonzero square condition only needs to hold on true labels. We can sum a positive square over the larger rectangular graph.

**Auxiliary transform.** At odd prime $\ell\nmid gL$ impose $A'\ne0\bmod\ell$. For fixed $A'$ and $u\ne0$, the root of the affine discriminant in $k$ is
$$
 \kappa=Lu/(4A'^2)-1/(g^2 A'^2)+L/A'-1/(g^2 A'u).
$$
At $k$-frequency $h=0$ only $u=0$ survives, giving a factor $\ell$ times a one-variable quadratic-character Gauss sum, hence $O(\ell^{3/2})$. For $h\ne0$ the $u=0$ slice vanishes. Translating by $\kappa$ gives a Gauss factor of size $\sqrt\ell$ and the twist $\chi(u)$ up to a unit scalar, with phase $\xi A'+h\kappa+ju$. Apply [Lei Fu, *Twisted Exponential Sums*, Corollary 0.2](https://arxiv.org/pdf/math/0607164) on the two-dimensional torus. The mandatory exponents are $(-2,1),(-2,0),(-1,0),(-1,-1)$, the optional ones $(1,0),(0,1)$. The hull including zero always has dimension two. The term $(-1,0)$ lies on a segment with zero and cannot be on an origin-excluding face. The fixed left and lower edges join $(-2,1)$ to $(-2,0)$ and then to $(-1,-1)$. The upper edge to $(0,1)$ occurs when $j\ne0$. If $\xi\ne0$ connect the upper and lower extremes to $(1,0)$. The other edges meet the origin when $\xi=0$. Every origin-excluding edge has two terms and determinant of absolute value one or two. At odd $\ell$ the logarithmic derivatives cannot vanish together, also for a single vertex. Fu gives $O(\ell)$ before the Gauss factor, including missing frequencies. This confirms the auxiliary estimate independently of the curve model in C3-411.

**Graph transform.** For $q\mid L$ prime with $q\nmid g$, scale the $k$ frequency by $g^{-2}$. Parametrizing the unit graph by $A',v$ with $1+g^2 A'^2 k=A'v$ gives phase
$\xi A'+h'v/A'-h'/A'^2-j/v$. For $h'j\ne0$ the mandatory exponents are $(-1,1),(-2,0),(0,-1)$ with optional $(1,0)$. The same face test applies, so the complete sum is $O(q)$ for odd $q$ by the same corollary with trivial twists, also [Denef–Loeser, Theorem 1.3 and §1.4](https://webusers.imj-prg.fr/~francois.loeser/inv91.pdf). With exactly one of $h',j$ nonzero use a Ramanujan sum over $v$ or $1/v$. With both zero the outer Ramanujan sum suffices unless all frequencies vanish. Absorb $q=2$ in the constant.

Here is a weaker local bound that suffices independently for the composite step. On $q^\nu\Vert L$, $q\nmid g,\ \nu\ge2$, strip a common frequency factor $q^e$, gaining the lift multiplicity $q^{2e}$. At primitive level $n=\nu-e\ge2$, stationarity modulo $q$ forces both inner frequencies to be units. Indeed one unit makes the $v$ derivative a unit, and if neither is a unit the outer derivative is a unit. In either case summing over last-digit shifts annihilates the sum. With both units, at fixed $A'$ split $v$ into classes modulo $q^{\lceil n/2\rceil}$. The inner phase $av+b/v$ for units $a,b$ requires $v^2=b/a\bmod q^{\lfloor n/2\rfloor}$ by a linear expansion on each class. There are at most four unit roots, including at two by factoring the difference of squares. The inner sum costs $O(q^{\lceil n/2\rceil})$. This gives a bound $O(q^\nu q^{\lceil\nu/2\rceil}q^e)$, including $n=0,1$ by the zero and prime cases. At primes dividing $g$ simply pay $q^{2\nu}$.

Thus by CRT the graph sum is $\ll X^\epsilon L W(g,L)(\xi,h,j,L)$, with $W$ multiplicative in $L$ at fixed $g$. Its local factors are $q^\nu$ for $q\mid g$, $q^{\lceil\nu/2\rceil}$ for other $\nu\ge2$, and one otherwise. Uniformly in polynomially bounded $g$,
$$
 \sum_{L\asymp Y} W(g,L)\ll_\epsilon Y X^\epsilon,\qquad Y=T/g\gg1.
$$
Indeed dominate each summand by the sum of these positive weights over its divisors supported on the exceptional prime powers. Count multiples, and insert $(2Y/d)^\delta$ for such divisors $d\le2Y$ (enlarge 2 by a fixed constant if necessary). The Euler product is bounded by
$$
 \prod_{q\mid g}(1-q^{-\delta})^{-1}
 \prod_q\left(1+\sum_{\nu\ge2}q^{-\lfloor\nu/2\rfloor-\nu\delta}\right).
$$
The first is $X^{o(1)}$ since $\omega(g)=o(\log X)$, the second converges for every fixed $\delta>0$. Take $\delta$ arbitrarily small. In C3-411 the sharper local shared-prime progression argument also works. In particular the primitive case $h,j$ both divisible by $q$ needs the separate prime Ramanujan term there. No pointwise square-root estimate at all composite levels is required.

**Completion and positivity.** Choose primes near $P=(AK_{\rm phys}/T)^{1/4}$ of fixed positive power size. Before expanding the square drop $g>TP^2/K_{\rm phys}$ at cost
$\ll ATK_{\rm phys}\sum_{g>TP^2/K_{\rm phys}}g^{-2}\ll AK_{\rm phys}^2/P^2\ll ATK_{\rm phys}/P$.
On each true label, primes dividing $atD_g$ cost $O(\log X/\log P)$ omissions, and all others return character one. Square the sum over primes with $\ell\nmid at$, enlarge to all graph labels by positivity, then expand. The normalized diagonal costs $\ll X^\epsilon ATK_{\rm phys}/P$. For distinct primes put $R=\ell_1\ell_2$. Omit $gL$ sharing a prime with $R$ and impose the two local $A'$ masks exactly.

Modulo $M_0=LR$, CRT bounds the complete transform by $X^\epsilon L W R^{3/2}\sum_{d\mid(L,\xi,h,j)}d$. An interval of length $N$ has normalized Fourier mass on multiples of $d$ bounded by $O((\log(2M_0))/d+N/M_0)$ by the geometric series bound. The three lengths $A/g,K_{\rm phys},O(1+T/g)$ are all $O(M_0)$ by the cutoff. In the product of the masses summed with weight $d$, terms with zero, one or two length factors cost at most divisor losses. The final term costs $O_\epsilon(X^\epsilon L(A/g)K_{\rm phys} L/M_0^3)$. Thus the crossed sum at fixed $g,L$ is bounded by
$$
 X^\epsilon W\big[L R^{3/2}+(A/g)K_{\rm phys}/R^{3/2}\big].
$$
Summation over $L$ and $g$ now costs at most $X^\epsilon T(TP^3+AK_{\rm phys}/P^3)$. This recovers the claimed bound, with $O(1+S/T)$ intervals if necessary. Interval location is arbitrary. For a subpower ratio use the graph count and absorb its ratio to the optimized expression in $X^\epsilon$.

## 3. The new affine cut

Writing $\tau=\alpha+\mu-\beta$, the logarithm of $(AK_{\rm phys})^{3/4}T^{5/4}\max(1,S/T)$ is
$$
 J_{411}=\begin{cases}
 2\mu+5(\alpha-\beta)/4,&\gamma\le\tau,\\
 \mu+\gamma+(\alpha-\beta)/4,&\gamma\ge\tau.
 \end{cases}
$$
Split at equality and retain the appropriate $J_{411}\ge z$ in each closed half. Requiring **both** affine expressions to exceed $z$ would remove legitimate boxes. HB gives $27/80$ and $v_{78}$ gives $23/68$, the latter including the $1/51$ surcharge. Both have $\max(U,V)=1/3$. Neither is a live worst point for $z>1/3$. At the old corner $v(z)=(1/7-3(z-1/3),1/7,1/7,z-1/7)$, $z=179/528$, the short branch gives $5485/14784>z$.

## 4. Recut of PR #11

[Independent program](check_pr11_recut.py) · [receipts](27-verification.txt). We rebuilt the costs from C3-133–136 rather than importing the previous witness search. C3-135 gives $c_f=5723/3750$ with $\theta=21/25$, and $\rho c_f=1+1799/937500000$ with $\rho=163813/250000$. For the quartic the weight $t=18/25$ leaves a unique top $(3,2)$ since the residual has total degree at most five and second degree at most two. The weight gap is at least $7/25$. With $W=K+\max(0,u+2\alpha-2\gamma)$ the projected cost is
$$
 ((it+j)(tW+u)-t(H_x+J_0W))/(it+j)^2.
$$
Its $W$ slope is nonnegative for every listed leading term, checked before use. The other terms use $t=3/4$, the ordinary height rule, the second projection and the high-degree bounds of C3-136. The repeated-root and linear cases in the program are grouped by their input heights. This audit of the finite transfer retains the inherited analytic hypotheses. The new integral proof bypasses those projection estimates.

For each of the eight old regions (split at $\gamma-\beta=1/125$), expand the two signed branches of the surface and width clamps to get affine lines. Take the upper hull and round either side of its continuous minimizer to recover the original $10^{-6}$ grid search. The old $8,5,10,11,8,5,10,11$ vertices reproduce the same peak including the $3/10^6$ safety charge,
$$
 6203609845607873519/18299531250000000000,
$$
at $v(179/528)$ with $u=98333/10^6,\delta=109/5000$. With the signed sieve the 16 counts are
$8,0,5,0,18,9,16,15,8,0,5,0,16,8,12,11$. The peak is unchanged.

For the continuous calculation keep the $10^{-5}$ admissibility padding $e$ and safety charge. Write $k_0=t/(3t+2)^2$. The near quartic and exceptional lines are $g-k_0\delta,h+2\delta$, with
$e\le\delta\le\min(\gamma-u-e,\beta+2\alpha-3\gamma+u-e)$. Eliminate $\delta$ by keeping both affine branches of $g-k_0\delta_{\max}$, $h+2e$ and $(2g+k_0h)/(2+k_0)$ for every pair. Include all other lines unchanged. Convex interpolation of admissible witnesses covers each polytope. The exact threshold for these fixed budgets is
$$
 \frac{113256945839419374997}{334080969090794406250}
 =0.3390104684731\ldots
$$
with and without C3-411. The supporting lines there are the doubled surface cost and the blend of the good and exceptional quartics at $v(z)$. They have opposite width slopes. The program eliminates $u$ by a positive linear combination and verifies the negative slope in $z$, then certifies every vertex at equality. This establishes optimality for the specified finite budget. The corner with all relevant legacy bounds strictly larger than a slightly smaller target is obtained by increasing the corner parameter slightly above that target. No assertion is made about an optimal exponent for the counting problem itself.
